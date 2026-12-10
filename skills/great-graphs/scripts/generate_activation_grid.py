#!/usr/bin/env python3
"""A grid of matrices or feature maps on one shared color scale."""

import matplotlib.pyplot as plt
import numpy as np
from generate_layer_stack import convolve, sample_photo
from great_graphs_style import apply_great_graph_style


def generate_activation_grid(output_path="activation_grid.pdf", medium="paper", mode=None, ramp="cool"):
    style = apply_great_graph_style(mode=mode, medium=medium, ramp=ramp)
    rng = np.random.default_rng(8)
    maps = sample_photo(40).transpose(2, 0, 1)
    rows = []
    for _ in range(3):
        kernels = rng.normal(size=(8, len(maps), 3, 3))
        maps = convolve(maps, kernels - 0.7 * kernels.mean(axis=(1, 2, 3), keepdims=True))
        maps = maps / maps.max(axis=(1, 2), keepdims=True)
        rows.append(maps)

    fig, axes = plt.subplots(3, 8, figsize=(7.0, 2.75) if medium == "paper" else (13, 5.1), layout="constrained")
    for number, (row, layer) in enumerate(zip(axes, rows), 1):
        for ax, feature in zip(row, layer):
            ax.imshow(feature, cmap=style["sparse"], vmin=0, vmax=1, interpolation="nearest")
            ax.set(xticks=[], yticks=[])
            ax.grid(False)
        row[0].set_ylabel(f"LAYER {number}", fontsize=style["tick"])

    fig.savefig(output_path, bbox_inches="tight")
    print(f"Activation grid saved to: {output_path}")


if __name__ == "__main__":
    generate_activation_grid("activation_grid_demo.png")
