"""The great-graphs house look: colors, fonts and sizes for every figure."""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LightSource, LinearSegmentedColormap, Normalize
from matplotlib.path import Path

PALETTES = {
    "light": ["#1F8F7A", "#4B2E83", "#7A9A12", "#3B6EA8", "#C8553D", "#6F6A60"],
    "dark": ["#2DB58A", "#C9D62E", "#7C5CC4", "#4A86C5", "#F0805A", "#A39B8B"],
}

RAMPS = {
    "light": {
        "cool": ["#F0DC4A", "#86C56B", "#1F9E89", "#2A6A92", "#33206E"],
        "warm": ["#F5D65B", "#F29A3F", "#DE4B3A", "#A31E4B", "#43104F"],
    },
    "dark": {
        "cool": ["#4A3A8C", "#3F62AE", "#22909C", "#4DB562", "#FFE12B"],
        "warm": ["#5A2A8C", "#A8286B", "#E04B3A", "#F79A3E", "#FFE45C"],
    },
}

FOCUS = {
    "light": {"cool": "#D7263D", "warm": "#43104F"},
    "dark": {"cool": "#FFE12B", "warm": "#FFE45C"},
}

ACCENTS = {"light": "#D7263D", "dark": "#FF3DF2"}

SURFACES = {
    "cool": ["#5B1A72", "#453A88", "#2A6A92", "#178F84", "#2BAA6A", "#8CC63F", "#E6E22E"],
    "warm": ["#3B0F55", "#7A1B6D", "#B82E5A", "#E04B3A", "#F58A3C", "#FBC04A", "#F7E98A"],
}

INKS = {
    "light": {"bg": "#FFFFFF", "fg": "#1A1815", "muted": "#6F6A60", "grid": "#DEDAD2", "mesh": "#FFFFFF"},
    "dark": {"bg": "#000000", "fg": "#FFFFFF", "muted": "#A39B8B", "grid": "#3D3A36", "mesh": "#FFFFFF"},
}

SIZES = {
    "paper": {"title": 13, "label": 10.5, "tick": 9, "direct": 9.5, "line": 2.0, "spine": 0.8, "radius": 3.5},
    "poster": {"title": 28, "label": 22, "tick": 17, "direct": 20, "line": 3.5, "spine": 1.4, "radius": 6.5},
    "slide": {"title": 32, "label": 26, "tick": 21, "direct": 24, "line": 3.5, "spine": 1.6, "radius": 7},
}


def apply_great_graph_style(mode=None, medium="paper", ramp="cool"):
    """Set the house look globally: white for papers, black for slides and posters.

    ramp "cool" runs violet, teal, yellow; "warm" runs plum, red, yellow.
    The high end of a line ramp always contrasts most with the background.
    """
    mode = mode or ("light" if medium == "paper" else "dark")
    ink, palette, size = INKS[mode], PALETTES[mode], SIZES[medium]

    plt.rcParams.update({
        "figure.facecolor": ink["bg"],
        "axes.facecolor": ink["bg"],
        "savefig.facecolor": ink["bg"],
        "axes.edgecolor": ink["muted"],
        "axes.linewidth": size["spine"],
        "axes.spines.top": True,
        "axes.spines.right": True,
        "axes.prop_cycle": plt.cycler(color=palette),
        "font.family": "sans-serif",
        "font.sans-serif": ["Myriad Pro", "PT Sans", "Helvetica Neue", "Arial", "DejaVu Sans"],
        "font.size": size["direct"],
        "mathtext.fontset": "cm",
        "text.color": ink["fg"],
        "axes.labelcolor": ink["muted"],
        "axes.labelweight": "bold",
        "axes.labelsize": size["label"],
        "axes.titlesize": size["title"],
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "axes.titlepad": 14,
        "xtick.color": ink["muted"],
        "ytick.color": ink["muted"],
        "xtick.labelsize": size["tick"],
        "ytick.labelsize": size["tick"],
        "xtick.major.size": 3.5,
        "ytick.major.size": 3.5,
        "xtick.major.width": size["spine"],
        "ytick.major.width": size["spine"],
        "lines.linewidth": size["line"],
        "axes.grid": True,
        "axes.axisbelow": True,
        "grid.color": ink["grid"],
        "grid.linestyle": "-",
        "grid.linewidth": 0.7,
        "legend.frameon": False,
        "legend.fontsize": size["direct"],
        "svg.fonttype": "none",
        "figure.dpi": 150,
        "savefig.dpi": 300,
    })

    return {
        **ink,
        **size,
        "mode": mode,
        "palette": palette,
        "accent": ACCENTS[mode],
        "focus": FOCUS[mode][ramp],
        "cmap": LinearSegmentedColormap.from_list("great_graphs", SURFACES[ramp]),
        "sparse": LinearSegmentedColormap.from_list(
            "great_graphs_sparse", [ink["bg"], *RAMPS[mode][ramp]] if mode == "light" else SURFACES[ramp]
        ),
        "ramp": LinearSegmentedColormap.from_list("great_graphs_lines", RAMPS[mode][ramp]),
    }


