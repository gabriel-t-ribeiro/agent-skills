#!/usr/bin/env python3
"""A network drawn as boxes in space, each filled with its strongest real activations."""

import matplotlib.cbook as cbook
import matplotlib.pyplot as plt
import numpy as np
from great_graphs_style import apply_great_graph_style
from mpl_toolkits.mplot3d.art3d import Line3DCollection, Poly3DCollection
from PIL import Image


def sample_photo(size=112):
    with cbook.get_sample_data("grace_hopper.jpg") as file:
        photo = Image.open(file).convert("RGB").crop((60, 0, 460, 400))
    return np.asarray(photo.resize((size, size), Image.LANCZOS)) / 255


def convolve(maps, kernels):
    padded = np.pad(maps, ((0, 0), (1, 1), (1, 1)), mode="edge")
    windows = np.lib.stride_tricks.sliding_window_view(padded, (3, 3), axis=(1, 2))
    return np.maximum(np.einsum("cijkl,ockl->oij", windows, kernels), 0)


def pool(maps):
    side = maps.shape[1] // 2
    return maps[:, :side * 2, :side * 2].reshape(len(maps), side, 2, side, 2).max(axis=(2, 4))


def layer_tiles(maps, left, depth, size, style, keep):
    """Return one colored square per strong activation, channel by channel along the depth."""
    channels, rows, cols = maps.shape
    scaled = maps / (maps.max(axis=(1, 2), keepdims=True) + 1e-9)
    channel, row, col = np.nonzero(scaled > np.quantile(scaled, 1 - keep))
    cell = size / rows
    x = left + depth * (channel + 0.5) / channels
    y = -size / 2 + col * cell
    z = size / 2 - (row + 1) * cell
    quads = np.stack([np.stack([x, y + dy * cell, z + dz * cell], -1) for dy, dz in [(0, 0), (1, 0), (1, 1), (0, 1)]], 1)
    strength = scaled[channel, row, col]
    strength = strength.argsort().argsort() / strength.size
    return quads, style["ramp"](strength)


def photo_tiles(photo, left, size):
    rows, cols = np.indices(photo.shape[:2])
    cell = size / len(photo)
    y, z = -size / 2 + cols.ravel() * cell, size / 2 - (rows.ravel() + 1) * cell
    x = np.full_like(y, left)
    quads = np.stack([np.stack([x, y + dy * cell, z + dz * cell], -1) for dy, dz in [(0, 0), (1, 0), (1, 1), (0, 1)]], 1)
    return quads, np.column_stack([photo.reshape(-1, 3), np.ones(len(y))])


def box_edges(left, depth, size):
    h = size / 2
    corners = np.array([(x, y, z) for x in (left, left + depth) for y in (-h, h) for z in (-h, h)])
    pairs = [(a, b) for a in range(8) for b in range(a + 1, 8) if bin(a ^ b).count("1") == 1]
    return [corners[[a, b]] for a, b in pairs]


def generate_layer_stack(output_path="layer_stack.pdf", medium="paper", mode=None, ramp="cool"):
    style = apply_great_graph_style(mode=mode, medium=medium, ramp=ramp)
    rng = np.random.default_rng(3)

    photo = sample_photo()
    quads, colors = photo_tiles(photo, 0, 3.0)
    tiles, shades, edges = [quads], [colors], box_edges(-0.12, 0.12, 3.0)

    maps, left = photo.transpose(2, 0, 1), 0.45
    for channels, size, depth, keep in [(8, 2.6, 1.0, 0.09), (12, 2.1, 1.2, 0.09), (18, 1.6, 1.4, 0.10), (24, 1.1, 1.6, 0.14), (30, 0.7, 1.8, 0.20)]:
        kernels = rng.normal(size=(channels, len(maps), 3, 3))
        maps = convolve(maps, kernels - kernels.mean(axis=(2, 3), keepdims=True))
        maps = maps / maps.max()
        quads, colors = layer_tiles(maps, left, depth, size, style, keep)
        tiles.append(quads)
        shades.append(colors)
        edges += box_edges(left, depth, size)
        left += depth + 0.25
        maps = pool(maps)

    width, height = (7.0, 2.9) if medium == "paper" else (13, 5.4)
    fig = plt.figure(figsize=(width, height))
    ax = fig.add_axes([-0.16, -0.90, 1.4, 2.9], projection="3d", computed_zorder=False)
    ax.add_collection3d(Poly3DCollection(np.concatenate(tiles), facecolors=np.concatenate(shades), edgecolors="none", antialiaseds=False, zorder=1, rasterized=True))
    ax.add_collection3d(Line3DCollection(edges, colors=style["muted"], linewidths=style["spine"], zorder=2))
    ax.set(xlim=(0, left), ylim=(-left / 2, left / 2), zlim=(-left / 2, left / 2))
    ax.set_box_aspect((1, 1, 1), zoom=1.12)
    ax.set_proj_type("persp", focal_length=0.9)
    ax.view_init(16, -118)
    ax.set_axis_off()

    fig.savefig(output_path, bbox_inches=fig.bbox_inches)
    print(f"Layer stack saved to: {output_path}")


if __name__ == "__main__":
    generate_layer_stack("layer_stack_demo.png")
