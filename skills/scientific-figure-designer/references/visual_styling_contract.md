# Scientific Visual Styling Contract & Colorblind-Safe Standards

## 1. Color Palettes (Colorblind-Safe & Grayscale Robust)

### A. Categorical / Qualitative Data (Okabe & Ito 2008)
Use the Okabe-Ito universal palette for distinct experimental conditions or categories:
```python
OKABE_ITO = {
    "black":       "#000000",
    "orange":      "#E69F00",
    "sky_blue":    "#56B4E9",
    "bluish_green":"#009E73",
    "yellow":      "#F0E442",
    "blue":        "#0072B2",
    "vermilion":   "#D55E00",
    "reddish_purple":"#CC79A7",
    "grey":        "#999999"
}
```

### B. Sequential & Diverging Continuous Colormaps
- **Sequential:** `viridis`, `cividis`, `plasma` (perceptually uniform across grayscale and CVD).
- **Diverging:** `coolwarm`, `RdBu_r`.
- **FORBIDDEN:** `jet`, `rainbow` (introduces artificial visual boundaries).

---

## 2. Typography Tiers by Medium

| Medium | Axis Titles | Tick Labels & Direct Annotations | Curve Labels / Callouts | Headline Takeaway |
| :--- | :--- | :--- | :--- | :--- |
| **Journal Paper (2-col)** | 9.0–10.0 pt | 8.0–8.5 pt | 8.5–9.0 pt (bold) | Caption only |
| **Journal Paper (1-col)** | 10.0–11.0 pt | 9.0–9.5 pt | 9.5–10.0 pt (bold) | Caption only |
| **Research Poster** | 20.0–24.0 pt | 16.0–18.0 pt | 18.0–22.0 pt (bold) | 28.0–32.0 pt (bold header) |
| **Slide Presentation** | 24.0–28.0 pt | 20.0–22.0 pt | 22.0–26.0 pt (bold) | 32.0–36.0 pt (slide title) |

---

## 3. Matplotlib RCParams Template (Publication-Grade Base)

```python
import matplotlib.pyplot as plt

def apply_publication_theme(medium="paper"):
    if medium == "paper":
        plt.rcParams.update({
            "font.family": "sans-serif",
            "font.sans-serif": ["DejaVu Sans", "Helvetica", "Arial"],
            "font.size": 9.0,
            "axes.titlesize": 10.0,
            "axes.labelsize": 9.5,
            "xtick.labelsize": 8.5,
            "ytick.labelsize": 8.5,
            "legend.fontsize": 8.5,
            "figure.titlesize": 11.0,
            "lines.linewidth": 1.75,
            "lines.markersize": 5.0,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": True,
            "grid.color": "#E5E5E5",
            "grid.linestyle": ":",
            "grid.linewidth": 0.6,
            "figure.dpi": 300,
            "savefig.dpi": 300,
            "savefig.bbox": "tight"
        })
    elif medium == "slide":
        plt.rcParams.update({
            "font.family": "sans-serif",
            "font.sans-serif": ["DejaVu Sans", "Helvetica", "Arial"],
            "font.size": 22.0,
            "axes.labelsize": 24.0,
            "xtick.labelsize": 20.0,
            "ytick.labelsize": 20.0,
            "lines.linewidth": 3.5,
            "lines.markersize": 10.0,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": False,
            "savefig.bbox": "tight"
        })
```

---

## 4. Technical Drawing & ISO/ASME Side-Pull Leader Lines

When drawing schematics, system boundaries, or dimensions:
- Clearance between containers must be $\ge 30\%$ of container width.
- Linear dimensions: Dotted extension lines (`ls=":"`) + double-headed arrow (`arrowstyle="<->"`).
- In constrained spaces: Extend horizontal dimension line outward into clear canvas space as a continuous solid leader line (`ax.plot([x_ext, x_leader], [y_dim, y_dim])`) and place label card beside it (`ha="left", va="center"`). Zero visual collisions.
