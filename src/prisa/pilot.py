"""How to find out whether the fare works: a randomised pilot, and how long it would need.

    uv run python -m prisa.pilot

The simulation runs on assumptions because nobody has measured how visitors
react to a price that changes by the day. A pilot can measure it, if the
price is not always dear on the same kind of day: otherwise "fewer rides on
surcharge days" can't be told apart from "those days are different anyway".

Design: take the days the calendar marks as very busy (and, separately, the
quiet ones). On a random half of them apply the day's price; on the other
half keep the published price. Compare pay-per-trip validations between the
two halves, after removing what the forecast already explains.

Smallest effect such a comparison can detect (80% power, 5% two-sided):

    2.8 x noise x sqrt(2 / days per half)

`noise` is how far a day's rides land from their forecast. We don't have
daily validations by ticket, so it is taken from the forecast errors on the
unseen 2025 data, for visitors and for riders: an operator with the real
validations would do better.
"""

from __future__ import annotations

import sys

import numpy as np
import pandas as pd

from prisa import forecast, pricing, store

Z_POWER = 2.8  # 1.96 (5% two-sided) + 0.84 (80% power)
NOISE_TARGETS = ("city_visitors_outside", "city_transit_riders")


def detectable_effect(noise: float, days_per_half: float) -> float:
    """Smallest relative change in rides a comparison of two halves can detect."""
    return Z_POWER * noise * np.sqrt(2 / days_per_half)


def days_needed(noise: float, effect: float) -> float:
    """Days per half needed to detect a relative change of `effect`."""
    return 2 * (Z_POWER * noise / effect) ** 2


def forecast_noise(target: str) -> float:
    """Spread of log(actual / forecast) on the 2025 holdout: a day's unexplained variation.

    Robust (1.4826 x median absolute deviation), so a handful of exceptional
    days (the blackout of 28 April 2025) don't set it.
    """
    t = forecast.evaluate(target)["test_frame"]
    r = np.log(t["y"] / t["pred"])
    return float(1.4826 * (r - r.median()).abs().median())


def assign(calendar: pd.DataFrame, levels: tuple[int, ...], seed: int = 2027) -> pd.DataFrame:
    """Random half of the days at the given levels get the day's price; the rest keep the published price.

    Randomised within each month so both halves see the same seasons.
    """
    rng = np.random.default_rng(seed)
    c = calendar[calendar["level"].isin(levels)].assign(day=lambda d: pd.to_datetime(d["day"])).sort_values("day")
    arm = pd.Series("published price", index=c.index)
    for idx in c.groupby([c["day"].dt.month, "level"]).groups.values():
        idx = rng.permutation(np.asarray(idx))
        arm.loc[idx[: (len(idx) + rng.integers(0, 2)) // 2]] = "price of the day"
    return c.assign(arm=arm.to_numpy())[["day", "level", "price_factor", "arm"]]


def expected_effects() -> pd.DataFrame:
    """Simulated change in pay-per-trip rides on very busy and on quiet days, per scenario (the effect to detect)."""
    sim = store.read("simulation_daily")
    sim = sim[sim["calendar_id"] == pricing.calendar_ids(pricing.DEFAULT)[0]]
    rows = []
    for sc, g in sim.groupby("scenario_id"):
        for name, mask in (("very busy days", g["level"] == 4), ("quiet days", g["level"] <= 1)):
            rows.append({"scenario_id": sc, "days": name, "n_days": int(mask.sum()),
                         "effect": float(g.loc[mask, "rides_sim"].sum() / g.loc[mask, "rides_base"].sum() - 1)})  # fmt: skip
    return pd.DataFrame(rows)


def build() -> pd.DataFrame:
    noise = max(forecast_noise(t) for t in NOISE_TARGETS)
    out = expected_effects().assign(noise=noise)
    out["days_per_half_one_year"] = out["n_days"] / 2
    out["detectable_in_one_year"] = detectable_effect(noise, out["days_per_half_one_year"])
    out["years_needed"] = days_needed(noise, out["effect"].abs()) / out["days_per_half_one_year"]
    fares_ = store.read("daily_fares")
    cal = fares_[fares_["calendar_id"] == pricing.calendar_ids(pricing.DEFAULT)[0]]
    plan = pd.concat([assign(cal, (4,)), assign(cal, (0, 1), seed=2028)], ignore_index=True)
    store.write(out, "pilot_power")
    store.write(plan, "pilot_plan_2027")
    return out


def main() -> int:
    out = build()
    print(f"noise (a day's rides vs forecast, 2025 holdout): {out['noise'].iloc[0]:.1%}")
    show = out[["scenario_id", "days", "n_days", "effect", "detectable_in_one_year", "years_needed"]].copy()
    show[["effect", "detectable_in_one_year"]] = (show[["effect", "detectable_in_one_year"]] * 100).round(1)
    show["years_needed"] = show["years_needed"].round(1)
    print(show.to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
