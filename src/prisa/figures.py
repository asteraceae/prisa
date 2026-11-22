"""The project's charts, written to outputs/figures/ (git-ignored: they show confidential data).

    uv run python -m prisa.figures

Each function takes what it plots and returns the matplotlib Figure, so the
notebooks call the same code and show the same pictures.
"""

from __future__ import annotations

import sys

import matplotlib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from shapely import wkt

from prisa import fares, forecast, geo, pricing, store

FIG_DIR = store.OUTPUTS / "figures"
SEGMENT_COLOURS = {"international": "#1f5c7a", "national": "#7fa7bf", "regional": "#c79a1e"}
TIER_COLOURS = {"Muy baja": "#fbf1e3", "Baja": "#f7d9ae", "Media": "#f0b26b", "Alta": "#db7a3a", "Muy alta": "#9e3a1a"}

plt.rcParams.update({
    "figure.dpi": 110, "savefig.dpi": 150, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.alpha": 0.25, "font.size": 9,
})  # fmt: skip


def city_visitors(city_day: pd.DataFrame, forecasts: pd.DataFrame | None = None) -> plt.Figure:
    """Daily non-resident visitors by segment (7-day mean), with the 2027 forecast if given."""
    c = city_day.set_index(pd.to_datetime(city_day["day"]))
    fig, ax = plt.subplots(figsize=(10, 3.6))
    bottom = np.zeros(len(c))
    for seg, colour in SEGMENT_COLOURS.items():
        v = c[f"visitors_{seg}"].rolling(7, center=True, min_periods=1).mean().to_numpy()
        ax.fill_between(c.index, bottom / 1e3, (bottom + v) / 1e3, color=colour, alpha=0.85, lw=0, label=seg)
        bottom += v
    if forecasts is not None:
        f = forecasts.set_index("day")
        ax.plot(f.index, f["predicted"].rolling(7, center=True, min_periods=1).mean() / 1e3, color="black", lw=1,
                label="2027 forecast (level held at 2025)")  # fmt: skip
        ax.fill_between(f.index, f["lower"] / 1e3, f["upper"] / 1e3, color="black", alpha=0.08, lw=0)
    ax.set_ylabel("visitors present (thousands)")
    ax.set_title("Non-resident visitors in Barcelona per day (7-day mean)")
    ax.legend(loc="upper left", ncols=4, frameon=False)
    return fig


def holdout(ev: dict, title: str) -> plt.Figure:
    """Forecast vs actual on the unseen Jan-Aug 2025 holdout (city series)."""
    t = ev["test_frame"].sort_values("day")
    fig, ax = plt.subplots(figsize=(10, 3.2))
    ax.plot(t["day"], t["y"] / 1e3, color="black", lw=1, label="actual")
    ax.plot(t["day"], t["pred"] / 1e3, color="#1f5c7a", lw=1.2, label=f"model (rank corr {ev['model']['spearman']:.2f})")
    ax.plot(t["day"], t["pred_baseline"] / 1e3, color="#c79a1e", lw=1, ls="--",
            label=f"weekday x month average (rank corr {ev['baseline']['spearman']:.2f})")  # fmt: skip
    ax.set_ylabel("thousands")
    ax.set_title(title)
    ax.legend(loc="lower right", frameon=False)
    return fig


def barri_map(values: pd.Series, geometry: pd.DataFrame, title: str, cmap: str = "YlOrBr", label: str = "",
              center: float | None = None) -> plt.Figure:
    """Choropleth of one value per barri (index = zone_id); `center` gives a diverging scale around that value."""
    fig, ax = plt.subplots(figsize=(6.5, 6))
    vmin, vmax = np.nanpercentile(values, 2), np.nanpercentile(values, 98)
    if center is None:
        norm = matplotlib.colors.Normalize(vmin=vmin, vmax=vmax)
    else:
        span = max(center - vmin, vmax - center)
        norm = matplotlib.colors.TwoSlopeNorm(vcenter=center, vmin=center - span, vmax=center + span)
    cm = plt.get_cmap(cmap)
    for r in geometry.itertuples():
        shape = wkt.loads(r.wkt_wgs84)
        polys = shape.geoms if hasattr(shape, "geoms") else [shape]
        v = values.get(r.zone_id, np.nan)
        for poly in polys:
            x, y = poly.exterior.xy
            ax.fill(x, y, color=cm(norm(v)) if pd.notna(v) else "#dddddd", ec="white", lw=0.4)
    ax.set_aspect(1 / np.cos(np.radians(41.39)))
    ax.axis("off")
    ax.set_title(title)
    fig.colorbar(matplotlib.cm.ScalarMappable(norm=norm, cmap=cm), ax=ax, shrink=0.6, label=label)
    return fig


