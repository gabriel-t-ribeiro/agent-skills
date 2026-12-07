---
name: scientific-figure-designer
description: Designs, structures, and generates publication-grade scientific figures, plots, tables, and vector schematics based on the MIT OpenCourseWare Figure Design framework (Anouksha Thomas, AeroAstro Communication Lab) and ISO/ASME technical drawing standards. Use whenever the user asks to create, improve, or format a figure, plot, chart, table, or schematic for reports, papers, dissertations, presentations, or data exploration.
---

# Scientific Figure Designer: MIT OCW Framework & Universal Visual Pipeline

This skill structures the design and code generation for all visual technical communication—including quantitative coordinate plots, academic three-line tables, vector schematics, and optical setup figures. It enforces high signal-to-noise ratios (SNR), accessible colorblind-safe palettes, and explicit visual format taxonomy.

Reference Framework: [MIT OpenCourseWare - Figure Design](https://www.youtube.com/watch?v=amKfmKpKsMM) (AeroAstro Communication Lab).

---

## 1. Two-Track Operational Routing

When this skill is activated, route execution through one of two tracks based on user intent:

```
                          User Request for Visual / Data
                                         │
                 ┌───────────────────────┴───────────────────────┐
                 ▼                                               ▼
     TRACK A: DELIVERABLE MODE                       TRACK B: SCRATCH / EXPLORATION
  (Paper, Report, Dissertation, Slide)              (Data inspection, debugging in chat)
                 │                                               │
        [Interactive Triage]                        [Autonomous Best-Vehicle Logic]
   Ask Purpose, Medium, Vehicle &                  Selects best plot/table under the hood.
       Legibility Strategy                             Outputs immediate working code +
                 │                                         1-sentence design note.
                 ▼                                               ▼
       [Production Asset]                                [Immediate Code]
```

### Track A: Deliverable Mode (Paper, Report, Thesis, Presentation, Poster)
Trigger when the user mentions an end deliverable (*"figure for the paper"*, *"diagram for my report"*, *"plot for the dissertation"*, *"slide graphic"*).

**Protocol:** Pause and run the **MIT Socratic Triage (Max 2 Rounds)** before outputting production code:
1. **Round 1: Context & Core Takeaway**
   - **Purpose:** *"What is the single, one-sentence takeaway message the reader must draw from this visual?"*
   - **Audience:** Specialist domain reviewers (thesis jury, journal) vs. broad multidisciplinary conference?
   - **Setting / Medium:** Journal Paper (8–9 pt font, high data density, comprehensive standalone caption) vs. Slide (24–32 pt bold, zero separate legends, 3-second grasp) vs. Poster (readable from 1.5–2m).
2. **Round 2: Vehicle & Legibility Strategy**
   - Challenge format selection: Is a plot truly superior, or does the data call for a clean 3-line table or schematic?
   - Check anti-patterns: Ensure distribution shape is not hidden by simple mean $\pm$ SD bar charts.
   - Confirm legibility: Direct line labeling at terminus, high-contrast fonts, dual-channel encoding (color + marker/style).

### Track B: Scratch & Exploration Mode (Looking at Data in Chat)
Trigger when the user asks for immediate inspection without mentioning a deliverable (*"plot this"*, *"quick visual of these arrays"*, *"let me see what this looks like"*).

**Protocol:** **Zero interrogation. Zero blocking.** Output working Python code immediately, but **autonomously apply the MIT vehicle & legibility evaluation under the hood**:
- Never default to a naive bar chart if the data has multiple samples; use a boxplot + jitter or KDE to show distribution topology.
- Strip bounding box junk, apply direct line labeling, and use Okabe-Ito / Viridis palettes.
- Append a brief 1-sentence design note explaining why that specific chart type was chosen (e.g. *"Used a boxplot + jitter instead of a bar chart to preserve the bimodal distribution topology"*).

---

## 2. Universal Visual Format Taxonomy (MIT Course Framework)

Always select the format that maximizes clarity for the data's complexity:

```text
Information Nature & Complexity
│
├── Exact, isolated scalar values (≤ 3 numbers)
│   └── Format: Narrative Text (e.g., "Yield strength increased by 14% to 410 MPa.")
│
├── Structured lookup of discrete values across multiple categories
│   └── Format: Academic Table (LaTeX booktabs: toprule, midrule, bottomrule; no vertical lines)
│
├── Hardware setup, specimen morphology, optical frames
│   └── Format: Photograph / Optical Frame (with embedded scale bar and focus annotations)
│
├── Mechanism, internal architecture, pipeline, or system flow
│   └── Format: Schematic Illustration (vector boxes, clearance ≥ 30%, ISO side-pull leader lines)
│
└── Quantitative relationships, patterns, and behaviors
    └── Format: Coordinate Plot (Line, Scatter, Histogram, Box/Violin)
```

### Chart Type Decision Matrix & Anti-Pattern Guardrails

| Data Goal | Recommended Vehicle | Anti-Pattern to Strictly Avoid | Operational Rule |
| :--- | :--- | :--- | :--- |
| **Statistical Distribution** | Histogram, Box Plot, Violin / Jitter Plot | **Bar chart showing only mean $\pm$ SD** | Bar charts hide bimodal distributions, skewness, and severe outliers. Always plot distribution shape. |
| **Continuous Trend Over Time** | Line Plot (monotonic continuous X) | Bar charts with categorical spacing | Proportional X scaling. Direct label at line terminus (no floating legend box). |
| **Correlation & Multi-Variable** | 2D/3D Scatter Plot with dual encoding | Connecting points with artificial lines | Never connect points with a line unless an underlying continuous physical function or time sequence connects them. |
| **Part-to-Whole Composition** | Horizontal Normalized Bar Chart | **Pie Charts** (especially 3D or multi-slice) | Human vision cannot accurately compare radial angle slices. Use linear lengths aligned to a shared baseline. |

> **The Golden Rule of Plotting:** Always plot the raw data points before generating summary statistics. Summary metrics (mean, standard deviation, correlation coefficients) can mask fundamentally different data topologies (Anscombe's Quartet / Datasaurus Dozen).

---

## 3. Signal-to-Noise Ratio (SNR) & Legibility Invariants

1. **Eliminate Chart Junk:**
   - Remove outer bounding boxes (`ax.spines['top'].set_visible(False)`, `ax.spines['right'].set_visible(False)`).
   - Strip gray canvas backgrounds.
   - Mute or suppress gridlines (use light gray `:E0E0E0`, linewidth $\le 0.7$ with `ax.set_axisbelow(True)`).
2. **Direct Line Terminus Labeling:**
   - Eliminate separate floating legend boxes. Place series labels directly at the end of data curves (`ax.text(x[-1] + dx, y[-1], "Series Name")`) in the series color.
3. **Redundant Dual-Channel Visual Encoding:**
   - Never rely solely on color. Combine color with distinct line styles (`-`, `--`, `:`) or marker shapes (`o`, `s`, `^`) so the graphic remains 100% readable in grayscale and for colorblind readers.
4. **ISO/ASME Side-Pull Leader Dimensioning (Constrained Spaces):**
   - For schematics and geometric drawings: when vertical or horizontal space between extension lines is narrow, extend the dimension line outward past the extension line into clear space (`ax.plot([x_ext, x_leader], [y_dim, y_dim])`) and anchor the label to the side (`ha="left", va="center"`). Zero visual collisions.
5. **Clearance Gaps in Schematics:**
   - Multi-container architecture or pipeline diagrams must feature clearance gaps $\ge 30\%$ of container width between major blocks.
6. **Dual-Layer Delivery:**
   - In Track A, always pair the visual with:
     - A comprehensive standalone caption (thesis, sample size $n$, conditions, and error representation).
     - Clean, machine-readable Alt-Text for screen readers and digital indexing.
