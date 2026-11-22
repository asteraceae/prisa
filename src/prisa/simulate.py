"""What a fare calendar might do to pay-per-trip rides, crowding and revenue.

    uv run python -m prisa.simulate

Nobody has measured how visitors react to a price that changes by the day, so
the response is a set of scenarios built from what has been measured
elsewhere (docs/precedents.md, docs/assumptions.md). Three things can happen
to a pay-per-trip ride when its price changes:

  1. it is not made, or is walked instead (dear day), or a new ride is made
     (cheap day):         rides x (factor ^ elasticity - 1)
  2. it moves to a cheaper day nearby. Only a flexible share of rides can
     move, and only within a few days (the length of a stay):
         from day i to day j:  shift x flexible x rides(i) x gap(i, j) / (2 x WINDOW)
     where gap is how much dearer i is than j, as a share of the published
     price. Moves cancel out: nobody appears or vanishes;
  3. on surcharge days, part of the single-ticket rides are made on a
     T-casual instead (ticket switching: most of the measured single-ticket
     elasticity in Spanish cities is this).

The market, per day:

  visitor rides     VISITOR_RIDES_PER_DAY on an average day (the city's
                    mobility plan), more or fewer in proportion to the
                    visitors from outside Catalonia present that day, split
                    between single ticket, T-casual and flat passes (Hola
                    Barcelona, T-dia: not affected);
  resident rides    occasional riders on T-casual: a fixed share of the
                    estimated TMB riders. They are the people a variable
                    T-casual also reaches, so they are in the simulation.

Scenario A is the null result seen in London (no one changes day); B takes
central literature values; C is optimistic. `information` adds the pull of
the published crowding forecast itself, as an equivalent price gap.
"""

from __future__ import annotations

import sys
from dataclasses import asdict, dataclass

import numpy as np
import pandas as pd

from prisa import fares, pricing, reference, schemas, signals, store

# --- the market (assumptions, each with its source in docs/assumptions.md) -------------
VISITOR_RIDES_PER_DAY = 780_000 * 0.366  # visitor trips on an average day x share by metro or bus (mobility plan 2030, tourism survey 2024)
VISITOR_TICKETS = {"single": 0.20, "t_casual": 0.60, "flat": 0.20}  # single + Hola BCN are 5.8% of TMB validations
RESIDENT_TCASUAL_SHARE = 0.115  # of TMB riders: occasional residents on T-casual (T-casual about 20% of validations, less visitors)
PRICE_PER_RIDE = {"single": 2.90, "t_casual": 1.30}
SWITCH_PER_SURCHARGE = 0.8  # share of single-ticket rides bought as T-casual instead, per 100% of surcharge
WINDOW = 3  # days either side a ride can move to


@dataclass(frozen=True)
class Scenario:
    scenario_id: str
    name: str
    elasticity: float  # rides made vs the price of the day
    shift: float  # share of flexible rides that change day per 100% price gap
    flexible: float  # share of pay-per-trip rides that could be made another day
    information: float = 0.0  # extra pull of the published level, as a price gap per level of difference


SCENARIOS = (
    Scenario("A", "nobody changes day", -0.15, 0.00, 0.10),
    Scenario("B", "central", -0.30, 0.10, 0.25),
    Scenario("C", "optimistic", -0.60, 0.25, 0.40),
    Scenario("B+", "central + people follow the forecast", -0.30, 0.10, 0.25, information=0.25),
)


@dataclass(frozen=True)
class Group:
    """Rides of one kind of traveller on one kind of ticket."""
    name: str
    ticket: str  # single / t_casual
    visitor: bool


GROUPS = (Group("visitor_single", "single", True), Group("visitor_t_casual", "t_casual", True),
          Group("resident_t_casual", "t_casual", False))  # fmt: skip


def visitor_rides(inputs: pd.DataFrame) -> np.ndarray:
    """Visitors' metro and bus rides per day: the published daily average, scaled by how many visitors are in town."""
    v = inputs["visitors_outside"].to_numpy(dtype=float)
    return VISITOR_RIDES_PER_DAY * v / v.mean()


def base_rides(inputs: pd.DataFrame) -> pd.DataFrame:
    """Pay-per-trip rides per day and group before any price change. `inputs`: visitors_outside, transit_riders."""
    v = visitor_rides(inputs)
    return pd.DataFrame({
        "visitor_single": v * VISITOR_TICKETS["single"],
        "visitor_t_casual": v * VISITOR_TICKETS["t_casual"],
        "resident_t_casual": inputs["transit_riders"].to_numpy(dtype=float) * RESIDENT_TCASUAL_SHARE,
    }, index=pd.to_datetime(inputs["day"]).to_numpy())  # fmt: skip