def calendar_heatmap(daily_fares: pd.DataFrame, title: str, single_eur: float = 2.90) -> plt.Figure:
    """One row per month, one cell per day, coloured by level, labelled with the single-ticket price when it changes."""
    d = daily_fares.assign(day=pd.to_datetime(daily_fares["day"]))
    tiers = list(TIER_COLOURS)
    fig, ax = plt.subplots(figsize=(11, 4.2))
    for r in d.itertuples():
        m, dom = r.day.month, r.day.day
        ax.add_patch(plt.Rectangle((dom - 0.5, 12.5 - m), 1, 1, color=TIER_COLOURS[r.tier], ec="white", lw=0.6))
        if abs(r.price_factor - 1) > 0.005:
            ax.text(dom, 13 - m, f"{fares.round_price(single_eur * r.price_factor):.2f}", ha="center", va="center", fontsize=5,
                    color="white" if r.tier in ("Alta", "Muy alta") else "#3d1d08")  # fmt: skip
        if r.day.day_of_week >= 5:
            ax.plot([dom - 0.45, dom + 0.45], [12.55 - m, 12.55 - m], color="#14213d", lw=0.6)
    ax.set_xlim(0.5, 31.5)
    ax.set_ylim(0.5, 12.5)
    ax.set_yticks(range(12, 0, -1), ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])
    ax.set_xticks(range(1, 32))
    ax.tick_params(length=0, labelsize=7)
    ax.grid(False)
    handles = [plt.Rectangle((0, 0), 1, 1, color=TIER_COLOURS[t]) for t in tiers]
    ax.legend(handles, [f"{t}" for t in tiers], ncols=5, loc="upper center", bbox_to_anchor=(0.5, -0.06), frameon=False)
    ax.set_title(title + "  (cell text = single ticket, EUR, when it differs from 2.90; underline = weekend)")
    return fig


SCHEME_COLOURS = {"v1": "#c79a1e", "v2": "#1f5c7a"}
SCHEME_NAMES = {"v1": "first scheme (discounts only)", "v2": "new scheme (four prices)"}
DAY_NAMES = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def signals_by_weekday(signals: pd.DataFrame, city_day: pd.DataFrame, v1: pd.DataFrame, v2: pd.DataFrame) -> plt.Figure:
    """Why the first scheme pointed the wrong way: each signal and each scheme's price by day of the week."""
    s = signals.assign(day=pd.to_datetime(signals["day"])).set_index("day")
    c = city_day.assign(day=pd.to_datetime(city_day["day"])).set_index("day")
    old = (c["visitors"] / c["visitors"].mean() + c["trips_internal"] / c["trips_internal"].mean()) / 2
    series = {"visitors from outside Catalonia": (s["visitors_outside"], "#1f5c7a"),
              "public transport load (riders / places)": (s["transit_load"], "#9e3a1a"),
              "all visitors + trips (what the first scheme followed)": (old, "#c79a1e")}  # fmt: skip
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.4))
    for label, (v, colour) in series.items():
        v = v.astype(float)
        rel = (v / v.mean()).groupby(v.index.day_of_week).mean() * 100
        axes[0].plot(range(7), rel, color=colour, lw=2, marker="o", ms=4, label=label)
    axes[0].axhline(100, color="grey", lw=0.6)
    axes[0].set_xticks(range(7), DAY_NAMES)
    axes[0].set_ylabel("index (average day = 100)")
    axes[0].set_title("How busy each day of the week is, 2023-2025")
    axes[0].legend(frameon=False, fontsize=7, loc="lower left")
    w = 0.38
    for i, (sid, cal) in enumerate((("v1", v1), ("v2", v2))):
        f = cal.assign(day=pd.to_datetime(cal["day"]))
        mean = f.groupby(f["day"].dt.day_of_week)["price_factor"].mean() * 2.90
        axes[1].bar(np.arange(7) + (i - 0.5) * w, mean, w * 0.92, color=SCHEME_COLOURS[sid], label=SCHEME_NAMES[sid])
    axes[1].axhline(2.90, color="grey", lw=0.6)
    axes[1].set_xticks(range(7), DAY_NAMES)
    axes[1].set_ylim(2.0, 3.5)
    axes[1].set_ylabel("mean single ticket, EUR")
    axes[1].set_title("Mean 2027 price by day of the week")
    axes[1].legend(frameon=False, fontsize=7, loc="upper left")
    fig.tight_layout()
    return fig


