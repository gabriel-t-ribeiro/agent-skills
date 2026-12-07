# Manuscript Guidelines & LaTeX Conventions

## Figure & Cross-Reference Rules
- **Always use `\autoref{...}` for image and figure references**:
  - Never use `Fig.~\ref{fig:...}` or `Figure~\ref{fig:...}`.
  - Always write `\autoref{fig:...}` (or `\autoref{tab:...}`, `\autoref{sec:...}`).
  - **Reason**: `\autoref` turns the entire phrase (e.g. "Figure 1") into the clickable hyperlink anchor, making citations and navigation significantly easier and more accessible to the reader.

## LaTeX Build & Git Tracking
- Do not commit LaTeX auxiliary files (`.aux`, `.log`, `.synctex.gz`, `.fdb_latexmk`, `.fls`, `.bbl`, `.blg`).
- `main.pdf` is intentionally tracked in Git so readers can view the compiled paper without local TeX installation.
- Keep subfigures properly formatted with controlled spacing (`\hspace{...}`) rather than expanding rubber spaces (`\hfill`) when centered.

## Mathematical Formulations & Equation Notation
- **Explicit Definition of All Formula Components**:
  - Every mathematical formula and equation appearing in the text must have **all of its components, variables, indices, subscripts, and constants explicitly defined and explained** immediately in the surrounding text (e.g., using a dedicated "where $x$ represents..., $y$ is..." clause).
  - No symbol should ever be left undefined or assumed to be obvious to the reader.
- **Ground Mathematical Indices in Plain Language**:
  - In scientific writing, mathematical indices and dimensions (e.g. rows, columns, coordinates, time-steps) must always be grounded in plain nouns alongside the notation. Never assume the reader remembers what each index or axis represents.
- **Strict Cleanliness from Software Code Artifacts**:
  - Never include raw internal software identifiers, script file extensions, or code variable names in formal manuscript prose. Present concepts exclusively through their rigorous mathematical, physical, or algorithmic definitions.
- **Visual Grounding via Figures/Schematics**:
  - Geometric, physical, and optical variables (e.g., coordinate frames, semi-axes, chord lengths, tilt angles, key dimensions) should preferably be anchored with an explanatory schematic/figure.
  - Visual grounding eliminates ambiguity, enhances clarity for reviewers, and ensures rigorous reproducibility.

## Consistent Nomenclature & Terminology Rules (Universal Principle)
- **Universal Rule of Single Identification (Zero Synonyms / No "Elegant Variation")**:
  - In scientific and technical writing, **never use synonyms** for *any* concept, parameter, method, component, or physical entity once it has been introduced.
  - Every defined concept (hardware components, mathematical variables, algorithmic steps, optical metrics, boundary conditions, physical phenomena) must maintain a strict **1:1 lexical mapping**: use the exact same canonical term every single time it is referenced.
  - Alternating terms (introducing stylistic synonyms) creates semantic ambiguity, misleading reviewers into thinking a different entity, modified geometry, or alternate formulation is being introduced.
- **Mandatory Canonical Anchors**:
  - Pick canonical terms for key components early (e.g. always use `"experimental setup"` rather than alternating with `"test rig"`, `"test bench"`, `"facility"`, etc.).
  - Apply strict 1:1 consistency across all sections, titles, code, tables, and captions.

## Scientific Figures, Vector Schematics & Diagram Styling Rules
- **No Overlap Principle (Zero Visual Collisions)**:
  - Text cards, equation boxes, annotations, and callouts must never straddle, collide with, or be impaled by canvas borders, container frames, plotted curves, or coordinate axes.
  - Multi-panel or sequence schematics must feature wide, dedicated inter-container clearance gaps ($\ge 30\%$ of container width) so that connecting status cards sit entirely in clear space without intersecting frame boundaries.
  - Dynamic trajectory arcs, connection arrows, or curves must never be severed, covered, or obscured by overlying annotation cards. Place explanatory text cards strictly above curve peaks or outside trajectory envelopes.
