"""The 2027 fare calendar: forecasts -> city pressure -> five price levels -> title prices.

    uv run python -m prisa.pricing

Scheme "v2" (the proposal):

  pressure   mean of two percentiles: visitors from outside Catalonia in the
             city, and how full TMB metro and bus are (prisa.signals). Each
             percentile is itself half the day's rank within the year and
             half its rank within its month: the year half keeps "busy"
             meaning the same thing in January and July, the month half gives
             every stay cheaper and dearer days to choose between.

  levels     days are cut into five levels by pressure, with a fixed share
             of the year in each (Scheme.level_shares): how many dear days there are
             is a policy choice, not a side effect of growth.

  price      four prices for five levels: half price on the quietest days,
             a quarter off on quiet ones, the published price on normal and
             busy days, +50% on the very busy ones (about 55 days a year,
             the size of Venice's fee calendar). Other titles follow part of
             that change (fare_products.amplitude). Precedents say small
             differences do nothing, so the steps are large; they also say
             surcharge days are what gets a scheme withdrawn, so there are
             few. The surcharge days pay for part of the discount days
             (prisa.simulate reports the balance).

Scheme "v1" (what we had: discounts only, up to 30%, same for every
pay-per-trip title, pressure = all visitors + trips inside the city ranked
within the month) is rebuilt next to it so the two can be compared: v1
followed everyone's working week, not the people who pay per trip.

The same rules applied to observed 2023-2025 data give the calendars we
*would* have run (backtests), and `level_agreement` checks how often a
calendar set from forecasts lands on the level the day actually deserved.
"""

from __future__ import annotations

import sys
from dataclasses import dataclass, field

import numpy as np
import pandas as pd

from prisa import fares, geo, pressure, reference, schemas, signals, store

LEVELS = pressure.TIERS  # Muy baja ... Muy alta
REFERENCE_FARE_EUR, RESIDENT_TRIPS_30D = 22.80, 40


@dataclass(frozen=True)
class Scheme:
    scheme_id: str
    weights: dict[str, float]  # signal -> weight in the pressure
    seasonal_weight: float  # 1 = rank within the year, 0 = within the month
    level_shares: tuple[float, ...] = (0.10, 0.20, 0.40, 0.15, 0.15)  # share of days per level, quietest first
    level_factors: tuple[float, ...] | None = (0.50, 0.75, 1.00, 1.00, 1.50)  # single-ticket factor per level
    max_discount: float = 0.0  # only for continuous schemes (level_factors None): the v1 curve
    amplitude: dict[str, float] | None = None  # None = the products table
    signals_from: dict[str, str] = field(default_factory=dict)  # signal -> forecast target


V2 = Scheme(
    "v2",
    weights={"visitors_outside": 0.5, "transit_load": 0.5},
    seasonal_weight=0.5,
    signals_from={"visitors_outside": "city_visitors_outside", "transit_riders": "city_transit_riders"},
)
V1 = Scheme(
    "v1",
    weights={"visitors": 0.5, "trips_internal": 0.5},
    seasonal_weight=0.0,
    level_factors=None,
    max_discount=0.30,
    amplitude={"single": 1.0, "t_casual": 1.0, "t_dia": 1.0, "airport": 1.0},
    signals_from={"visitors": "city_visitors", "trips_internal": "city_trips_internal"},
)
SCHEMES = {s.scheme_id: s for s in (V2, V1)}
DEFAULT = V2


def calendar_ids(scheme: Scheme | str) -> tuple[str, str]:
    sid = scheme if isinstance(scheme, str) else scheme.scheme_id
    return f"prisa-2027-{sid}", f"backtest-{sid}"


# --- pressure -------------------------------------------------------------------


def blended_rank(values: pd.Series, day: pd.Series, seasonal_weight: float) -> pd.Series:
    """Percentile of each day: `seasonal_weight` within its year, the rest within its month."""
    by_year = values.groupby(day.dt.year).rank(pct=True)
    by_month = values.groupby(day.dt.to_period("M")).rank(pct=True)
    return seasonal_weight * by_year + (1 - seasonal_weight) * by_month


def city_pressure(df: pd.DataFrame, scheme: Scheme) -> pd.DataFrame:
    """day, expected_pressure (0-1) from a frame holding `day` and one column per signal in the scheme."""
    day = pd.to_datetime(df["day"]).reset_index(drop=True)
    d = df.reset_index(drop=True)
    total = sum(scheme.weights.values())
    p = sum(w * blended_rank(d[col].astype(float), day, scheme.seasonal_weight) for col, w in scheme.weights.items()) / total
    return pd.DataFrame({"day": day, "expected_pressure": p.astype("float64")})


def pressure_from_series(df: pd.DataFrame, cols: list[str], within: str = "year") -> pd.DataFrame:
    """day, expected_pressure: mean percentile of the given columns, ranked within each year or month."""
    scheme = Scheme("adhoc", {c: 1.0 for c in cols}, 1.0 if within == "year" else 0.0)
    return city_pressure(df, scheme)


