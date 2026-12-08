---
name: great-graphs
description: Generate publication-grade, minimalist scientific visualizations (2D plots, 3D surfaces, heatmaps, multi-panel figures, and vector fields), defaulting to clean light mode for papers/reports with on-demand dark mode for web/presentations.
---

# Great Graphs: Minimalist Scientific Visualizations

## Overview
This skill enforces a clean, high-clarity scientific visual aesthetic. It strips away visual clutter (unnecessary borders, heavy gridlines, cramped legends) in favor of direct data labeling, perceptual color gradients, crisp geometric typography, and generous whitespace.

**Default Mode:** **Light Mode** (optimized for academic papers, LaTeX reports, and print).  
**Optional Mode:** **Dark Mode** (activated when the user explicitly asks for dark mode, web display, or slides).

---

## Core Visual Principles

1. **Minimalist Framing ("Data-Ink" Maximization)**
   - **2D Plots:** Remove top and right spines (`ax.spines['top'].set_visible(False)`, `ax.spines['right'].set_visible(False)`). Keep bottom and left spines thin (`0.8pt`) and subtle.
   - **3D Surfaces & Loss Landscapes:** Remove gray background panes (`xaxis.pane.fill = False`) and heavy bounding boxes. Use faint, ultra-thin coordinate grids (`alpha=0.15`) or floating axis arrows.
   - **Gridlines:** Off by default. If needed for reading exact values, use subtle dashed lines (`linestyle='--'`, `alpha=0.25`, `linewidth=0.6`) behind the data (`zorder=0`).

2. **Direct Labeling Over Legends**
   - Avoid traditional boxed legends whenever possible.
   - Place clean, color-matched text labels directly at the end of curves, next to clusters, or pointing to key features with thin leader lines (`annotate`).
   - If a legend is strictly necessary (e.g., >6 overlapping series), make it frameless (`frameon=False`).

3. **Typography, Units & Sizing**
   - **Font Family:** Clean geometric or humanist sans-serif (`Inter`, `Helvetica Neue`, `Arial`, or `DejaVu Sans`) paired with LaTeX math rendering (`usetex=False` with `mathtext.fontset = 'stixsans'` or `'cm'` for crisp inline equations).
   - **Hierarchy:**
     - **Title:** Left-aligned (not centered), bold, `13–14pt`, with an optional lighter-weight subtitle (`10pt`) explaining the takeaway.
     - **Axis Labels:** `10–11pt`, regular/medium weight, with physical SI units in square brackets (e.g., `Velocity [m/s]`, `Time [s]`).
     - **Tick Labels:** `9pt`, muted contrast so they don't compete with data lines.
   - **Paper Column Widths:** Use `figsize=(3.5, 2.5)` for single-column journal figures and `figsize=(7.0, 3.8)` for full-width/two-column figures.

4. **Export Standards**
   - Default to high-resolution **PNG (`300 dpi`, `bbox_inches='tight'`)** and **SVG** (editable vector graphics with `svg.fonttype = 'none'` so text remains editable in Illustrator/Inkscape/Figma).

---

## Color Palettes

### 1. Light Mode (Default — Papers & Reports)
Designed for white paper (`#FFFFFF`) with high contrast and grayscale print safety:
- **Background:** `#FFFFFF` (Pure White)
- **Primary Ink (Text/Titles):** `#111827` (Deep Charcoal)
- **Secondary Ink (Spines/Ticks/Subtitles):** `#4B5563` (Slate Gray)
- **Gridlines (if used):** `#E5E7EB` (Soft Gray)
- **Categorical Sequence (Colorblind-Safe, High-Contrast):**
  1. `#0F766E` (Deep Teal — primary highlight)
  2. `#D97706` (Warm Amber/Ochre — secondary comparison)
  3. `#2563EB` (Royal Blue)
  4. `#DC2626` (Crimson Alert/Baseline)
  5. `#7C3AED` (Deep Violet)
  6. `#6B7280` (Neutral Gray — background/reference curves)
- **Continuous / 3D / Heatmap Colormap:** `viridis` or `cividis` (perceptually uniform, dark purple/teal to bright yellow).

### 2. Dark Mode (On Request — Web & Presentations)
Designed for OLED/dark screens (`#000000` or `#0B0F19`) with glowing perceptual contrast:
- **Background:** `#000000` (Pure Black) or `#0B0F19` (Deep Obsidian)
- **Primary Ink (Text/Titles):** `#F9FAFB` (Crisp Off-White)
- **Secondary Ink (Spines/Ticks):** `#9CA3AF` (Cool Silver)
- **Gridlines (if used):** `#1F2937` (Subtle Dark Slate)
- **Categorical Sequence:**
  1. `#2DD4BF` (Electric Teal/Cyan)
  2. `#FBBF24` (Luminous Gold/Yellow)
  3. `#60A5FA` (Sky Blue)
  4. `#F87171` (Coral Red)
  5. `#C084FC` (Soft Violet)
  6. `#6B7280` (Muted Slate — reference curves)
