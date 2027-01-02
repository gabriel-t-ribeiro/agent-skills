---
name: boost-math-check
description: >-
  Run an adversarial math, physics, and numerical verification pass using the
  Boost Solve-Verify Loop (Solver, Breaker, Judge) paired with deterministic
  tests and physical-validation checks. Use when invoking `/boost-math-check`
  on scientific computing, control, optics, or simulation code (e.g.,
  `CTF2_python` vs `ctf2_benchmark_matlab`, MPC/ROA logic).
---

# Boost Math Check (`/boost-math-check`)

Wrapper skill that invokes the **Boost** plugin's Solve-Verify Loop (SVL)
specifically for **mathematical, physical, and numerical verification**.

## When to use

- Auditing equations, units, sign/scaling conventions, or boundary conditions.
- Comparing a Python port against a reference benchmark (e.g., `CTF2_python` vs.
  `ctf2_benchmark_matlab` for 0- vs. 1-based indexing, FFT/filter parity, and
  numerical tolerances).
- Checking optimization, control (MPC/ROA), calibration, or simulation code for
  NaN/divide-by-zero regimes, instability, or hidden assumptions.

## Procedure

1. Read the Boost plugin router at
   `~/.gemini/config/plugins/boost/skills/boost/SKILL.md` and delegate the task
   to **`boost_coordinator`** (Tier 2 — always run the full Solve-Verify Loop
   unless the user explicitly says `"skip verification"`).
2. In the `USER_REQUEST` handed to `boost_coordinator`, include this
   verification brief alongside the user's exact request:
   - Verify all equations, dimensions/units, and sign/scaling factors.
   - Probe edge cases: zero case, tiny perturbation, boundary conditions,
     degenerate/empty inputs, NaN/Inf/divide-by-zero regimes, and indexing
     mismatches (e.g., Python 0-based vs. MATLAB 1-based) when a reference
     implementation exists.
   - If the target implements physics, optics, vision, or numerical modeling,
     follow the `physical-validation` skill (synthetic ground-truth phantoms,
     physical bounds, directionality checks) and require deterministic `pytest`
     or script output as evidence before passing.
   - State exact numerical tolerances and report any unverified assumptions.
3. Wait reactively for `boost_coordinator` to finish. Do not edit workspace
   files after it returns; present its verified findings and link all modified
   files or generated outputs.
