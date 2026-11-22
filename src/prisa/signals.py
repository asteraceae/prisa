"""The two daily signals the fare follows: visitors in the city and how full public transport is.

    uv run python -m prisa.signals

A pay-per-trip fare can only steer the people who pay per trip. Residents and
commuters ride on flat passes (T-usual is about 70% of validations), so the
price should follow (a) how many of the people who do pay per trip are in
town and (b) how much room there is on the vehicles that day.

  visitors_outside  unique visitors from outside Catalonia present in
                    Barcelona (Telefónica tourism T2: international +
                    national). Visitors from the rest of Catalonia are
                    left out: they are mostly commuters and regular
                    travellers on passes, whom this fare cannot reach.

  transit_load      estimated riders on TMB metro and bus / places offered.
                    TMB publishes riders per month and per average working
                    day, not per day; Telefónica gives trips per day with no
                    mode. Each month's published riders are spread over its
                    days in proportion to that day's Telefónica trips,
                    working days and non-working days separately, so both
                    published numbers are met exactly. Places come from the
                    timetable (GTFS) for that kind of day at 4 people/m2.

The two need not move together: transport load follows the working week,
visitors follow the tourist season. A day is only "very busy" when both are
high. `main` prints how they compare.

TMB ridership files are for non-commercial use: they calibrate, they are not
redistributed.
"""

from __future__ import annotations

import sys

import numpy as np
import pandas as pd

from prisa import reference, saturation, schemas, store

DENSITY = 4.0  # people/m2 standing: the planning standard for a full but acceptable vehicle
OPERATOR = "tmb"


def daily_ridership(activity: pd.DataFrame, monthly: pd.DataFrame) -> pd.Series:
    """Spread published monthly riders over days.

    `activity`: day, activity (any daily series proportional to travel), working (bool).
    `monthly`:  month (first day), total, avg_weekday.
    Working days share avg_weekday x their count; the other days share the rest.
    """
    a = activity.assign(day=pd.to_datetime(activity["day"]))
    a["month"] = a["day"].dt.to_period("M").dt.to_timestamp()
    m = monthly.assign(month=pd.to_datetime(monthly["month"])).set_index("month")
    n_working = a.groupby("month")["working"].sum()
    working_total = m["avg_weekday"] * n_working
    block = np.where(a["working"], a["month"].map(working_total), a["month"].map(m["total"] - working_total))
    share = a["activity"] / a.groupby(["month", "working"])["activity"].transform("sum")
    return pd.Series(np.asarray(block, dtype=float) * share.to_numpy(), index=activity.index, name="transit_riders")


def places_by_daytype(service: pd.DataFrame, lines: pd.DataFrame, vehicle_types: pd.DataFrame,
                      density: float = DENSITY, operator: str = OPERATOR) -> pd.Series:
    """Places offered per kind of day: vehicles run on each line and direction x vehicle capacity."""
    cap = saturation.capacity_at(vehicle_types, density).set_index("vehicle_type")["capacity"]
    ln = lines[lines["operator"] == operator]
    s = service.merge(ln[["line_id", "vehicle_type"]], on="line_id")
    s["places"] = s["departures"] * s["vehicle_type"].map(cap)
    # a vehicle run is counted once, at the line's busiest stop, not at every stop it calls at
    return s.groupby(["line_id", "direction", "day_type"])["places"].max().groupby("day_type").sum().astype(float)


def monthly_ridership(ridership: pd.DataFrame, source: str = "tmb_transparencia") -> pd.DataFrame:
    r = ridership[(ridership["period"] == "month") & (ridership["source"] == source)]
    out = r.pivot_table(index="period_start", columns="statistic", values="passengers", aggfunc="sum")
    return out.rename_axis("month").reset_index()[["month", "total", "avg_weekday"]]


def places_for(days: pd.Series, calendar_days: pd.DataFrame, places: pd.Series) -> np.ndarray:
    return saturation.day_types(calendar_days, pd.Series(pd.to_datetime(days)).reset_index(drop=True)).map(places).to_numpy(dtype=float)


def city_places() -> pd.Series:
    return places_by_daytype(store.read("service_by_daytype"), store.read("lines"), reference.load(schemas.VEHICLE_TYPES))


def build() -> pd.DataFrame:
    city, cal = store.read("city_day"), store.read("calendar_days")
    d = pd.DataFrame({"day": pd.to_datetime(city["day"])})
    d["visitors_outside"] = (city["visitors_international"] + city["visitors_national"]).astype(float).to_numpy()
    kind = saturation.day_types(cal, d["day"])
    act = pd.DataFrame({"day": d["day"], "working": (kind == "weekday").to_numpy(),
                        "activity": (city["trips_internal"] + city["trips_into_city"]).astype(float).to_numpy()})  # fmt: skip
    d["transit_riders"] = daily_ridership(act, monthly_ridership(store.read("ridership"))).to_numpy()
    d["transit_places"] = kind.map(city_places()).to_numpy(dtype=float)
    d["transit_load"] = d["transit_riders"] / d["transit_places"]
    out = schemas.check(d[schemas.CITY_SIGNALS.column_names], schemas.CITY_SIGNALS)
    store.write(out, "city_signals")
    return out


def main() -> int:
    s = build().set_index("day")
    kind = np.where(s.index.day_of_week == 6, "Sun", np.where(s.index.day_of_week == 5, "Sat", "Mon-Fri"))
    print(f"city_signals: {len(s)} days")
    print(s.groupby(kind)[["transit_riders", "transit_load", "visitors_outside"]].mean().round(3).to_string())
    print(f"rank correlation visitors vs load: {s['visitors_outside'].corr(s['transit_load'], method='spearman'):.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
