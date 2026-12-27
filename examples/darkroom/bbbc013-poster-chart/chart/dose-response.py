"""Dose-response chart for the BBBC013 example poster (Find Nuclei Team, 2026-12-04).

Reads the phenotype the public analysis run names (examples/bbbc013, its `joined` folder), counts the share of positive cells in every well,
fits a four-parameter logistic per compound to every well's share, and writes:

- dose-response.csv: one row per well (counts, share, dose in uM, fitted value, residual).
- fit.json: the fit per compound (parameters, 95 % intervals, residuals, checks).
- dose-response.svg: the chart, text kept as text, sized for its place on the A0 poster (450 x 250 mm).

Share of positive cells = cells classed "positive" / every cell object in the well, excluded cells included, as
Darkroom's heatmap and facts table count it. Doses are converted to uM by exact powers of ten (nM / 1000).

Run from anywhere with the analysis environment (numpy, scipy, matplotlib, pyarrow):
    python -I dose-response.py [path to examples/bbbc013]
"""

import csv
import json
import logging
import math
import re
import sys
from pathlib import Path

import matplotlib

matplotlib.use("svg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pyarrow.parquet as pq  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402
from scipy.optimize import curve_fit  # noqa: E402

HERE = Path(__file__).resolve().parent
PLATE = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parents[2] / "bbbc013"
RUN = PLATE / "BBBC013.zarr.analytics" / "0b1e47a7-stardist-cellpose" / "cells"

# The plate map's colours in the poster (key "Compound and control": each series' end colour and the controls).
COLOURS = {"Wortmannin": "#56B4E9", "LY294002": "#E69F00"}
CONTROL_COLOURS = {"negative": "#D4D4D4", "positive": "#595959"}
TO_UM = {"nM": 1e-3, "uM": 1.0, "µM": 1.0, "mM": 1e3}

BOOTSTRAPS = 2000
SEED = 20261204
FONT = ["Liberation Sans", "Arial", "Helvetica", "DejaVu Sans"]
# Reason: Liberation Sans is the poster's font but is often not installed; the SVG names it first and the next one
# found sets the layout, so the missing-font warnings say nothing useful.
logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)


def four_pl(log_dose, bottom, top, log_ec50, hill):
    """
    Four-parameter logistic on log10 dose.

    Args:
        log_dose (np.ndarray): log10 of the dose in uM.
        bottom (float): Response at no dose (%).
        top (float): Response at full effect (%).
        log_ec50 (float): log10 of the dose at half effect (uM).
        hill (float): Hill slope.

    Returns:
        np.ndarray: Share of positive cells (%).
    """
    return bottom + (top - bottom) / (1.0 + 10.0 ** ((log_ec50 - log_dose) * hill))


def read_wells():
    """
    Per-well counts from the run, joined to the plate map.

    Returns:
        list[dict]: One row per well with compound, dose, control and the share of positive cells.
    """
    scores = pq.read_table(RUN / "phenotype_scores.parquet", columns=["object_id", "phenotype_class"]).to_pylist()
    wells_of = {
        r["object_id"]: r["well_id"]
        for r in pq.read_table(RUN / "measurements.parquet", columns=["object_id", "well_id"]).to_pylist()
    }
    counts = {}
    for r in scores:
        c = counts.setdefault(wells_of[r["object_id"]], {"cells": 0, "positive": 0})
        c["cells"] += 1
        c["positive"] += r["phenotype_class"] == "positive"
    rows = []
    with open(PLATE / "BBBC013_platemap.csv", newline="", encoding="utf-8") as f:
        for m in csv.DictReader(f):
            c = counts.get(m["well"], {"cells": 0, "positive": 0})
            dose = float(m["dose"]) if m["dose"] else None
            rows.append(
                {
                    "well": m["well"],
                    "compound": m["compound"] or "",
                    "dose": m["dose"],
                    "dose_unit": m["dose_unit"],
                    "dose_uM": dose * TO_UM[m["dose_unit"]] if dose is not None else None,
                    "control": m["control_type"] or "",
                    "replicate": int(m["replicate"]),
                    "cells": c["cells"],
                    "positive": c["positive"],
                    "share_pct": 100.0 * c["positive"] / c["cells"] if c["cells"] else None,
                }
            )
    return rows


def fit(x, y):
    """
    Least-squares four-parameter logistic fit.

    Args:
        x (np.ndarray): log10 dose (uM).
        y (np.ndarray): Share of positive cells (%).

    Returns:
        np.ndarray: bottom, top, log EC50, Hill slope.
    """
    p0 = [y.min(), y.max(), float(np.median(x)), 1.0]
    # Reason: bounds keep the plateaus on the 0 to 100 % scale and the EC50 within two decades of the doses.
    lo = [-5.0, 0.0, x.min() - 2.0, 0.05]
    hi = [100.0, 105.0, x.max() + 2.0, 30.0]
    p, _ = curve_fit(four_pl, x, y, p0=p0, bounds=(lo, hi), maxfev=20000)
    return p


