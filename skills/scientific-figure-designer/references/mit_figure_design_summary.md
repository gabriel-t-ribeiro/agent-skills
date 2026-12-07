# MIT OpenCourseWare: Figure Design Framework & Review Checklist

**Instructor / Presenter:** Anouksha Thomas (AeroAstro Communication Lab, MIT)  
**Lecture Video:** [MIT OpenCourseWare - Figure Design](https://www.youtube.com/watch?v=amKfmKpKsMM)

---

## 1. Core Philosophy: From Data Dump to Knowledge Transfer

In technical communication, a figure does not exist merely to display raw measurements or prove that an experiment took place. Its primary function is to **communicate what was learned from the data**.

### Four Operational Criteria for Success:
1. **The One-Sentence Takeaway:** The figure must resolve to a single, unequivocal claim (e.g., *"Thermal conductivity degrades non-linearly once porosity exceeds 12%"* rather than *"Plot of thermal conductivity vs. porosity"*).
2. **Direct Evidentiary Support:** Every data series, callout, and error bar must directly defend that single takeaway. Data unrelated to the central claim belongs in an appendix or a separate graphic.
3. **Frictionless Signal Extraction:** The visual encoding (color, position, shape) must allow the reader to verify the claim within seconds without cognitive friction.
4. **Standalone Interpretability:** The graphic, together with its caption and legends, must be completely self-contained. A reader should never need to hunt through the body text to understand an axis or trendline.

---

## 2. Context Triage: Purpose, Audience & Setting

```
                      ┌──────────────┐
                      │   PURPOSE    │
                      │ (Takeaway)   │
                      └──────┬───────┘
                             │
              ┌──────────────┴──────────────┐
              ▼                             ▼
       ┌──────────────┐              ┌──────────────┐
       │   AUDIENCE   │              │   SETTING    │
       │(Expert/Broad)│              │(Paper/Slide) │
       └──────────────┘              └──────────────┘
```

### Audience Calibration
* **Specialist / Domain Expert (Journal Reviewer, Thesis Jury):** Parses domain-specific conventions, non-dimensional numbers (e.g. $Re$, $Nu$), and statistical representations (whisker bounds, confidence bands). Emphasis is on precision and unambiguous error quantification.
* **Broad Technical / Multidisciplinary Audience (Conference, Funding Agency):** Requires explicit definitions of variables, physical units directly on axes, simplified visual structures, and visual callouts guiding the eye directly to the inflection points.

### Setting / Medium Calibration
* **Journal Paper:** High visual complexity, high cognitive load budget (reader controls pacing). Typography: 8–10 pt final print size. Caption: Comprehensive, self-contained, defining all symbols, sample sizes ($n$), and statistical intervals.
* **Research Poster:** Moderate complexity, reader stands 1.5–2 meters away. Typography: 18–24 pt minimum. Heavy line weights, bold headline callouts adjacent to key trends.
* **Slide Presentation:** Minimal complexity, very low cognitive load budget (3–5 seconds while listening). Typography: 24–36 pt bold sans-serif. Zero separate legends (direct labeling), high contrast, active takeaway title.

---

## 3. Visual Representation Taxonomy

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

### Chart Selection & Anti-Pattern Rules

| Analytical Objective | Recommended Format | Anti-Pattern to Strictly Avoid | Operational Rule |
| :--- | :--- | :--- | :--- |
| **Statistical Distributions** | Histograms, Box Plots, Violin / Jitter plots | **Bar charts showing only mean $\pm$ SD** | Bar charts conceal bimodal distributions, skewness, and severe outliers. Always plot distribution shape. |
| **Trends Over Time** | Line Plot (monotonic continuous X) | Bar charts with categorical spacing | Proportional continuous X scaling. Direct label at line terminus (no floating legend box). |
| **Correlation & Relationships** | 2D/3D Scatter Plots with dual encoding | Connected lines on unordered discrete categories | Never connect points with a line unless there is an underlying continuous function or sequential dependency. |
| **Part-to-Whole Composition** | Horizontal Normalized Bar Chart | **Pie Charts** (especially 3D or multi-slice) | Human vision evaluates linear lengths along a shared baseline far more accurately than radial angle slices. |

> **The Golden Rule of Plotting:** Always plot the raw data points before generating summary statistics. Summary metrics (mean, standard deviation, correlation coefficients) can mask fundamentally different data topologies (Anscombe's Quartet / Datasaurus Dozen).

---

## 4. Signal-to-Noise Ratio (SNR) Protocol

$$\text{SNR} = \frac{\text{Information critical to the core takeaway}}{\text{Visual elements that distract, clutter, or confuse}}$$

1. **Strip Chart Junk:** Remove outer bounding boxes. Keep only the primary X and Y coordinate axes. Remove grey/patterned backgrounds. Mute or suppress minor gridlines.
2. **Eliminate Floating Legends:** Separate legends force the reader's eye to bounce between the color key and data points, consuming working memory. Label curves and clusters directly using the series color.
3. **Redundant Dual-Channel Encoding:** Never rely solely on color. Combine color with line styles (solid, dashed, dotted) or marker shapes (circles, squares, triangles) so data remains 100% interpretable in grayscale and by colorblind readers.
