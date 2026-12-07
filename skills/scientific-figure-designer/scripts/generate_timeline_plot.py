#!/usr/bin/env python3
"""
Publication-Grade Timeline / Continuous Trend Plot Template.
Features:
- MIT SNR Pruning: Zero bounding boxes, muted light-gray grid, direct curve terminus labels.
- Dual-channel encoding (color + line style/markers).
- Rolling mean with shaded confidence / variance band.
"""

import numpy as np
import matplotlib.pyplot as plt

def generate_timeline_figure(output_path="timeline_plot.pdf", medium="paper"):
    # Simulated continuous time-series data
    np.random.seed(42)
    t = np.linspace(0, 10, 200)
    
    # Baseline condition
    mean_a = 5.0 - 0.3 * t + 0.1 * np.sin(2 * t)
    std_a = 0.25 + 0.05 * t
    series_a = mean_a + np.random.normal(0, 0.1, len(t))
    
    # Modified condition
    mean_b = 5.0 - 0.15 * t + 0.15 * np.cos(1.5 * t)
    std_b = 0.20 + 0.03 * t
    series_b = mean_b + np.random.normal(0, 0.1, len(t))

    # Styling settings based on medium
    font_scale = 1.0 if medium == "paper" else 2.2
    lw = 2.0 if medium == "paper" else 3.5

    fig, ax = plt.subplots(figsize=(6.5, 4.0) if medium == "paper" else (10, 6), dpi=300)
    
    # Colors from Okabe-Ito palette
    c_blue = "#0072B2"
    c_vermilion = "#D55E00"

    # Plot Condition A (Solid + Shaded CI)
    ax.plot(t, mean_a, color=c_blue, linestyle="-", linewidth=lw)
    ax.fill_between(t, mean_a - std_a, mean_a + std_a, color=c_blue, alpha=0.18, edgecolor="none")
    # Direct Labeling at Terminus (Zero floating legend)
    ax.text(t[-1] + 0.15, mean_a[-1], "Baseline Regime", color=c_blue,
            va="center", ha="left", fontsize=9.0 * font_scale, weight="bold")

    # Plot Condition B (Dashed + Shaded CI) - Redundant encoding
    ax.plot(t, mean_b, color=c_vermilion, linestyle="--", linewidth=lw)
    ax.fill_between(t, mean_b - std_b, mean_b + std_b, color=c_vermilion, alpha=0.18, edgecolor="none")
    # Direct Labeling at Terminus
    ax.text(t[-1] + 0.15, mean_b[-1], "Modified Structure", color=c_vermilion,
            va="center", ha="left", fontsize=9.0 * font_scale, weight="bold")

    # Axes & Labels
    ax.set_xlabel(r"Physical Time, $t$ [s]", fontsize=10.0 * font_scale)
    ax.set_ylabel(r"Void Fraction, $\alpha$ [-]", fontsize=10.0 * font_scale)
    ax.set_xlim(0, 12.5) # Extra space for direct labels
    ax.set_ylim(0, 6.5)

    # MIT Cleanliness Audit: Remove top and right spines, light grid
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(True, linestyle=":", color="#E0E0E0", linewidth=0.7)
    ax.set_axisbelow(True)

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    print(f"Timeline figure saved to: {output_path}")

if __name__ == "__main__":
    generate_timeline_figure("timeline_demo.png", medium="paper")