def moved(rides: np.ndarray, pull: np.ndarray, rate: float, window: int = WINDOW) -> np.ndarray:
    """Net rides arriving on each day when rides move to nearby days with a lower `pull`. Sums to zero."""
    net = np.zeros_like(rides)
    n = len(rides)
    for k in range(1, window + 1):
        for i, j in ((slice(0, n - k), slice(k, n)), (slice(k, n), slice(0, n - k))):
            flow = rate * rides[i] * np.clip(pull[i] - pull[j], 0, None) / (2 * window)
            net[i] -= flow
            net[j] += flow
    return net


def simulate(calendar: pd.DataFrame, inputs: pd.DataFrame, scenario: Scenario, amplitude: dict[str, float]) -> pd.DataFrame:
    """Per day: rides and revenue before and after. `calendar`: day, price_factor, level; `inputs` as base_rides."""
    cal = calendar.assign(day=pd.to_datetime(calendar["day"])).sort_values("day")
    inp = inputs.assign(day=pd.to_datetime(inputs["day"])).set_index("day").loc[cal["day"]].reset_index()
    base = base_rides(inp)
    f_single = cal["price_factor"].to_numpy(dtype=float)
    level = cal["level"].to_numpy(dtype=float)
    out = pd.DataFrame({"day": cal["day"].to_numpy(), "level": cal["level"].to_numpy(), "price_factor": f_single})
    rides_before = rides_after = revenue_before = revenue_after = shifted = 0.0
    visitor_before = visitor_after = 0.0
    factor = {t: fares.title_factor(f_single, amplitude.get(t, 0.0)) for t in PRICE_PER_RIDE}
    for g in GROUPS:
        r, f = base[g.name].to_numpy(), factor[g.ticket]
        own = r * (np.power(f, scenario.elasticity) - 1)
        net = moved(r, f + scenario.information * level, scenario.shift * scenario.flexible)
        after = r + own + net
        price = PRICE_PER_RIDE[g.ticket] * f
        rev = after * price
        if g.ticket == "single":  # ticket switching on surcharge days: those rides pay the T-casual price of the day
            sw = after * np.clip(SWITCH_PER_SURCHARGE * (f - 1), 0, 1)
            rev = (after - sw) * price + sw * PRICE_PER_RIDE["t_casual"] * factor["t_casual"]
        rides_before, rides_after = rides_before + r, rides_after + after
        revenue_before, revenue_after = revenue_before + r * PRICE_PER_RIDE[g.ticket], revenue_after + rev
        shifted = shifted + np.clip(net, 0, None)
        if g.visitor:
            visitor_before, visitor_after = visitor_before + r, visitor_after + after
    flat = visitor_rides(inp) * VISITOR_TICKETS["flat"]
    riders = inp["transit_riders"].to_numpy(dtype=float)
    return out.assign(
        scenario_id=scenario.scenario_id, rides_base=rides_before, rides_sim=rides_after, rides_moved_in=shifted,
        visitor_rides_base=visitor_before + flat, visitor_rides_sim=visitor_after + flat,
        riders_base=riders, riders_sim=riders + (rides_after - rides_before),
        transit_places=inp["transit_places"].to_numpy(dtype=float),
        revenue_base_eur=revenue_before, revenue_sim_eur=revenue_after,
    )  # fmt: skip


def _change(sim: pd.DataFrame, mask: np.ndarray, col: str) -> float:
    return float(sim.loc[mask, f"{col}_sim"].sum() / sim.loc[mask, f"{col}_base"].sum() - 1)


def effect_summary(sim: pd.DataFrame) -> dict[str, float]:
    """Headline effects. "Peaks" are fixed by the situation before the fare, so every calendar is judged on the same days."""
    load = sim["riders_base"] / sim["transit_places"]
    visitor_peak = (sim["visitor_rides_base"] >= sim["visitor_rides_base"].quantile(0.8)).to_numpy()
    transport_peak = (load >= load.quantile(0.8)).to_numpy()
    both = visitor_peak & (load >= load.quantile(0.5)).to_numpy()
    quiet = (sim["visitor_rides_base"] <= sim["visitor_rides_base"].quantile(0.2)).to_numpy()
    base, new = sim["rides_base"], sim["rides_sim"]
    return {
        "visitor_peak_visitor_rides": _change(sim, visitor_peak, "visitor_rides"),
        "visitor_peak_all_riders": _change(sim, visitor_peak, "riders"),
        "transport_peak_all_riders": _change(sim, transport_peak, "riders"),
        "crunch_days_visitor_rides": _change(sim, both, "visitor_rides"),
        "quiet_days_visitor_rides": _change(sim, quiet, "visitor_rides"),
        "rides_change": float(new.sum() / base.sum() - 1),
        "rides_moved_per_year": float(sim["rides_moved_in"].sum()),
        "revenue_base_eur": float(sim["revenue_base_eur"].sum()),
        "revenue_delta_eur": float((sim["revenue_sim_eur"] - sim["revenue_base_eur"]).sum()),
        "mean_price_factor": float(sim["price_factor"].mean()),
    }