# --- levels and prices ------------------------------------------------------------


def levels_by_share(expected_pressure: pd.Series, day: pd.Series, shares: tuple[float, ...]) -> pd.Series:
    """0..n-1 per day: each year's days cut by pressure rank so each level holds its share of the year."""
    rank = expected_pressure.groupby(pd.to_datetime(day).dt.year).rank(pct=True, method="first")
    edges = np.cumsum(shares)[:-1]
    return pd.Series(np.searchsorted(edges, rank.to_numpy() - 1e-12, side="left"), index=expected_pressure.index, dtype="Int64")


def v1_factor(expected_pressure: pd.Series, max_discount: float, quiet: float = 0.2, busy: float = 0.6) -> pd.Series:
    """The old curve: full discount at or below `quiet`, none from `busy`, linear between."""
    return 1 - ((busy - expected_pressure) / (busy - quiet)).clip(0, 1) * max_discount


def calendar(pressure_df: pd.DataFrame, calendar_id: str, scheme: Scheme) -> pd.DataFrame:
    out = pressure_df[["day", "expected_pressure"]].reset_index(drop=True).copy()
    if scheme.level_factors is None:
        out["level"] = pd.Series(pressure.level_index(out["expected_pressure"]), dtype="Int64")
        out["price_factor"] = v1_factor(out["expected_pressure"], scheme.max_discount).astype(float)
    else:
        out["level"] = levels_by_share(out["expected_pressure"], out["day"], scheme.level_shares)
        out["price_factor"] = np.asarray(scheme.level_factors, dtype=float)[out["level"].to_numpy(dtype=int)]
    out["tier"] = pd.Series(np.array(LEVELS)[out["level"].to_numpy(dtype=int)], dtype="string")
    out.insert(0, "calendar_id", pd.Series(calendar_id, index=out.index, dtype="string"))
    return schemas.check(out[schemas.DAILY_FARES.column_names], schemas.DAILY_FARES)


def prices(cal: pd.DataFrame, products: pd.DataFrame, scheme: Scheme) -> pd.DataFrame:
    return fares.product_prices(cal, products, scheme.amplitude)


def check_rules(price_table: pd.DataFrame, scheme: Scheme) -> None:
    """The promises the scheme makes; raises if a calendar breaks one."""
    factors = scheme.level_factors or (1 - scheme.max_discount, 1.0)
    if not fares.outside_bounds(price_table, min(factors), max(factors)).empty:
        raise AssertionError("a title's price leaves the scheme's published range")
    if not fares.personal_titles_changed(price_table).empty:
        raise AssertionError("a personal pass (T-usual, T-jove) would change price")
    if not fares.check_resident_fairness(price_table, REFERENCE_FARE_EUR, RESIDENT_TRIPS_30D, ["t_usual", "t_jove"]).empty:
        raise AssertionError("a resident title would cost more per trip than T-usual")


# --- inputs ---------------------------------------------------------------------


def _latest(forecasts: pd.DataFrame, model_runs: pd.DataFrame, target: str) -> pd.Series:
    run = model_runs[model_runs["target"] == target].sort_values("created_at")["run_id"].iloc[-1]
    f = forecasts[(forecasts["run_id"] == run) & (forecasts["zone_id"] == geo.BARCELONA)]
    return f.assign(day=pd.to_datetime(f["day"])).set_index("day")["predicted"].astype(float)


def with_load(df: pd.DataFrame, calendar_days: pd.DataFrame, places: pd.Series) -> pd.DataFrame:
    """Add transit_load = riders / places offered that kind of day, when the frame has riders."""
    if "transit_riders" in df:
        df = df.assign(transit_load=df["transit_riders"] / signals.places_for(df["day"], calendar_days, places))
    return df


def expected_signals(scheme: Scheme, forecasts: pd.DataFrame, model_runs: pd.DataFrame,
                     calendar_days: pd.DataFrame, places: pd.Series) -> pd.DataFrame:
    """The scheme's signals for every forecast day."""
    wide = pd.DataFrame({name: _latest(forecasts, model_runs, target) for name, target in scheme.signals_from.items()})
    return with_load(wide.rename_axis("day").reset_index(), calendar_days, places)


def observed_signals() -> pd.DataFrame:
    """Every signal any scheme uses, as observed 2023-2025."""
    c = store.read("city_day")[["day", "visitors", "trips_internal"]]
    s = store.read("city_signals")
    return c.assign(day=pd.to_datetime(c["day"])).merge(s.assign(day=pd.to_datetime(s["day"])), on="day")


# --- how good is a calendar set a year ahead? -------------------------------------


