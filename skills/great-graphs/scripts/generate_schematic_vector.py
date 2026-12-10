#!/usr/bin/env python3
"""Pipeline schematic with wide gaps between blocks and an ISO/ASME side-pull dimension."""

import matplotlib.pyplot as plt
from great_graphs_style import apply_great_graph_style
from matplotlib.patches import FancyBboxPatch


def generate_schematic_vector(output_path="schematic_vector.pdf", mode=None):
    style = apply_great_graph_style(mode=mode)
    teal, amber = style["palette"][:2]

    fig, ax = plt.subplots(figsize=(8.0, 3.6))
    ax.set_xlim(0, 100)
    ax.set_ylim(5, 42)
    ax.axis("off")

    width = 24
    blocks = [
        (3, "Optical setup", "High-speed camera\n2000 frames/s\nPixel scale: 14.2 µm", style["muted"]),
        (38, "Segmentation", "U-Net, ResNet-34\nMixed Dice and BCE\nGPU accelerated", teal),
        (73, "3D reconstruction", "Dual-regime extrusion\nOut-of-plane depth $z$\nBubble tracking", amber),
    ]
    for x, title, body, color in blocks:
        ax.add_patch(FancyBboxPatch((x, 17), width, 22, boxstyle="round,pad=0,rounding_size=1.5",
                                    facecolor=style["bg"], edgecolor=color, linewidth=1.6))
        heading = style["fg"] if color == style["muted"] else color
        ax.text(x + width / 2, 34, title, fontsize=11, weight="bold", ha="center", va="center", color=heading)
        ax.text(x + width / 2, 25, body, fontsize=8.5, ha="center", va="center", color=style["muted"], linespacing=1.4)

    for x, *_ in blocks[:-1]:
        ax.annotate("", xy=(x + width + 10, 28), xytext=(x + width + 1, 28),
                    arrowprops={"arrowstyle": "-|>", "lw": 2.0, "color": style["fg"], "mutation_scale": 16})

    left, right = 38, 38 + width
    for x in (left, right):
        ax.plot([x, x], [16, 9], color=style["muted"], linestyle=":", linewidth=1.0)
    ax.annotate("", xy=(left, 11), xytext=(right, 11),
                arrowprops={"arrowstyle": "<->", "lw": 1.0, "color": style["muted"], "shrinkA": 0, "shrinkB": 0})
    ax.plot([right, right + 6], [11, 11], color=style["muted"], linewidth=1.0)
    ax.text(right + 7, 11, "$w$ = 24 mm", fontsize=9, va="center", ha="left")

    fig.savefig(output_path, bbox_inches="tight")
    print(f"Schematic figure saved to: {output_path}")


if __name__ == "__main__":
    generate_schematic_vector("schematic_demo.png")