# --- inputs ---------------------------------------------------------------------------


def inputs_2027() -> pd.DataFrame:
    fc, runs, cal_days = store.read("forecasts"), store.read("model_runs"), store.read("calendar_days")
    return pricing.expected_signals(pricing.V2, fc, runs, cal_days, signals.city_places()).assign(
        transit_places=lambda d: signals.places_for(d["day"], cal_days, signals.city_places()))


def inputs_observed(full_years_only: bool = True) -> pd.DataFrame:
    s = store.read("city_signals").assign(day=lambda d: pd.to_datetime(d["day"]))
    return s[s["day"].dt.year <= 2024] if full_years_only else s


def amplitudes(scheme: pricing.Scheme) -> dict[str, float]:
    if scheme.amplitude is not None:
        return scheme.amplitude
    return reference.load(schemas.FARE_PRODUCTS).set_index("product_id")["amplitude"].astype(float).to_dict()


def scaled(calendar: pd.DataFrame, scale: float, surcharge: bool = True) -> pd.DataFrame:
    """The same calendar with every price step multiplied by `scale` (0 = flat fare), optionally without surcharges."""
    f = 1 + scale * (calendar["price_factor"].astype(float) - 1)
    return calendar.assign(price_factor=f if surcharge else f.clip(upper=1.0))


def sweep(calendar: pd.DataFrame, inputs: pd.DataFrame, amplitude: dict[str, float],
          scales: tuple[float, ...] = (0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5)) -> pd.DataFrame:
    """Effect and revenue for bigger and smaller price steps, with and without the surcharge, per scenario."""
    rows = []
    for surcharge in (True, False):
        for s in scales:
            cal = scaled(calendar, s, surcharge)
            for sc in SCENARIOS:
                rows.append({"scale": s, "surcharge": surcharge, "scenario_id": sc.scenario_id,
                             **effect_summary(simulate(cal, inputs, sc, amplitude))})  # fmt: skip
    return pd.DataFrame(rows)


def build() -> dict[str, pd.DataFrame]:
    fares_ = store.read("daily_fares").assign(day=lambda d: pd.to_datetime(d["day"]))
    future, past = inputs_2027(), inputs_observed()
    out, summaries = [], []
    for scheme in pricing.SCHEMES.values():
        amp = amplitudes(scheme)
        fid, bid = pricing.calendar_ids(scheme)
        for cal_id, inp in ((fid, future), (bid, past)):
            cal = fares_[(fares_["calendar_id"] == cal_id) & fares_["day"].isin(inp["day"])]
            for sc in SCENARIOS:
                sim = simulate(cal, inp, sc, amp).assign(calendar_id=cal_id)
                out.append(sim)
                summaries.append({"calendar_id": cal_id, "scheme_id": scheme.scheme_id, "scenario_id": sc.scenario_id,
                                  "name": sc.name, **effect_summary(sim)})  # fmt: skip
    sims, summary = pd.concat(out, ignore_index=True), pd.DataFrame(summaries)
    v2_cal = fares_[fares_["calendar_id"] == pricing.calendar_ids(pricing.V2)[0]]
    sw = sweep(v2_cal, future, amplitudes(pricing.V2))
    store.write(sims, "simulation_daily")
    store.write(summary, "simulation_summary")
    store.write(sw, "simulation_sweep")
    scen = pd.DataFrame([asdict(s) for s in SCENARIOS]).astype({"scenario_id": "string", "name": "string"})
    store.write(scen, "scenarios")
    return {"daily": sims, "summary": summary, "sweep": sw}


def main() -> int:
    s = build()["summary"]
    pct = ["visitor_peak_visitor_rides", "crunch_days_visitor_rides", "transport_peak_all_riders", "quiet_days_visitor_rides", "rides_change"]
    show = s[["calendar_id", "scenario_id", *pct]].copy()
    show[pct] = (show[pct] * 100).round(2)
    show["moved_M"] = (s["rides_moved_per_year"] / 1e6).round(2)
    show["revenue_M_eur"] = (s["revenue_delta_eur"] / 1e6).round(1)
    show["base_M_eur"] = (s["revenue_base_eur"] / 1e6).round(0)
    print(show.to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
