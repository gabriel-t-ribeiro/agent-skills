#!/usr/bin/env python3
"""
Publication-Grade Vector Schematic Template.
Features:
- Clearance rule: Gaps between major containers >= 30% of container width.
- ISO/ASME Side-Pull Leader Dimensioning: Zero visual collision with container borders.
- Flow arrows with clear weight (lw >= 2.5) and visible mutation scale.
"""

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, ArrowStyle

def generate_schematic_vector(output_path="schematic_vector.pdf"):
    fig, ax = plt.subplots(figsize=(8.0, 4.5), dpi=300)

    # Canvas boundary setup
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 50)
    ax.axis("off")

    # Colors
    c_card_bg = "#F8F9FA"
    c_card_border = "#2B2D42"
    c_highlight = "#0072B2"
    c_accent = "#D55E00"

    # Box 1: Optical Acquisition
    box1 = FancyBboxPatch((5, 15), 24, 22, boxstyle="round,pad=0.5,rounding_size=1.5",
                          facecolor=c_card_bg, edgecolor=c_card_border, linewidth=1.5)
    ax.add_patch(box1)
    ax.text(17, 32, "Optical Setup", fontsize=11, weight="bold", ha="center")
    ax.text(17, 24, "High-Speed Camera\n2000 FPS\nPixel Scale: 14.2 $\\mu$m",
            fontsize=8.5, ha="center", color="#444444")

    # Box 2: Neural Segmentation (Notice wide gap: 40 - 29 = 11 units, > 30% width)
    box2 = FancyBboxPatch((40, 15), 25, 22, boxstyle="round,pad=0.5,rounding_size=1.5",
                          facecolor=c_card_bg, edgecolor=c_highlight, linewidth=2.0)
    ax.add_patch(box2)
    ax.text(52.5, 32, "U-Net Segmentation", fontsize=11, weight="bold", ha="center", color=c_highlight)
    ax.text(52.5, 24, "ResNet-34 Backbone\nMixed Dice + BCE\nMPS Accelerated",
            fontsize=8.5, ha="center", color="#444444")

    # Box 3: 3D Reconstruction
    box3 = FancyBboxPatch((75, 15), 20, 22, boxstyle="round,pad=0.5,rounding_size=1.5",
                          facecolor=c_card_bg, edgecolor=c_accent, linewidth=1.5)
    ax.add_patch(box3)
    ax.text(85, 32, "3D Volumetric", fontsize=11, weight="bold", ha="center", color=c_accent)
    ax.text(85, 24, "Dual-Regime Extrusion\nDFD Out-of-Plane $z$\nKinematic Tracking",
            fontsize=8.5, ha="center", color="#444444")

    # Flow Arrows (Continuous clear space)
    ax.annotate("", xy=(39, 26), xytext=(30, 26),
                arrowprops=dict(arrowstyle="-|>", lw=2.5, color="#2B2D42", mutation_scale=18))
    ax.annotate("", xy=(74, 26), xytext=(66, 26),
                arrowprops=dict(arrowstyle="-|>", lw=2.5, color="#2B2D42", mutation_scale=18))

    # ISO/ASME Side-Pull Leader Dimensioning Example for Box 2 (Constrained vertical)
    # Extension lines
    ax.plot([40, 40], [13, 10], color="#666666", linestyle=":", linewidth=1.0)
    ax.plot([65, 65], [13, 10], color="#666666", linestyle=":", linewidth=1.0)
    # Double-headed dimension arrow
    ax.annotate("", xy=(40, 11), xytext=(65, 11),
                arrowprops=dict(arrowstyle="<->", lw=1.2, color="#444444"))
    # Side-pull leader extended horizontally to open space (Zero visual collision)
    ax.plot([65, 71], [11, 11], color="#444444", linewidth=1.2)
    ax.text(72, 11, r"$w = 25\text{ mm}$", fontsize=9.0, va="center", ha="left", weight="bold")

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    print(f"Schematic figure saved to: {output_path}")

if __name__ == "__main__":
    generate_schematic_vector("schematic_demo.png")
