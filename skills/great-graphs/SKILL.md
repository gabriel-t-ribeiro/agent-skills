---
name: great-graphs
description: Design and generate publication-grade scientific visuals in a Welch Labs-inspired house look. Use when creating, improving, restyling or reviewing a plot, chart, 3D surface, heatmap, vector field, table or schematic, for papers, reports, dissertations, slides, posters or quick data exploration.
---

# Great Graphs

Every visual uses the **house look**, the Welch Labs style: violet-to-teal-to-yellow color mapping, a thin warm-gray frame and grid, short labels in bold capitals, and one curved-arrow callout. It is black on screen and **white in any academic PDF**. `scripts/great_graphs_style.py` is the single source for its colors, fonts and sizes.

## Workflow

1. **Route the request.**
   - **Exploration** ("plot this", "let me see"): draw immediately and add one sentence on why you chose that chart.
   - **Deliverable** (paper, report, dissertation, slide, poster): first settle the one-sentence takeaway, the audience and the medium. Take them from the conversation; ask about what is missing in one short round, and challenge the format there if a table or schematic would serve better. For a new figure or a figure review, read [`references/mit_figure_design_summary.md`](references/mit_figure_design_summary.md).
2. **Choose the format** from the table below.
3. **Draw it** in the house look, starting from the closest template in `scripts/`.
4. **Check the rendered image**: open the file and confirm that nothing overlaps or is clipped, that every series is readable in grayscale, that axes carry units, and that the takeaway is visible within seconds.
5. **Deliver.** Export PNG at 300 dpi plus SVG with editable text, both with `bbox_inches="tight"` (PDF for LaTeX). A deliverable also gets a standalone caption (takeaway, sample size $n$, conditions, meaning of the error bands) and alt text.

## Choose the Format

| What you have | Format | Instead of |
| :--- | :--- | :--- |
| Up to 3 isolated numbers | A sentence | A chart |
| Exact values to look up | Three-line table: `toprule`, `midrule`, `bottomrule`, horizontal rules only | A boxed grid |
| Hardware, specimens, optical frames | Photograph with scale bar and annotations | A drawing |
| Mechanism, architecture, pipeline | Vector schematic | Text in a table |
| Distribution of samples | Histogram, box or violin plot with the raw points | Bar chart of mean ± SD, which hides skew, outliers and two-peak data |
| Continuous trend | Line plot with proportional x spacing | Bars |
| Correlation | Scatter plot; join points only where a function or sequence connects them | Joined points |
| Parts of a whole | Horizontal normalized bar | Pie chart |

Plot the raw data before any summary statistic: different datasets can share the same mean, SD and correlation.

## The House Look

```python
from great_graphs_style import (
    apply_great_graph_style, callout, direct_label, line_family, mesh_surface,
    ramp_colors, round_corners, slim_colorbar,
)

style = apply_great_graph_style(medium="paper")
```

When the plotting script lives in another project, copy `great_graphs_style.py` next to it so the figure can be rebuilt there.

