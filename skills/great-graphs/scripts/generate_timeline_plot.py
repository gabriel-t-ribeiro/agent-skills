#!/usr/bin/env python3
"""An ordered family of raw curves, colored by rank, with one callout."""

import matplotlib.pyplot as plt
import numpy as np
from great_graphs_style import apply_great_graph_style, callout, ramp_colors


def generate_timeline_figure(output_path="timeline_plot.pdf", medium="paper", mode=None):
    style = apply_great_graph_style(mode=mode, medium=medium)
    rng = np.random.default_rng(7)

    depths = [8, 14, 20, 32, 50, 74]
    ends = [40, 50, 60, 70, 80, 90]
    finals = [0.46, 0.60, 0.645, 0.65, 0.56, 0.40]
    rates = [2.6, 2.4, 1.9, 1.4, 1.0, 0.6]

    fig, ax = plt.subplots(figsize=(7.0, 3.6) if medium == "paper" else (13, 6.5))
    for i, color in enumerate(ramp_colors(style, len(depths))):
        step = np.linspace(0, 1, ends[i] * 8)
        curve = finals[i] * (1 - np.exp(-rates[i] * step * 1.6)) / (1 - np.exp(-rates[i] * 1.6))
        spread = (0.012 + 0.010 * i) * np.sin(np.pi * step) ** 0.8
        dips = rng.exponential(1.0, step.size) * (rng.random(step.size) < 0.25) * 0.7
        noisy = np.clip(curve + spread * (rng.normal(0, 0.5, step.size) - dips), 0, None)
        ax.plot(step * ends[i], noisy, color=color, linewidth=style["line"] * 0.4)

    spots = [(43, 0.46), (19, 0.53), (54, 0.68), (73, 0.65), (83, 0.56)]
    for depth, (x, y), color in zip(depths, spots, ramp_colors(style, len(depths))):
        ax.text(x, y, depth, color=color, fontsize=style["label"], fontweight="bold", ha="center", va="center")
    callout(ax, "74 layers", xy=(84, 0.36), xytext=(86, 0.20), style=style)
    ax.set_xlabel("TRAINING STEPS / 1000")
    ax.set_ylabel("ACCURACY")
    ax.set_xlim(-4, 104)
    ax.set_ylim(-0.03, 0.72)

    fig.savefig(output_path, bbox_inches="tight")
    print(f"Timeline figure saved to: {output_path}")


if __name__ == "__main__":
    generate_timeline_figure("timeline_demo.png")
