---
name: physical-validation
description: Validates physics, optics, vision, and numerical pipelines against mathematically known synthetic phantoms (zero case, tiny perturbation, exact known geometry, direction and physical bounds) via deterministic pytest suites, multi-parameter 2D/3D sweeps, and an interactive Tufte-style HTML visual simulator (docs/validation/<topic>.html). Use when implementing or refactoring physical equations, depth-from-defocus, void fraction, calibration, or image-measurement code, or when the user asks to "validate physically" or "test with synthetic ground truth".
---

# Physical Validation (`physical-validation`)

Code that runs without crashing can still be physically wrong. This skill helps catch math and implementation bugs early by testing equations and pipelines against **simplified, mathematically known synthetic inputs** and generating an **interactive visual HTML report** so the engineer can inspect behavior directly.

> **Epistemic Caveat:** Synthetic phantoms and mini-simulators are **simplified physical models**, not total ground-truth reality. Passing them never proves real-world accuracy—it verifies that your code behaves as intended under controlled assumptions and makes bugs much easier to spot. Never write *"this proves the real system is exact."*

---

## 1. Core Workflow

1. **Identify the Physical Law, Assumptions & Inputs:** State the governing equation, simplifying assumptions, input parameter(s) (e.g., defocus blur $\sigma$, bubble radius $R$, fluid fraction $\alpha_{\text{true}}$), expected output, and physical bounds.
2. **Build Synthetic Phantoms + `pytest` Suite (`tests/test_physical_validation.py`):**
   - Start with **ideal, noise-free phantoms** (analytical Gaussian PSF blur, synthetic spheres/cylinders in a pipe) with exact closed-form ground truth and explicit tolerances (`pytest.approx(..., abs=..., rel=...)`).
   - Enforce all **4 mandatory test cases** below.
   - Optionally add a **degradation sweep** (sensor noise, pixel discretization, overlapping bubbles) to map where accuracy breaks down.
3. **Multi-Parameter Sweeps (1D Curves & 3D Response Surfaces):**
   - When two physical parameters can interact (e.g., defocus $\sigma$ and bubble size $R$), run a **2D parameter grid** that checks monotonicity/error bounds per slice in `pytest` and surfaces cross-coupling bugs (e.g., small bubbles biasing depth).
   - Print a **compact numeric summary** (max error, monotonicity pass/fail per slice, worst-case regime) to stdout so the AI agent can verify behavior numerically.
4. **Generate Interactive Visual Report (`docs/validation/<topic>.html`):**
   - Write a self-contained, clean Tufte-style HTML page showing:
     - **Expected simplified model curve/surface** vs. **actual code output** (2D curve for 1 parameter; 3D surface or heatmap for 2 interacting parameters).
     - **Error / residual plot** highlighting where the implementation diverges from the simplified model.
     - **Interactive mini-simulator** (parameter sliders + synthetic phantom preview when sweeping parameters) so the engineer builds intuition and can spot anomalies visually.
   - Open `docs/validation/<topic>.html` in the browser (`open docs/validation/<topic>.html` on macOS) and link it in chat.
5. **Run & Verify:** Run `uv run pytest tests/test_physical_validation.py` (or `pytest`) and confirm all physical checks pass.

---

## 2. The 4 Mandatory Physical Checks

Every physical validation suite must include these four cases:

1. **Zero Case (Null State):**
   - Put nothing in → get `0` out.
   - *Examples:* Perfectly in-focus image ($\sigma = 0$) → distance $z = 0$; empty pipe ($\alpha_{\text{true}} = 0$) → measured void fraction $\alpha = 0$.
2. **Tiny Case (Small-Signal Sensitivity):**
   - Put a small known quantity in → recover that small quantity within tolerance (proves the pipeline does not swallow small signals via thresholding or discretization).
   - *Examples:* $1\%$ fluid ($\alpha_{\text{true}} = 0.01$) → $\alpha \approx 0.01$; small defocus $\sigma_1$ → positive $z_1$ matching the simplified model.
3. **Exact Known Shape (Analytical Phantom):**
   - Construct a simple synthetic object whose exact physical answer is known in closed form → code matches the analytical ground truth under the phantom's assumptions.
   - *Examples:* Single sphere/bubble of known radius $R$ inside a known pipe volume $V_{\text{pipe}}$ → recovered vapor volume fraction matches $\frac{4}{3}\pi R^3 / V_{\text{pipe}}$; synthetic edge/target blurred by known $\sigma$ → recovered distance $z(\sigma)$ matches the thin-lens / defocus equation.
4. **Direction & Limits (Monotonicity & Physical Bounds):**
   - Turning the driving physical parameter up moves the output in the right direction, and outputs never break physical limits.
   - *Examples:* Increasing defocus $\sigma$ strictly increases estimated distance $z$; void fraction always satisfies $0 \le \alpha \le 1$; non-negative quantities (mass, energy, distance, variance) never go negative.