- **Continuous / 3D / Heatmap Colormap:** `plasma`, `inferno`, or `viridis`.

---

## Chart-Type Specific Guidelines

- **2D Line, Training Curves & Error Bands:**
  - Use `linewidth=2.0` to `2.5` for primary curves and `1.2` with `alpha=0.35` for noisy raw data behind a smoothed trendline.
  - Render confidence intervals / standard deviations with `ax.fill_between(..., alpha=0.18, linewidth=0)` rather than noisy error bars.
  - Highlight critical thresholds (e.g., convergence points, phase transitions) with a single vertical dashed line and a concise text callout.
- **Multi-Panel Subplots:**
  - Use `layout="constrained"` and share redundant axes (`sharex=True` / `sharey=True`) to avoid repeated tick labels.
  - Label panels cleanly in the top-left of each axes with bold lowercase letters: `(a)`, `(b)`, `(c)`.
- **Bar & Comparison Plots:**
  - Prefer horizontal bars (`barh`) for long category names, sorted by value.
  - Place exact numeric values directly at the end of bars and hide the redundant numeric axis spine/ticks.
- **3D Surfaces & Loss Landscapes:**
  - Use `plot_surface` with `cmap='viridis'` (light) or `'plasma'` (dark), `antialiased=True`, `rcount=100, ccount=100` for smooth shading.
  - Project subtle contour lines onto the bottom $z$-plane (`ax.contour(..., zdir='z', offset=z_min)`) to ground the 3D shape visually.
  - Keep camera elevation around `elev=25` to `32` and azimuth `azim=-55` to `-45` for clear depth perception.
- **Heatmaps & Matrices:**
  - Remove cell borders unless the matrix is small ($< 15 \times 15$).
  - Use a slim, borderless colorbar (`shrink=0.8`, `aspect=25`, `outline.set_visible(False)`).
- **Vector Fields & Phase Portraits:**
  - Use `streamplot` with line width or color mapped to vector magnitude (`linewidth` or `color=speed`), avoiding dense, overlapping arrowheads.

---

## Reference Implementation Template (Python / Matplotlib)

Whenever generating Python plotting scripts, apply this reusable configuration function:

```python
import matplotlib.pyplot as plt


def apply_great_graph_style(mode="light"):
    """Applies minimalist scientific visualization styling."""
    is_dark = mode.lower() == "dark"

    bg_color = "#000000" if is_dark else "#FFFFFF"
    fg_color = "#F9FAFB" if is_dark else "#111827"
    muted_color = "#9CA3AF" if is_dark else "#4B5563"
    grid_color = "#1F2937" if is_dark else "#E5E7EB"

    palette = (
        ["#2DD4BF", "#FBBF24", "#60A5FA", "#F87171", "#C084FC", "#6B7280"]
        if is_dark
        else ["#0F766E", "#D97706", "#2563EB", "#DC2626", "#7C3AED", "#6B7280"]
    )

    plt.rcParams.update({
        "figure.facecolor": bg_color,
        "axes.facecolor": bg_color,
        "savefig.facecolor": bg_color,
        "axes.edgecolor": muted_color,
        "axes.linewidth": 0.8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.prop_cycle": plt.cycler(color=palette),
        "font.family": "sans-serif",
        "font.sans-serif": ["Inter", "Helvetica Neue", "Arial", "DejaVu Sans"],
        "mathtext.fontset": "stixsans",
        "text.color": fg_color,
        "axes.labelcolor": fg_color,
        "axes.labelsize": 10.5,
        "axes.titlesize": 13,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "axes.titlepad": 14,
        "xtick.color": muted_color,
        "ytick.color": muted_color,
        "xtick.labelsize": 9,
        "ytick.labelsize": 9,
        "xtick.major.size": 3.5,
        "ytick.major.size": 3.5,
        "xtick.major.width": 0.8,
        "ytick.major.width": 0.8,
        "axes.grid": False,
        "grid.color": grid_color,
        "grid.linestyle": "--",
        "grid.linewidth": 0.6,
        "legend.frameon": False,
        "legend.fontsize": 9.5,
        "svg.fonttype": "none",
        "figure.dpi": 150,
        "savefig.dpi": 300,
    })

    return {
        "bg": bg_color,
        "fg": fg_color,
        "muted": muted_color,
        "palette": palette,
        "cmap": "plasma" if is_dark else "viridis",
    }


def direct_label(ax, x, y, text, color, offset=(6, 0), fontsize=9.5, weight="medium"):
    """Places a clean direct label at the end of a curve instead of using a legend."""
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
    )
```

---

## Workflow Checklist Before Outputting Any Graph
1. **Check Mode:** Use `mode="light"` unless the user explicitly requested dark mode.
2. **De-clutter:** Confirm top/right spines are hidden (2D) or gray panes are removed (3D).
3. **Label Directly:** Replace legend boxes with `direct_label()` calls wherever curve endpoints have breathing room.
4. **Export Cleanly:** Always include `bbox_inches="tight"` when saving to `.png` or `.svg` so direct labels are never clipped.