def level_agreement(scheme: Scheme = DEFAULT) -> dict[str, float]:
    """Set the 2025 levels from a forecast made with 2023-24 data only; compare with the levels 2025 deserved.

    The honest test of a published calendar: not "is the number right" but
    "did each day get the right colour".
    """
    from prisa import forecast

    cal_days, places = store.read("calendar_days"), signals.city_places()
    pred, actual = {}, {}
    for name, target in scheme.signals_from.items():
        t = forecast.evaluate(target)["test_frame"]
        pred[name], actual[name] = t.set_index("day")["pred"], t.set_index("day")["y"]
    frames = [with_load(pd.DataFrame(x).rename_axis("day").reset_index(), cal_days, places) for x in (pred, actual)]
    lv = [calendar(city_pressure(f, scheme), "x", scheme)["level"].to_numpy(dtype=int) for f in frames]
    diff = np.abs(lv[0] - lv[1])
    top, low = lv[1] >= 3, lv[1] <= 1
    return {
        "days": len(diff),
        "same_level": float((diff == 0).mean()),
        "within_one_level": float((diff <= 1).mean()),
        "busy_days_priced_busy": float((lv[0][top] >= 3).mean()),
        "busy_days_discounted": float((lv[0][top] <= 1).mean()),
        "quiet_days_priced_quiet": float((lv[0][low] <= 1).mean()),
        "quiet_days_surcharged": float((lv[0][low] >= 3).mean()),
    }


# --- summaries and build ------------------------------------------------------------


def monthly_summary(daily_fares: pd.DataFrame, price_table: pd.DataFrame) -> pd.DataFrame:
    """Per month: cheaper and dearer days, mean factor, mean single-ticket price, days per level."""
    d = daily_fares.assign(month=pd.to_datetime(daily_fares["day"]).dt.month)
    single = price_table[price_table["product_id"] == "single"].assign(month=lambda x: pd.to_datetime(x["day"]).dt.month)
    out = d.groupby("month").agg(
        days=("day", "size"),
        cheaper_days=("price_factor", lambda s: int((s < 1 - 1e-9).sum())),
        dearer_days=("price_factor", lambda s: int((s > 1 + 1e-9).sum())),
        mean_factor=("price_factor", "mean"),
    )
    out["mean_single_eur"] = single.groupby("month")["price_today_eur"].mean()
    levels = d.pivot_table(index="month", columns="tier", values="day", aggfunc="size", fill_value=0)
    return out.join(levels.reindex(columns=list(LEVELS), fill_value=0)).reset_index()


def build() -> dict[str, pd.DataFrame]:
    products = reference.load(schemas.FARE_PRODUCTS)
    forecasts, runs, cal_days = store.read("forecasts"), store.read("model_runs"), store.read("calendar_days")
    places, observed = signals.city_places(), observed_signals()
    cals, meta, summaries, all_prices = [], [], [], []
    today = pd.Timestamp.now().normalize()
    for scheme in SCHEMES.values():
        fid, bid = calendar_ids(scheme)
        c27 = calendar(city_pressure(expected_signals(scheme, forecasts, runs, cal_days, places), scheme), fid, scheme)
        back = calendar(city_pressure(observed, scheme), bid, scheme)
        cals += [c27, back]
        table = prices(c27, products, scheme)
        check_rules(table, scheme)
        all_prices.append(table)
        summaries.append(monthly_summary(c27, table).assign(calendar_id=fid))
        for cid, cal, year, source in ((fid, c27, 2027, "forecast"), (bid, back, 2023, "observed")):
            meta.append({"calendar_id": cid, "year": year, "scheme_id": scheme.scheme_id, "source": source,
                         "min_factor": float(cal["price_factor"].min()), "max_factor": float(cal["price_factor"].max()),
                         "created_at": today})  # fmt: skip
    daily = pd.concat(cals, ignore_index=True)
    store.write(daily, "daily_fares")
    store.write(pd.concat(all_prices, ignore_index=True), "product_prices_2027")
    summary = pd.concat(summaries, ignore_index=True)
    store.write(summary, "fare_calendar_2027_monthly")
    meta = pd.DataFrame(meta).astype({"calendar_id": "string", "scheme_id": "string", "source": "string", "year": "Int64"})
    store.write(meta, "fare_calendars")
    return {"daily_fares": daily, "summary": summary}


def main() -> int:
    cal = build()["daily_fares"]
    for scheme in SCHEMES.values():
        c27 = cal[cal["calendar_id"] == calendar_ids(scheme)[0]]
        f = c27["price_factor"]
        by_month = f.groupby(pd.to_datetime(c27["day"]).dt.month).mean()
        print(f"{scheme.scheme_id} 2027: {int((f < 1).sum())} cheaper days, {int((f > 1).sum())} dearer days, "
              f"mean factor {f.mean():.3f}; by month: {' '.join(f'{v:.2f}' for v in by_month)}")  # fmt: skip
    a = level_agreement()
    print(f"v2 calendar set a year ahead (2025 holdout, {a['days']} days): same level {a['same_level']:.0%}, "
          f"within one level {a['within_one_level']:.0%}; busy days priced as busy {a['busy_days_priced_busy']:.0%} "
          f"(discounted by mistake {a['busy_days_discounted']:.0%}); quiet days surcharged by mistake {a['quiet_days_surcharged']:.0%}")  # fmt: skip
    return 0


if __name__ == "__main__":
    sys.exit(main())
