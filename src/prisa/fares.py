"""From a day's price level to the price of every title, and the fairness checks.

Policy (scheme "prisa-v2", November 2026):
  * one price level per day for the whole city, published a year ahead;
  * the level sets a factor for the single ticket: below 1 on quiet days,
    above 1 on the busiest days, 1 on normal days;
  * each title follows that change by its own `amplitude` (fare_products):
    the single ticket follows all of it, the T-casual and the T-dia part of
    it, and passes tied to a person (T-usual, T-jove) none of it. The smaller
    and more occasional the ticket, the more its price moves;
  * a trip is charged at the level of the day it is validated, not the day
    the ticket was bought (T-mobilitat validates every trip), so nobody can
    stock up on cheap days to ride on busy ones;
  * the airport ticket stays fixed: the day you land is not a choice;
  * residents are protected by the reference fare: T-usual never changes, and
    anyone who rides often enough pays less per trip with it than with any
    pay-per-trip title on any day (`check_resident_fairness`).

The first scheme (discounts only, same for every title) is kept in
prisa.pricing as "v1" for comparison.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

ROUND_TO_EUR = 0.05  # prices people can read off a calendar


def title_factor(price_factor: pd.Series | np.ndarray, amplitude: pd.Series | np.ndarray | float) -> np.ndarray:
    """A title's own factor: it follows `amplitude` of the single ticket's change from 1."""
    return 1 + np.asarray(amplitude, dtype=float) * (np.asarray(price_factor, dtype=float) - 1)


def round_price(price: pd.Series | np.ndarray, step: float = ROUND_TO_EUR) -> np.ndarray:
    return np.round(np.round(np.asarray(price, dtype=float) / step) * step, 2)


def product_prices(daily_fares: pd.DataFrame, products: pd.DataFrame, amplitude: dict[str, float] | None = None) -> pd.DataFrame:
    """Every title's price on every day. `amplitude` overrides the products table (used by scheme v1)."""
    cols = ["product_id", "price_eur", "kind", "trips_included", "validity_days", "requires_id", "amplitude"]
    p = products[cols].copy()
    if amplitude is not None:
        p["amplitude"] = p["product_id"].map(amplitude).fillna(0.0)
    df = daily_fares.merge(p, how="cross")
    df["price_today_eur"] = round_price(df["price_eur"].astype(float) * title_factor(df["price_factor"], df["amplitude"]))
    return df


def outside_bounds(prices: pd.DataFrame, lowest: float, highest: float) -> pd.DataFrame:
    """Rows where a title costs less than `lowest` or more than `highest` times its published price (empty = fine)."""
    ratio = prices["price_today_eur"] / prices["price_eur"].astype(float)
    tol = ROUND_TO_EUR / prices["price_eur"].astype(float)
    return prices[(ratio < lowest - tol) | (ratio > highest + tol)]


def personal_titles_changed(prices: pd.DataFrame) -> pd.DataFrame:
    """Rows where a title tied to a person (T-usual, T-jove) differs from its published price (empty = fine)."""
    personal = prices[prices["requires_id"].astype(bool)]
    return personal[(personal["price_today_eur"] - personal["price_eur"].astype(float)).abs() > 1e-9]


def per_trip_cost(price_eur: float, trips: float) -> float:
    return price_eur / trips


def check_resident_fairness(prices: pd.DataFrame, reference_price_eur: float, trips_per_30_days: float,
                            resident_products: list[str]) -> pd.DataFrame:
    """Days on which a resident title costs more per trip than the reference (T-usual). Empty = fair.

    T-usual is a 30-day unlimited pass, so it is compared per trip: its price
    divided by the trips a resident makes in 30 days.
    """
    cap = per_trip_cost(reference_price_eur, trips_per_30_days)
    df = prices[prices["product_id"].isin(resident_products)].copy()
    pass_trips = trips_per_30_days * pd.to_numeric(df["validity_days"], errors="coerce") / 30
    trips = pd.to_numeric(df["trips_included"], errors="coerce").fillna(pass_trips)
    df["per_trip_eur"] = df["price_today_eur"] / trips
    return df[df["per_trip_eur"] > cap + 1e-9]


def break_even_trips(reference_price_eur: float, cheapest_per_trip_eur: float) -> float:
    """Trips in 30 days from which the reference pass beats the cheapest pay-per-trip price of the year."""
    return reference_price_eur / cheapest_per_trip_eur