def analyse(rows, compound):
    """
    Fit one compound, bootstrap over wells, and check the fit.

    Args:
        rows (list[dict]): Every well.
        compound (str): Compound name.

    Returns:
        dict: Fit, intervals, residuals and checks.
    """
    ws = [r for r in rows if r["compound"] == compound and not r["control"] and r["share_pct"] is not None]
    x = np.log10([r["dose_uM"] for r in ws])
    y = np.array([r["share_pct"] for r in ws])
    p = fit(x, y)
    pred = four_pl(x, *p)
    res = y - pred
    for r, f in zip(ws, pred):
        r["fitted_pct"] = float(f)
        r["residual_pct"] = float(r["share_pct"] - f)
    # Reason: wells are the unit; resample the four replicate wells within each dose so every dose stays in.
    rng = np.random.default_rng(SEED)
    groups = [np.flatnonzero(x == d) for d in np.unique(x)]
    boots, failed = [], 0
    for _ in range(BOOTSTRAPS):
        idx = np.concatenate([rng.choice(g, size=len(g), replace=True) for g in groups])
        try:
            boots.append(fit(x[idx], y[idx]))
        except RuntimeError:
            failed += 1
    boots = np.array(boots)
    ci = {k: [float(v) for v in np.percentile(boots[:, i], [2.5, 97.5])] for i, k in enumerate(["bottom", "top", "log_ec50", "hill"])}
    span = p[1] - p[0]
    low_end, high_end = four_pl(np.array([x.min(), x.max()]), *p)
    checks = {
        "ec50_inside_doses": bool(x.min() <= p[2] <= x.max()),
        "ec50_interval_inside_doses": bool(x.min() <= ci["log_ec50"][0] and ci["log_ec50"][1] <= x.max()),
        "bottom_reached": bool((low_end - p[0]) <= 0.1 * span),
        "top_reached": bool((p[1] - high_end) <= 0.1 * span),
        "hill_at_bound_in_bootstraps_pct": float(100.0 * np.mean(boots[:, 3] >= 29.9)),
    }
    good = checks["ec50_inside_doses"] and checks["ec50_interval_inside_doses"] and checks["bottom_reached"] and checks["top_reached"]
    ss_res = float(np.sum(res**2))
    ss_tot = float(np.sum((y - y.mean()) ** 2))
    return {
        "compound": compound,
        "wells": len(ws),
        "model": "share = bottom + (top - bottom) / (1 + 10^((logEC50 - log10 dose) * hill)), dose in uM",
        "fit": {"bottom_pct": float(p[0]), "top_pct": float(p[1]), "log10_ec50_uM": float(p[2]), "ec50_uM": float(10 ** p[2]), "hill": float(p[3])},
        "ci95_bootstrap": {
            "method": f"{BOOTSTRAPS} resamples of the wells within each dose (percentile interval), seed {SEED}",
            "failed_fits": failed,
            "bottom_pct": ci["bottom"],
            "top_pct": ci["top"],
            "ec50_uM": [10 ** ci["log_ec50"][0], 10 ** ci["log_ec50"][1]],
            "hill": ci["hill"],
        },
        "residuals": {"rmse_pct": math.sqrt(ss_res / len(ws)), "r_squared": 1 - ss_res / ss_tot, "max_abs_pct": float(np.max(np.abs(res)))},
        "checks": checks,
        "good": bool(good),
    }


def nice(v):
    """
    A dose in uM written with three significant figures.

    Args:
        v (float): Dose in uM.

    Returns:
        str: The dose as text.
    """
    return f"{v:#.3g}"


def caption(a):
    """
    The chart's line for one compound: the EC50 with its interval, or why there is none.

    Args:
        a (dict): One compound's analysis.

    Returns:
        str: Caption text.
    """
    if not a["good"]:
        why = []
        c = a["checks"]
        if not c["bottom_reached"]:
            why.append("the lowest doses do not reach the bottom")
        if not c["top_reached"]:
            why.append("the highest doses do not reach the top")
        if not (c["ec50_inside_doses"] and c["ec50_interval_inside_doses"]):
            why.append("the EC50 is not bounded by the doses")
        return f"{a['compound']}: no EC50, " + " and ".join(why)
    lo, hi = a["ci95_bootstrap"]["ec50_uM"]
    hlo, hhi = a["ci95_bootstrap"]["hill"]
    return (
        f"{a['compound']}: EC50 {nice(a['fit']['ec50_uM'])} µM (95 % CI {nice(lo)} to {nice(hi)}),"
        f" Hill slope {a['fit']['hill']:.1f} ({hlo:.1f} to {hhi:.1f})"
    )