def scheme_comparison(summary: pd.DataFrame) -> plt.Figure:
    """The two schemes side by side: rides taken off visitor-peak days, and revenue, per scenario."""
    s = summary[summary["calendar_id"].str.startswith("prisa-2027")]
    scen = list(dict.fromkeys(s["scenario_id"]))
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.4))
    w = 0.38
    panels = (("visitor_peak_visitor_rides", 100, "change in visitor rides, %", "Busiest fifth of days for visitors"),
              ("revenue_delta_eur", 1e-6, "EUR million per year", "Pay-per-trip revenue"))  # fmt: skip
    for ax, (col, k, ylabel, title) in zip(axes, panels):
        for i, sid in enumerate(("v1", "v2")):
            g = s[s["scheme_id"] == sid].set_index("scenario_id").reindex(scen)
            x = np.arange(len(scen)) + (i - 0.5) * w
            bars = ax.bar(x, g[col] * k, w * 0.92, color=SCHEME_COLOURS[sid], label=SCHEME_NAMES[sid])
            ax.bar_label(bars, fmt="%.1f", fontsize=7, padding=2)
        ax.axhline(0, color="grey", lw=0.6)
        ax.set_xticks(range(len(scen)), [f"scenario {x}" for x in scen])
        ax.set_ylabel(ylabel)
        ax.set_title(title)
        ax.margins(y=0.15)
    axes[0].legend(frameon=False, fontsize=7)
    fig.tight_layout()
    return fig


def price_step_sweep(sweep: pd.DataFrame) -> plt.Figure:
    """Bigger and smaller price steps: effect on visitor-peak days and cost, with and without surcharge days."""
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.4), sharex=True)
    colours = {"A": "#7fa7bf", "B": "#1f5c7a", "C": "#14213d"}
    for sc, colour in colours.items():
        for surcharge, ls in ((True, "-"), (False, "--")):
            g = sweep[(sweep["scenario_id"] == sc) & (sweep["surcharge"] == surcharge)].sort_values("scale")
            label = f"scenario {sc}" + ("" if surcharge else ", discounts only")
            kw = {"color": colour, "ls": ls, "lw": 2 if surcharge else 1.2, "label": label}
            axes[0].plot(g["scale"] * 50, g["visitor_peak_visitor_rides"] * 100, **kw)
            axes[1].plot(g["scale"] * 50, g["revenue_delta_eur"] / 1e6, **kw)
    for ax in axes:
        ax.axvline(50, color="grey", lw=0.6)
        ax.axhline(0, color="grey", lw=0.6)
        ax.set_xlabel("largest price step on the single ticket, +/- %  (proposal: 50)")
    axes[0].set_ylabel("visitor rides on visitor-peak days, %")
    axes[0].set_title("Effect on the busiest fifth of days")
    axes[1].set_ylabel("EUR million per year")
    axes[1].set_title("Pay-per-trip revenue")
    axes[1].legend(frameon=False, fontsize=7)
    fig.tight_layout()
    return fig