- **Engineering Dimensioning Standards & Side-Pull Leader Lines**:
  - Linear dimensions and physical lengths must follow standard technical drawing conventions (ISO/ASME drafting standards):
  - Project dotted extension lines (`ls=":"`) outward from the exact measurement extremities into clear canvas space.
  - Draw a parallel double-headed arrow (`arrowstyle="<->"`) terminating precisely at the extension lines.
  - **Side-Pull Leader Dimensioning (Constrained Spaces)**: Whenever the space between or directly beneath extension lines is narrow, crowded, or would collide with underlying geometry, centerlines, coordinate axes, or other annotations:
    - Do *not* squeeze or center the label card between or directly under the extension lines.
    - Extend the horizontal dimension line outward past the outer extension line into adjacent clear canvas space as a continuous solid leader line (`ax.plot([x_ext, x_leader], [y_dim, y_dim])`).
    - Anchor the dimension label card to the side, directly aligned with the leader line (`ha="left", va="center"`), guaranteeing zero visual collisions with the primary figure geometry.
- **Clearance Around Gradient Curves & Shaded Regions**:
  - Never place text boxes directly inside narrow shaded regions where curves have steep gradients.
  - Place descriptive cards in adjacent open canvas space to the side of the shaded region, using a horizontal pointer arrow directed into the zone.
  - Always maintain a clear margin ($\ge 10\text{--}15\%$ of axis range) from any plotted curve.
- **High Legibility Font Sizes & Math Typography in Diagrams**:
  - All mathematical equations, formulas, fraction terms, indices, and descriptive text cards embedded in scientific schematics must use large, prominent font sizes (minimum `fontsize >= 9.0` for sub-labels and math cards, `fontsize >= 11.0` for frame headers and primary vectors).
  - Fractions and nested matrix expressions must never be rendered in tiny scripts (avoid `< 8.0 pt`) that degrade when scaled down in journal column formats. Figures must remain instantly legible under peer review and editorial inspection.
- **Matplotlib Mathtext Formatting**:
  - Never use raw LaTeX macros like `\textbf{...}` or `\&` outside math mode; use standard mathtext (e.g., `$\mathbf{(a)}$ Title & Subtitle`).
  - Use supported mathtext operators (`\leq`, `\geq`, `\to`, `\mathrm{-}`, `\tilde{...}`).

## Punctuation & Scientific Clarity Rules
- **No M-Dashes for Punctuation**: Do not use m-dashes (`---` or `--`) for punctuation anywhere in the manuscript. Use clear alternatives such as commas, parentheses, or simple sentence restructuring. (Hyphens for compound words and en-dashes for numerical ranges or author names are still permitted.)
- **Direct, Accessible Scientific Writing (No Artificial Complications)**:
  - Scientific writing must be rigorous and formal, but **prioritize clarity and ease of understanding above all else**.
  - Avoid overly dense, convoluted phrasing, excessive jargon, or pseudo-intellectual filler. If an idea can be explained in plain, direct language, always choose the simpler formulation.
  - State the physical motivation, experimental condition, or algorithmic choice plainly so that reviewers and practitioners can follow the logic without ambiguity.
- **Active Voice for Novel Contributions (Highlighting Original Work)**:
  - When introducing novel algorithms, physical formulations, geometric models, or pipelines created in this work, **make the original contribution immediately obvious to the reader**.
  - Use active, deliberate phrasing such as *"we develop"*, *"we propose"*, *"we implement"*, or *"to solve X without violating Y, we design..."* rather than ambiguous passive constructions (e.g. avoid *"reconstructing X requires Y"*, which sounds like citing existing literature and prompts reviewers to ask for a citation).
  - Explicitly state the physical logic and the exact role division (e.g. *"For X, we do A; for Y, we do B"*), leaving zero doubt that the framework was built specifically in this study.