def draw(rows, fits, out):
    """
    The chart as SVG, text as text.

    Args:
        rows (list[dict]): Every well.
        fits (dict): Analysis per compound.
        out (Path): SVG path.
    """
    plt.rcParams.update({"svg.fonttype": "none", "font.family": FONT, "font.size": 24, "axes.linewidth": 1.5, "svg.hashsalt": "bbbc013"})
    fig = plt.figure(figsize=(450 / 25.4, 250 / 25.4))
    ax = fig.add_axes([0.105, 0.26, 0.64, 0.70])
    for kind, label in (("negative", "− control"), ("positive", "+ control")):
        ys = [r["share_pct"] for r in rows if r["control"] == kind]
        ax.axhspan(min(ys), max(ys), color=CONTROL_COLOURS[kind], alpha=0.35 if kind == "positive" else 0.6, lw=0, zorder=0)
    xs_all = []
    for compound, colour in COLOURS.items():
        ws = [r for r in rows if r["compound"] == compound and not r["control"]]
        d = np.array([r["dose_uM"] for r in ws])
        y = np.array([r["share_pct"] for r in ws])
        xs_all += list(d)
        ax.scatter(d, y, s=110, color=colour, edgecolors="#333333", linewidths=0.8, zorder=3)
        doses = np.unique(d)
        means = [y[d == v].mean() for v in doses]
        # Reason: plain line segments, not a "_" marker: some SVG-to-PDF converters drop stroke-only markers.
        ax.hlines(means, doses / 1.3, doses * 1.3, color="#1a1a1a", lw=3.5, zorder=4)
        a = fits[compound]
        if a["good"]:
            xx = np.linspace(np.log10(doses.min()), np.log10(doses.max()), 300)
            f = a["fit"]
            ax.plot(10**xx, four_pl(xx, f["bottom_pct"], f["top_pct"], f["log10_ec50_uM"], f["hill"]), color=colour, lw=4.5, zorder=2)
    ax.set_xscale("log")
    ax.set_xlim(min(xs_all) / 2.5, max(xs_all) * 2.5)
    ax.set_ylim(0, 100)
    ax.set_yticks([0, 25, 50, 75, 100])
    ax.set_xticks([1e-3, 1e-2, 1e-1, 1, 10, 100])
    ax.set_xticklabels(["0.001", "0.01", "0.1", "1", "10", "100"])
    ax.tick_params(labelsize=24, width=1.5, length=8)
    ax.tick_params(which="minor", width=1, length=4)
    ax.set_xlabel("Dose (µM, log scale)", fontsize=28, labelpad=10)
    ax.set_ylabel("Positive cells (%)", fontsize=28, labelpad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    handles = [
        Line2D([], [], marker="o", ls="none", ms=12, mfc=COLOURS["Wortmannin"], mec="#333333", label="Wortmannin"),
        Line2D([], [], marker="o", ls="none", ms=12, mfc=COLOURS["LY294002"], mec="#333333", label="LY294002"),
        Line2D([], [], color="#1a1a1a", lw=3.5, label="Mean per dose"),
        Line2D([], [], color="#808080", lw=4.5, label="Four-parameter\nlogistic fit"),
        Patch(color=CONTROL_COLOURS["negative"], alpha=0.6, lw=0, label="− control wells"),
        Patch(color=CONTROL_COLOURS["positive"], alpha=0.35, lw=0, label="+ control wells"),
    ]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.77, 0.95), frameon=False, fontsize=24, handlelength=1.6, labelspacing=0.7)
    fig.text(0.77, 0.46, "Each dot is one well,\nfour wells per dose.\nA band spans its\ncontrol wells.\n95 % CI: bootstrap\nover the wells.", fontsize=24, va="top", linespacing=1.3)
    fig.text(0.02, 0.075, caption(fits["Wortmannin"]), fontsize=24)
    fig.text(0.02, 0.02, caption(fits["LY294002"]), fontsize=24)
    fig.savefig(out, format="svg", metadata={"Date": None, "Creator": None})
    # Reason: the RDF block names outside addresses; nothing in it is drawn, so the picture holds only what it shows.
    out.write_text(re.sub(r"\s*<metadata>.*?</metadata>", "", out.read_text(encoding="utf-8"), flags=re.S), encoding="utf-8")


def main():
    """Read the run, fit, and write the table, the fit and the chart beside this script."""
    rows = read_wells()
    fits = {c: analyse(rows, c) for c in COLOURS}
    cols = ["well", "compound", "dose", "dose_unit", "dose_uM", "control", "replicate", "cells", "positive", "share_pct", "fitted_pct", "residual_pct"]
    with open(HERE / "dose-response.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for r in rows:
            w.writerow(["" if r.get(k) is None else (f"{r[k]:.6g}" if isinstance(r.get(k), float) else r[k]) for k in cols])
    for a in fits.values():
        a["residual_per_well_pct"] = {r["well"]: round(r["residual_pct"], 3) for r in rows if r["compound"] == a["compound"] and "residual_pct" in r}
        a["caption"] = caption(a)
    (HERE / "fit.json").write_text(json.dumps({"source": str(RUN.relative_to(PLATE.parent)), "fits": fits}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    draw(rows, fits, HERE / "dose-response.svg")
    for a in fits.values():
        print(a["caption"], "| hill", round(a["fit"]["hill"], 2), [round(v, 2) for v in a["ci95_bootstrap"]["hill"]], "| bottom/top", round(a["fit"]["bottom_pct"], 1), round(a["fit"]["top_pct"], 1), "| R2", round(a["residuals"]["r_squared"], 3), a["checks"])


if __name__ == "__main__":
    main()