def precedents(precedents: pd.DataFrame, summary: pd.DataFrame) -> plt.Figure:
    """Measured shifts elsewhere next to what the simulation assumes for PRISA."""
    p = precedents.sort_values("shift_pct")
    labels = [f"{r.place} {r.year}: {r.price_change} ({r.unit})" for r in p.itertuples()]
    values = p["shift_pct"].tolist()
    colours = ["#9e9e9e"] * len(p)
    s = summary[(summary["calendar_id"] == "prisa-2027-v2") & summary["scenario_id"].isin(["A", "B", "C"])]
    for r in s.itertuples():
        labels.append(f"PRISA scenario {r.scenario_id}: half price to +50% (day, simulated)")
        values.append(-100 * r.visitor_peak_visitor_rides)
        colours.append(SCHEME_COLOURS["v2"])
    fig, ax = plt.subplots(figsize=(9, 3.8))
    bars = ax.barh(range(len(values)), values, color=colours, height=0.7)
    ax.bar_label(bars, fmt="%.1f%%", fontsize=7, padding=3)
    ax.set_yticks(range(len(values)), labels, fontsize=7)
    ax.set_xlabel("share of the targeted peak travel that moved or disappeared, %")
    ax.set_title("Peak travel moved by a price change: measured elsewhere (grey), assumed here (blue)")
    ax.grid(axis="y", visible=False)
    fig.tight_layout()
    return fig


def save(fig: plt.Figure, name: str) -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG_DIR / f"{name}.png", bbox_inches="tight")
    plt.close(fig)


def build() -> list[str]:
    city = store.read("city_day")
    fc, runs = store.read("forecasts"), store.read("model_runs")
    run = runs[runs["target"] == "city_visitors"].sort_values("created_at")["run_id"].iloc[-1]
    f27 = fc[(fc["run_id"] == run) & (fc["zone_id"] == geo.BARCELONA)]
    save(city_visitors(city, f27), "01_city_visitors")
    save(holdout(forecast.evaluate("city_visitors"), "City visitors, Jan-Aug 2025 (not seen in training)"), "02_holdout_city_visitors")

    geom = store.read("barri_geometry")
    bd = store.read("barri_day")
    # per km2, not per resident: barris with almost no residents (the port, Zona Franca) blow up a per-resident map
    area = store.read("zones").set_index("zone_id")["area_km2"]
    dens = bd.groupby("zone_id")["visitors"].mean() / area.reindex(bd["zone_id"].unique())
    save(barri_map(dens / 1e3, geom, "Non-resident visitors present per km2 (mean day, 2023-2025)",
                   label="thousand visitors / km2"), "03_map_visitor_density")  # fmt: skip
    summer = bd[pd.to_datetime(bd["day"]).dt.month.isin([7, 8])].groupby("zone_id")["visitors"].mean()
    winter = bd[pd.to_datetime(bd["day"]).dt.month.isin([1, 2])].groupby("zone_id")["visitors"].mean()
    save(barri_map(summer / winter, geom, "Summer vs winter visitors (Jul-Aug / Jan-Feb)", cmap="RdBu_r",
                   label="ratio (1 = no change)", center=1.0), "04_map_summer_winter")  # fmt: skip

    fares_ = store.read("daily_fares")
    cal = {sid: fares_[fares_["calendar_id"] == pricing.calendar_ids(sid)[0]] for sid in pricing.SCHEMES}
    for old in FIG_DIR.glob("0[5-9]_*.png"):
        old.unlink()
    save(signals_by_weekday(store.read("city_signals"), city, cal["v1"], cal["v2"]), "05_signals_and_price_by_weekday")
    save(calendar_heatmap(cal["v2"], "PRISA fare calendar 2027"), "06_calendar_2027")
    save(calendar_heatmap(cal["v1"], "First scheme, 2027 (for comparison)"), "06_calendar_2027_first_scheme")
    summary = store.read("simulation_summary")
    save(scheme_comparison(summary), "07_schemes_compared")
    save(price_step_sweep(store.read("simulation_sweep")), "08_price_step_sweep")
    save(precedents(pd.read_csv(store.REFERENCE / "precedents.csv"), summary), "09_precedents")
    return sorted(p.name for p in FIG_DIR.glob("*.png"))


def main() -> int:
    matplotlib.use("Agg")  # files only; notebooks keep their inline backend
    for name in build():
        print(FIG_DIR / name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
