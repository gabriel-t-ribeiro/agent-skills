#!/usr/bin/env python3
"""
Publication-Grade Distribution Plot Template.
Features:
- MIT Anti-Pattern Guard: Never show simple bar charts of mean +- SD.
- Dual-representation: Clean boxplots paired with raw jittered scatter points.
- Redundant shape + color encoding.
"""

import numpy as np
import matplotlib.pyplot as plt

def generate_distribution_figure(output_path="distribution_plot.pdf", medium="paper"):
    np.random.seed(101)
    
    # Simulating 3 experimental regimes with distinct skewness/bimodality
    # Group A: Unimodal Gaussian
    data_a = np.random.normal(loc=1.2, scale=0.25, size=80)
    # Group B: Bimodal (which a bar chart would completely disguise!)
    data_b = np.concatenate([np.random.normal(loc=0.7, scale=0.15, size=40),
                              np.random.normal(loc=1.8, scale=0.18, size=40)])
    # Group C: Skewed log-normal
    data_c = np.random.lognormal(mean=0.2, sigma=0.4, size=80)

    dataset = [data_a, data_b, data_c]
    labels = ["Bubbly Flow", "Slug Transition", "Annular Regime"]

    font_scale = 1.0 if medium == "paper" else 2.0
    fig, ax = plt.subplots(figsize=(6.0, 4.2) if medium == "paper" else (9, 6), dpi=300)

    colors = ["#0072B2", "#E69F00", "#009E73"]
    markers = ["o", "s", "^"] # Dual-channel encoding

    # 1. Overlay Raw Jitter Points (Transparency avoids occlusion)
    for i, data in enumerate(dataset, start=1):
        jitter = np.random.normal(0, 0.04, size=len(data))
        ax.scatter(i + jitter, data, color=colors[i-1], marker=markers[i-1],
                   alpha=0.45, s=25 * font_scale, edgecolors="none", zorder=2)

    # 2. Boxplot Overlay (Visual summary without hiding points)
    bp = ax.boxplot(dataset, positions=[1, 2, 3], widths=0.35, patch_artist=True,
                    showfliers=False, zorder=3)

    for patch, color in zip(bp['boxes'], colors):
        patch.set_facecolor("white")
        patch.set_edgecolor(color)
        patch.set_linewidth(1.5)

    for median, color in zip(bp['medians'], colors):
        median.set_color(color)
        median.set_linewidth(2.0)

    for whisker in bp['whiskers']:
        whisker.set_color("#666666")
        whisker.set_linestyle("--")
        whisker.set_linewidth(1.0)

    for cap in bp['caps']:
        cap.set_color("#666666")

    # Styling
    ax.set_xticks([1, 2, 3])
    ax.set_xticklabels(labels, fontsize=9.5 * font_scale, weight="bold")
    ax.set_ylabel(r"Bubble Velocity, $u_b$ [m/s]", fontsize=10.0 * font_scale)
    ax.set_ylim(0, 3.2)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(True, axis="y", linestyle=":", color="#E0E0E0", linewidth=0.7)
    ax.set_axisbelow(True)

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    print(f"Distribution figure saved to: {output_path}")

if __name__ == "__main__":
    generate_distribution_figure("distribution_demo.png", medium="paper")
