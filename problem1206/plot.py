#!/usr/bin/env python3
"""Render the verified finite prefix densities in results.csv without smoothing."""

import csv
from fractions import Fraction
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

HERE = Path(__file__).resolve().parent
INK, MUTED, RULE = "#172D40", "#465F70", "#DAE3E7"
JOINT, SEPARATE, GAP = "#006D73", "#BB4C16", "#514383"


def read_curves():
    with (HERE / "results.csv").open(newline="", encoding="utf-8") as source:
        rows = list(csv.DictReader(source))
    n = [int(r["N"]) for r in rows]
    if n != list(range(12, 257)) or any(r["M"] != "12" for r in rows):
        raise ValueError("Expected M=12 and every endpoint from 12 through 256")
    joint, separate, gap = [[Fraction(r[field]) for r in rows]
                            for field in ("simultaneous", "separate_minimum", "gap")]
    if any(not (0 <= a <= b <= 1 and b - a == g)
           for a, b, g in zip(joint, separate, gap)):
        raise ValueError("Inconsistent densities")
    first = next(i for i, g in zip(n, gap) if g > 0)
    maximum = max(gap)
    peaks = [i for i, g in zip(n, gap) if g == maximum]
    if first != 51 or peaks != [207, 208]:
        raise ValueError("Recheck annotation positions for changed data")
    # Keep every ordinate rational through all comparisons and subtraction.
    return n, *([float(100 * y) for y in series] for series in (joint, separate, gap))


def main():
    n, joint, separate, gap = read_curves()
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 10, "text.color": INK,
        "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.spines.left": False, "axes.spines.bottom": False,
        "axes.axisbelow": True, "path.simplify": False,
        "lines.solid_capstyle": "butt", "lines.solid_joinstyle": "miter",
        "lines.dash_joinstyle": "miter", "figure.facecolor": "white",
    })
    fig, (upper, lower) = plt.subplots(
        2, 1, figsize=(10, 6), dpi=180, sharex=True,
        gridspec_kw={"height_ratios": [1.85, 1]})
    fig.subplots_adjust(left=.085, right=.921, top=.827, bottom=.125, hspace=.36)
    fig.text(.028, .942, "Prefix density with distinct pair sums of cubes",
             size=17, weight="bold", va="center")
    fig.text(.03, .879, "Erdős #1206(ii)   ·   First prefix M = 12   ·   245 verified endpoints",
             size=10.4, color=MUTED, va="center")

    for ax in (upper, lower):
        ax.set_xlim(12, 256)
        ax.tick_params(length=0, pad=7, labelsize=9.6)
        ax.grid(axis="y", color=RULE, linewidth=.72)
        ax.grid(axis="x", color=RULE, linewidth=.45, alpha=.56)

    upper.set_ylim(78.8, 92.4)
    upper.set_yticks(range(80, 93, 2))
    upper.yaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    upper.fill_between(n, joint, separate, step="post", color="#E5F0F0")
    # A dashed line keeps both series visible over coincident intervals.
    upper.step(n, joint, where="post", color=JOINT, lw=2.2, label="One set for all prefixes")
    # A thin trace under the dashes preserves jumps shorter than one dash.
    upper.step(n, separate, where="post", color=SEPARATE, lw=.58, zorder=1.9)
    upper.step(n, separate, where="post", color=SEPARATE, lw=1.8,
               ls=(0, (4, 2.7)), label="Minimum of separate optima")
    upper.legend(loc="upper right", frameon=True, framealpha=1, edgecolor="none",
                 handlelength=3.0,
                 fontsize=10.5, labelspacing=.65, borderaxespad=.3)
    for series, color in [(separate, SEPARATE), (joint, JOINT)]:
        upper.annotate(f"{series[-1]:.2f}%", (256, series[-1]),
                       xytext=(5, 0), textcoords="offset points", va="center",
                       color=color, size=9.4, weight="bold")

    lower.set_title("Gap in percentage points", loc="left", size=11.2, weight="bold", pad=5)
    lower.set_xticks([12, 32, 64, 96, 128, 160, 192, 224, 256])
    lower.set_xlabel("Last prefix N", labelpad=8, size=10.5)
    lower.set_ylim(-.04, 3.14)
    lower.set_yticks([0, 1, 2])
    lower.fill_between(n, gap, step="post", color="#ECEAF5")
    lower.step(n, gap, where="post", color=GAP, lw=1.65)
    labels = [(51, 51, 2.36, "First gap", "51"),
              (207, 196, 2.92, "Maximum", "207–208")]
    for x, tx, ty, title, at in labels:
        y = gap[n.index(x)]
        lower.plot(x, y, "o", ms=5.1, mec="white", mew=.8, mfc=GAP, zorder=5)
        lower.annotate(f"{title}  ·  {y:.3f} at N = {at}", (x, y), (tx, ty),
                       color=GAP, fontsize=9.5, va="center", weight="bold",
                       ha="center", bbox=dict(facecolor="white", edgecolor="none", pad=1.7),
                       arrowprops=dict(arrowstyle="-", lw=.9, color=GAP,
                                       shrinkA=3, shrinkB=3))
    fig.savefig(HERE / "curve.png", metadata={"Software": "Matplotlib"})
    plt.close(fig)


if __name__ == "__main__":
    main()
