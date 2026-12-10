#!/usr/bin/env python3
"""Box plot over the raw points, so skew, outliers and two-peak data stay visible."""

import matplotlib.pyplot as plt
import numpy as np
from great_graphs_style import apply_great_graph_style, round_corners


def generate_distribution_figure(output_path="distribution_plot.pdf", medium="paper", mode=None):
    style = apply_great_graph_style(mode=mode, medium=medium)
    rng = np.random.default_rng(101)

    dataset = {
        "Bubbly flow": rng.normal(1.2, 0.25, 80),
        "Slug transition": np.concatenate([rng.normal(0.7, 0.15, 40), rng.normal(1.8, 0.18, 40)]),
        "Annular regime": rng.lognormal(0.2, 0.4, 80),
    }
    positions = range(1, len(dataset) + 1)
    colors = style["palette"][: len(dataset)]

    fig, ax = plt.subplots(figsize=(6.0, 4.2) if medium == "paper" else (10, 6))
    for x, data, color, marker in zip(positions, dataset.values(), colors, ["o", "s", "^"]):
        jitter = rng.normal(0, 0.04, len(data))
        ax.scatter(x + jitter, data, color=color, marker=marker, alpha=0.45, s=25, edgecolors="none", zorder=2)

    boxes = ax.boxplot(list(dataset.values()), positions=list(positions), widths=0.35, patch_artist=True,
                       showfliers=False, zorder=3)
    for box, median, color in zip(boxes["boxes"], boxes["medians"], colors):
        box.set(facecolor="none", edgecolor=color, linewidth=1.5)
        median.set(color=color, linewidth=2.5)
    round_corners(boxes["boxes"], style["radius"])
    for line in boxes["whiskers"] + boxes["caps"]:
        line.set(color=style["muted"], linewidth=1.0)

    ax.set_title("Slug transition has two velocity peaks")
    ax.set_xticks(list(positions), list(dataset))
    ax.tick_params(axis="x", length=0)
    ax.grid(False, axis="x")
    ax.set_ylabel(r"Bubble velocity, $u_{\mathrm{b}}$ / (m/s)")
    ax.set_ylim(bottom=0)
    ax.grid(True, axis="y")
    ax.set_axisbelow(True)

    fig.savefig(output_path, bbox_inches="tight")
    print(f"Distribution figure saved to: {output_path}")


if __name__ == "__main__":
    generate_distribution_figure("distribution_demo.png")
