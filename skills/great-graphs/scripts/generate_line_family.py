#!/usr/bin/env python3
"""A hundred ordered curves that still read at a glance: color is order, the last one leads."""

import matplotlib.pyplot as plt
import numpy as np
from great_graphs_style import apply_great_graph_style, callout, line_family, slim_colorbar


def double_descent(size, progress, rng):
    peak = 0.55 * progress**1.5 * np.exp(-(((size - 0.30) / 0.13) ** 2))
    floor = 0.75 - 0.60 * progress**0.5
    start = (1.6 - floor) * np.exp(-size / (0.12 - 0.09 * progress))
    drift = 0.28 * (1 - size) * progress
    noise = rng.normal(0, 0.012 + 0.03 * (1 - progress), size.size) * np.clip(size / 0.3, 0.05, 1)
    return floor + start + peak + drift + noise


def generate_line_family(output_path="line_family.pdf", medium="paper", mode=None, ramp="cool", count=120):
    style = apply_great_graph_style(mode=mode, medium=medium, ramp=ramp)
    rng = np.random.default_rng(5)
    size = np.linspace(0, 1, 140)
    epochs = np.linspace(1, 120, count)
    curves = [double_descent(size, epoch / epochs[-1], rng) for epoch in epochs]

    fig, ax = plt.subplots(figsize=(7.0, 3.6) if medium == "paper" else (13, 6.5), layout="constrained")
    family = line_family(ax, size * 60, curves, style, values=epochs)
    slim_colorbar(fig, ax, family, "EPOCH", style)
    callout(ax, "Last epoch", xy=(19, curves[-1][44] + 0.02), xytext=(27, 1.32), style=style, curve=0.3)
    ax.set_xlabel("MODEL PARAMETERS / 1000")
    ax.set_ylabel("TEST ERROR")
    ax.set_xlim(0, 60)
    ax.set_ylim(0, 1.65)

    fig.savefig(output_path, bbox_inches="tight")
    print(f"Line family saved to: {output_path}")


if __name__ == "__main__":
    generate_line_family("line_family_demo.png")