def ramp_colors(style, count):
    """Return ordered colors, the last one contrasting most with the background."""
    start = 0.3 if style["mode"] == "light" else 0
    return [style["ramp"](value) for value in np.linspace(start, 1, count)]


def line_family(ax, x, curves, style, values=None, fade=0.35):
    """Draw many ordered curves so the order reads as color and the last one stands out.

    Curves grow slightly more transparent the further they are from the last one, down to
    an opacity of 1 - fade. The last is drawn on top in the focus color. Returns a mappable for a colorbar.
    """
    values = np.arange(len(curves)) if values is None else np.asarray(values)
    norm = Normalize(values.min(), values.max())
    thin = style["line"] * np.clip(0.8 - len(curves) / 110, 0.3, 0.7)
    for value, curve in zip(values[:-1], curves[:-1]):
        rank = norm(value)
        ax.plot(x, curve, color=style["ramp"](rank), alpha=1 - fade * (1 - rank),
                linewidth=thin, zorder=2 + rank)
    if style["mode"] == "dark":
        for spread, alpha in [(6, 0.06), (4, 0.10), (2.5, 0.18)]:
            ax.plot(x, curves[-1], color=style["focus"], alpha=alpha, linewidth=style["line"] * spread, zorder=4)
    else:
        ax.plot(x, curves[-1], color=style["bg"], linewidth=style["line"] * 2, zorder=4)
    ax.plot(x, curves[-1], color=style["focus"], linewidth=style["line"], zorder=5)
    return plt.cm.ScalarMappable(norm, style["ramp"])


def slim_colorbar(fig, ax, mappable, label, style):
    """Add the thin, frameless colorbar that replaces a legend."""
    bar = fig.colorbar(mappable, ax=ax, shrink=0.8, aspect=30, pad=0.03)
    bar.outline.set_visible(False)
    bar.ax.tick_params(length=0)
    bar.set_label(label, color=style["muted"], fontweight="bold")
    return bar


def callout(ax, text, xy, xytext, style, curve=-0.35):
    """Point at a feature with a curved arrow and a bold label in capitals."""
    ax.annotate(
        text.upper(),
        xy=xy,
        xytext=xytext,
        color=style["fg"],
        fontsize=style["label"] * 1.1,
        fontweight="bold",
        ha="left",
        va="center",
        annotation_clip=False,
        arrowprops={
            "arrowstyle": "-|>",
            "color": style["fg"],
            "lw": style["line"] * 0.8,
            "mutation_scale": style["label"],
            "relpos": (0, 0.5),
            "shrinkA": 4,
            "connectionstyle": f"arc3,rad={curve}",
        },
    )


def mesh_surface(ax, x, y, z, style, lines=80):
    """Draw a color-mapped surface under a fine white wire mesh, without axes."""
    norm = Normalize(z.min(), z.max())
    colors = LightSource(315, 50).shade(z, cmap=style["cmap"], norm=norm, blend_mode="soft", vert_exag=0.4,
                                        dx=np.ptp(x) / x.shape[1], dy=np.ptp(y) / y.shape[0])
    surface = ax.plot_surface(x, y, z, rcount=lines, ccount=lines, facecolors=colors, shade=False,
                              edgecolor=(1, 1, 1, 0.42), linewidth=0.35, antialiased=True)
    surface.set_rasterized(True)
    ax.set_axis_off()
    return surface


def direct_label(ax, x, y, text, color, offset=(6, 0), fontsize=None, weight="medium"):
    """Write a series name at the end of its curve instead of in a legend."""
    ax.annotate(
        text,
        xy=(x, y),
        xytext=offset,
        textcoords="offset points",
        color=color,
        fontsize=fontsize,
        fontweight=weight,
        va="center",
        ha="left",
        annotation_clip=False,
    )


def round_corners(patches, radius=3.5):
    """Round the corners of bars, boxes or rectangles by a radius in points."""
    for patch in patches:
        _round_patch(patch, radius)


def _round_patch(patch, radius):
    square_path = patch.get_path

    def rounded_path():
        path = square_path()
        transform = patch.get_transform()
        x0, y0 = transform.transform(path.get_extents().min)
        x1, y1 = transform.transform(path.get_extents().max)
        width, height = abs(x1 - x0), abs(y1 - y0)
        if not (0 < width < float("inf") and 0 < height < float("inf")):
            return path
        pixels = min(radius * patch.get_figure(root=True).dpi / 72, width / 2, height / 2)
        dx = pixels if x1 > x0 else -pixels
        dy = pixels if y1 > y0 else -pixels
        vertices = [
            (x0 + dx, y0), (x1 - dx, y0), (x1, y0), (x1, y0 + dy),
            (x1, y1 - dy), (x1, y1), (x1 - dx, y1), (x0 + dx, y1),
            (x0, y1), (x0, y1 - dy), (x0, y0 + dy), (x0, y0), (x0 + dx, y0), (x0 + dx, y0),
        ]
        codes = [Path.MOVETO] + [Path.LINETO, Path.CURVE3, Path.CURVE3] * 4 + [Path.CLOSEPOLY]
        return Path(transform.inverted().transform(vertices), codes)

    patch.get_path = rounded_path
