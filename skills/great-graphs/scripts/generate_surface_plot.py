#!/usr/bin/env python3
"""A color-mapped 3D landscape under a white wire mesh, with one slice picked out."""

import matplotlib.pyplot as plt
import numpy as np
from great_graphs_style import apply_great_graph_style, mesh_surface


def landscape(x, y):
    rng = np.random.default_rng(12)
    z = 0.03 * (x**2 + y**2) - 1.6 * np.exp(-((x - 0.3) ** 2 + (y + 0.1) ** 2) / 1.6)
    for scale, height, count in [(0.7, 0.75, 18), (0.2, 0.30, 50), (0.06, 0.07, 150)]:
        for cx, cy, sign in zip(*rng.uniform(-3, 3, (2, count)), rng.normal(0, 1, count)):
            z += sign * height * np.exp(-((x - cx) ** 2 + (y - cy) ** 2) / scale)
    return z


def generate_surface_figure(output_path="surface_plot.pdf", medium="paper", mode=None):
    style = apply_great_graph_style(mode=mode, medium=medium)
    axis = np.linspace(-3, 3, 91)
    x, y = np.meshgrid(axis, axis)

    width, height = (7.0, 4.4) if medium == "paper" else (13, 8.2)
    fig = plt.figure(figsize=(width, height))
    ratio = width / height
    ax = fig.add_axes([0, (1 - ratio) / 2 - 0.1, 1, ratio], projection="3d", computed_zorder=False)
    z = landscape(x, y)
    mesh_surface(ax, x, y, z, style, lines=91)
    row = 44
    ax.plot(axis, y[row], z[row] + 0.04, color=style["accent"], linewidth=style["line"] * 1.2, zorder=10)
    ax.set_box_aspect((1, 1, 0.42), zoom=1.0)
    ax.view_init(38, -45)

    fig.savefig(output_path, bbox_inches=fig.bbox_inches)
    print(f"Surface figure saved to: {output_path}")


if __name__ == "__main__":
    generate_surface_figure("surface_demo.png")