- **Mode:** set by the medium: `paper` is white, `slide` and `poster` are black. Override with `mode="light"` or `mode="dark"`.
- **Contrast:** the value that matters most contrasts most with the background: bright yellow on black, dark blue on white, with yellow fading into the paper. `style["ramp"]` (lines, points) and `style["sparse"]` (mostly empty matrices) flip by themselves.
- **Reds:** `style["accent"]` marks the one path, slice or point to follow (red on white, magenta on black). `apply_great_graph_style(..., ramp="warm")` turns the whole map plum, red and yellow. The default is the purple, blue and yellow map. Use both in one figure only when each stands for something different, such as training and test.
- **Color:** let color carry a value wherever one exists. An ordered family of curves (depth, load, time step) uses `ramp_colors(style, n)`; surfaces and full heatmaps use `style["cmap"]`, violet for low and yellow for high; unordered categories use `style["palette"]` in order; diverging data uses `RdBu_r`.
- **Second channel:** pair each color with its own line style or marker, so the figure survives grayscale and color blindness.
- **Frame:** all four spines and a thin solid grid in warm gray, behind the data. Categorical axes have no gridlines of their own.
- **Corners:** rounded on bars, boxes and table-like matrix cells: `round_corners(ax.barh(names, values), style["radius"])`. Histograms, stacked bars and continuous heatmaps stay square, because their pieces touch.
- **Labels:** `direct_label()` at the end of each curve or beside each cluster. With more than 6 overlapping series, use a frameless legend, or `line_family()` when they are ordered.
- **Axis labels:** bold and warm gray; plain words in capitals (`TRAINING STEPS`), symbols and units in their normal case.
- **Callout:** `callout(ax, text, xy, xytext, style)` on the one feature the reader must notice.
- **Title:** usually none, because the callout or caption carries the takeaway. A slide that needs one gets a bold left-aligned title.
- **Units:** after a slash, without brackets: `Velocity / (m/s)`, `Time / s`. A dimensionless quantity gets its name alone. Quantities are italic, units and descriptive subscripts upright: `$u_{\mathrm{b}}$`.

| Medium | Call | Typical size / in |
| :--- | :--- | :--- |
| Paper, one column | `medium="paper"` | `figsize=(3.5, 2.5)` |
| Paper, full width | `medium="paper"` | `figsize=(7.0, 3.8)` |
| Slide | `medium="slide"` | `figsize=(10, 6)` |
| Poster | `medium="poster"` | `figsize=(10, 6)` |

## Per-Chart Rules

- **Lines and error bands:** show the raw noisy data itself, at about 0.4 of the normal line width. Smooth curves use the normal width, with uncertainty as `fill_between(..., alpha=0.18, linewidth=0)`.
- **Many lines (7 or more, ordered):** `line_family()`: color is the order, curves fade slightly with distance from the last one (`fade=0.35`), and the last one leads in `style["focus"]`. `slim_colorbar()` replaces the legend, and one callout names the curve to read. Unordered curves stay gray, with only the one that matters in `style["focus"]`.
- **Multi-panel:** `layout="constrained"`, shared axes, and bold `(a)`, `(b)`, `(c)` at the top left.
- **Bars:** horizontal for long names, sorted by value, with the number at the end of each bar and the numeric axis hidden.
- **3D surfaces:** `mesh_surface()`: color by height, fine white wire mesh, soft lighting, no axes or panes. Camera `elev` 35 to 45, `azim` -45. When readers need values, add a slim colorbar.
- **Layers and activations:** boxes in space, one per layer, each wireframed in warm gray and filled with its strongest real activations, starting from the input image. Export these as PNG or PDF; the tiles are too many for SVG.
- **Matrices side by side:** a tight grid of small panels on one shared color scale, with thin warm-gray frames.
- **Heatmaps:** cell borders only below 15 × 15. Slim colorbar: `shrink=0.8`, `aspect=25`, no outline.
- **Vector fields:** `streamplot` with color or line width mapped to magnitude.
- **Schematics:** rounded blocks, with gaps between blocks of at least 30% of block width. Dimensions use dotted extension lines and a double-headed arrow; where the space is narrow, pull the dimension line out to the side and put the label there (ISO/ASME side-pull leader).

## Templates (`scripts/`)

- `generate_timeline_plot.py`: ordered family of raw curves with a callout
- `generate_line_family.py`: a hundred ordered curves, readable at a glance
- `generate_surface_plot.py`: 3D landscape under a wire mesh, with one slice marked
- `generate_layer_stack.py`: network as boxes filled with activations
- `generate_activation_grid.py`: grid of matrices on one scale
- `generate_distribution_plot.py`: box plot with raw points
- `generate_schematic_vector.py`: pipeline schematic with a dimension
- `generate_booktabs_table.py`: LaTeX three-line table
