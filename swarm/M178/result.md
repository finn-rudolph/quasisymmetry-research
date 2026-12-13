# M178 result · Does a periodic axis close in space?

**Most important points.**

- **The tool.** `swarm/M178/closure.py` is an importable closure test for smooth periodic curvature k>0 and signed
  Frenet torsion τ_f on a specified circuit. Reflection symmetry is not required. It returns the displacement vector
  and the relative rotation, each with its own dimensionless errors and verdict. 19 reproducible tests pass
  (`runs/tests.txt`; also under pytest 9.2).
- **Structure.** One data period decides closure on every circuit. If the data have period L0, the motion of one
  period is a screw with angle θ and pitch h. The circuit of n periods closes iff h = 0 and nθ ∈ 2πℤ (or ΔX = 0 when
  θ = 0).
  - For q ≥ 2 periods, closure is therefore **two** conditions on one period, not six. These are
    `screw_residuals(..., p, q)`.
  - Rank ≤ 2 has a short exact proof (below). It is numerically confirmed on the three X31 axes: at the closed
    circuit, the six conditions have a **rank 2** linearization under perturbations with period L0 (singular values
    11.7–12.4, 7.8–10.3, then ≤ 1.7e-14).
  - Under period-3L0 perturbations the rank is 6. The rank-2 image is exactly the twist about and slide along the
    screw axis (to 4e-15).
  - This generalizes X31's (f1, f2) to data without symmetry. The screw/monodromy reduction itself is classical; what
    is new here is a validated tool in the repository.
- **Pitfall (mpmath).** If the circuit length T or any data constant is built at mpmath's default 15 digits, the
  closure residual stalls at about 1e-16. The integration still looks converged, here to 1e-23
  (`runs/x31_axes_T15digits.txt`). `closure_mp` now warns about this.

Evidence level for everything below: **numerical, internally checked** (CLAIM). The closure of the three X31 axes
itself is already proved (Arb, e9ddaa30). This lane re-confirms it numerically with independent code in the Frenet
frame.

## Conventions (stated in the module docstring)

- **Parameter and speed.** The parameter is t ∈ [t0, t0+T] with speed g = ds/dt. With g = 1, t is the arclength s.
  - The circuit's arclength L = ∫g dt is always reported.
  - S6's φ = 2πs/L0 is g = L0/(2π), and n periods is T = 2πn (`phi_convention`).
  - k and τ are functions of the parameter.
- **Frame.** R = [T N B_f] has columns in world coordinates, with R(t0) = I and X(t0) = 0. It satisfies R' = gRΩ,
  where Ω = [ω]× and ω = (τ, 0, k) is the Darboux vector in the body frame. X28's ordered frame (n, b, t) is the same
  system with permuted columns.
- **Circuit motion.** The motion is (M, ΔX) = (R(t0+T), X(t0+T)), written in the initial Frenet frame (T0, N0, B0).
  The curve continues as x ↦ Mx + ΔX.
- **Returns.** The position return is measured by |ΔX|/L. The frame return is measured by the rotation angle
  θ ∈ [0, π] of M, computed by atan2 so that a half-turn gives θ = π. A test on the skew part alone would accept a
  half-turn.

## How it decides (separate for the position and the frame return)

| quantity | what it is |
|---|---|
| value | \|ΔX\|/L, or θ in radians |
| err_int | change between the two finest step counts of a 12th-order Gauss–Legendre collocation on SE(3), at least 8u√N and the orthogonality defect |
| err_cross | difference from an independent adaptive DOP853 integration of the 12-dimensional Frenet system |
| err_input | rigorous bound for pointwise input errors \|δk\|, \|δτ\| ≤ rel·\|·\| (+abs), from d_SO(3)(R1, R2)(L) ≤ ∫\|ω1−ω2\|ds (bi-invariance): frame ≤ 2·rel·Θ, position/L ≤ rel + that, with Θ = ∫√(k²+τ²)ds |
| verdict | `returns` if value ≤ 10·budget, `MISMATCH` if ≥ 100·budget, `undecided` otherwise (then use `closure_mp`); `unfinished` if step doubling hit Nmax first |

- **Refinement table.** Every report prints its table of step-doubling levels.
  - A resolved mismatch keeps its digits on refinement.
  - A residual at precision falls with refinement to the rounding floor. In `closure_mp` it falls further with the
    working precision.
- **How conservative the budget is.** In float64 the budget is conservative by about 10–1000×
  (`runs/projection_probe.txt`, `runs/gray_zone.txt`).
  - Closure-level budgets are about 1.5e-13 (X31, three periods).
  - A near miss below about 1e-12 needs `closure_mp`.

## Results

1. **X31's three M23 axes, all checked in the Frenet frame** (`x31_axes.py`, `runs/x31_axes.{txt,json}`;
   parameters from `swarm/X31/runs/closure_mp.json`).

   | ρ | one period π/ν: \|ΔX\| | θ/π | pitch | repetitions | 3π/ν: \|ΔX\|/L, θ (float64) | 3π/ν at 40 digits |
   |---|---|---|---|---|---|---|
   | 0 | 2.744950 | 0.666666666666668 | −4e-15 ± 3e-13 | 3 | 2.4e-15, 2e-15 → closed | 4.0e-32, 1.8e-31 |
   | 1/5 | 2.619383 | 0.666666666666668 | −1e-15 ± 3e-13 | 3 | 2.0e-15, 1e-15 → closed | 2.4e-32, 1.8e-31 |
   | 2/5 | 2.452684 | 0.666666666666668 | −9e-16 ± 3e-13 | 3 | 1.8e-15, 1e-15 → closed | 3.3e-32, 2.7e-31 |

   - One period is a mismatch in both returns: ΔX is perpendicular to the screw axis, and the frame is rotated by
     2π/3.
   - **Independent equations.** X31's Bishop Taylor integrator converted to the Frenet frame agrees with this routine
     to |ΔX diff|/L ≤ 2.4e-15 and frame angle ≤ 2.2e-15 on one and on three periods. The circuit lengths agree with
     X31's `length` to 1e-13.
2. **Helices** (`test_helices_exact_motion`, `test_helix_full_turn_drift_direction`, `test_helix_pitch_never_closes`).
   - Five (k, τ) pairs, including τ < 0, on three circuits each. M and ΔX match the closed form
     exp(LΩ), V(L)e1 to 1e-13.
   - After a full turn the frame returns, and the position moves by 2πτ/w² along (τT0 + kB0)/w. The sign of τ sets the
     direction.
   - On generic circuits the pitch τL/w is resolved, so no repetition closes.
   - At 25 and 40 digits, |ΔX| − π falls to 5e-26 and 9e-44 (`precision.py`).
3. **Planar control** (τ = 0, ds/dθ = 1 − (5/9)cos(2θ/3), 0 ≤ θ ≤ 3π, L = 3π).
   - The position returns: 8e-16 in float64, 3e-23 at 25 digits, 1e-37 at 40 digits.
   - The frame is a half-turn about B0: θ = π to 1e-13 in float64 and 5e-37 at 40 digits. The skew part is below 1e-13.
     The verdict is a frame MISMATCH.
   - The screw predicts that two repetitions close, and the 6π circuit does close.
4. **Data without reflection symmetry** (closed trigonometric curves with generic phases; k, τ_f and speed are exact
   from the derivatives).
   - The generic curve closes. Its k dips to 0.017 and τ spikes to −103.
   - On partial circuits, ΔX and M equal the true R0ᵀ(X(φ1) − X0) and R0ᵀR(φ1) to 1e-13. This checks the torsion sign
     and the column order.
   - A Z₃ curve without reflection symmetry: one period is a screw of angle 2π/3 with zero pitch. Its axis is the
     curve's symmetry axis (to 1e-12), and three repetitions close.
5. **Input precision.** Shifting A by 1e-9 (relative) makes the 3-period X31 circuit miss by about 1e-9.
   - With the default input precision this is a resolved MISMATCH, stable over refinement.
   - With `input_rel_err = 1e-8`, which covers the shift pointwise, the verdict is `returns`.
   - Under-resolved sampled input (24 samples per period) is flagged by `trig_interp(..).tail` and fails. With 256
     samples it closes.
6. **Gray zone** (`gray_zone.py`, `runs/gray_zone.{txt,json}`). X31 ρ = 1/5, three periods, with A shifted by δ
   and all data exact at 60 digits.

   | δ | float64 \|ΔX\|/L, verdict (pos/frame) | 40 digits \|ΔX\|/L, verdict |
   |---|---|---|
   | 0 | 2.0e-15, returns/returns | 2.4e-32, returns |
   | 1e-10 | 7.844e-11, MISMATCH | 7.84413e-11, MISMATCH |
   | 1e-12 | 7.844e-13, returns/undecided | 7.84413e-13, MISMATCH |
   | 1e-13 | 7.854e-14, returns/returns | 7.84413e-14, MISMATCH |

   - A float64 `returns` means the curve is closed to within 10 × budget (about 1.5e-12 here). It is never proof of
     exact closure.
   - The float64 values themselves are accurate to about 1e-16, so the budget is conservative by about 1000× on this
     input.
   - `closure_mp` separates a true near miss (the residual stays put as the precision rises) from closure (the
     residual falls with the precision).
7. **Linearization** (`closure_jacobian`, `jacobian_rank.py`, `runs/jacobian_rank.json`).
   - The formulas are δφ = ∫(δτT + δkB)ds and δX = ∫(δτT + δkB) × (X(L) − X(s))ds.
   - They agree with central differences to 3–9e-10. Ranks and image are as stated at the top.

## What this says about the structure (graded)

- **Exact (elementary group theory, written in the docstring).** For T-periodic data, closure of a circuit of n
  periods depends only on the conjugacy invariants (θ, h) of one period's screw. A failure on one period with a
  resolved pitch h ≠ 0 therefore excludes every longer circuit nL0.
  - Since the data have least period L0, a closed curve's length must be a multiple of L0. So "failure on one circuit
    leaves longer circuits open" is decided by the screw.
  - When h = 0 but θ/2π is irrational, the curve is bounded but never closes.
- **Exact (short proof), numerically confirmed.** Consider a closed curve with q ≥ 2 data periods, such as an
  N_fp-periodic axis. Under data perturbations with the same period, the linearization of its six closure conditions
  has rank at most 2.
  - *Proof.* Write the one-period motion as g(ε) = exp(εξ)g₀, where g₀ is a screw of angle 2πp/q ≠ 0 with zero pitch,
    so g₀^q = id. Then d/dε g(ε)^q · g₀^{-q} at ε = 0 is Σ_{j<q} Ad_{g₀^j} ξ. Because Ad_{g₀} has order q, this sum is
    q·P_fix ξ, where P_fix projects onto the Ad_{g₀}-fixed subspace of se(3).
  - For a rotation about a line ℓ by a nonzero angle, that subspace is 2-dimensional: the twist about ℓ and the slide
    along ℓ. This is exactly the image found numerically (4e-15).
  - The rank is exactly 2 when ξ covers these directions. On the X31 axes it does: the two nonzero singular values
    are 11.7–12.4 and 7.8–10.3.
  - For q = 1 (g₀ = id) the image is all of se(3), so closing within one data period has codimension 6.
  - The higher-order structure (codimension 2 for the set of closing data) follows from the screw reduction above.
- **Recommendation for searches.** Searches in (k, τ) (S6 §8.1 (c)) should impose `screw_residuals` for a chosen
  p/q, then confirm with `closure` on qL0. Imposing all six conditions at qL0 gives a Jacobian of rank 2 near a
  solution (rank-deficient Newton systems). Fixing p/q = 1/N_fp is the natural choice for field-period symmetry.

## What failed, and scope

- **No control failed in the final code.** Three failures during the work were mine and were fixed:
  - A wrong change of basis in the Bishop comparison (2.1 rad).
  - A test assumption that k_min > 0.05 on the generic curve; its true minimum is 0.017.
  - The 15-digit T in the mpmath run (the pitfall above).
- **Not decided by this test:**
  - Embedding. `sample_curve` gives points for a separate check.
  - The pressure equations and the existence of an equilibrium.
  - Data with k ≤ 0. These are flagged with a WARNING, because the Frenet frame is undefined there.
  - Nonsmooth inputs. The method assumes smooth data; jumps reduce the order.
- **No certificate.** All numbers are float64 or mpmath without interval enclosures, so nothing here is a rigorous
  bound on a mismatch.

## Unfinished runs, cluster

None. No cluster requests.

## Not pursued / next

- **A rigorous non-closure certificate.** Enclose (θ, h) for one period with Arb balls, as in X31's Taylor scheme,
  for analytic data. An enclosure of h that excludes 0 proves that no circuit of any length closes. This needs
  python-flint, which is installed for Python 3.12 only and could not be imported in this sandbox. Estimate: about
  3 h for Fourier-given data.
- **Search integration.** Use `screw_residuals` with `closure_jacobian` (projected onto the data basis) as the
  Newton system in S6 §8.1 (b)–(d). Report the pitch and θ − 2πp/q separately.
- **Embedding.** Use `sample_curve` plus a cell-distance check like X31's `embedding_arb.py`.

## Files

- **Library and example:** `closure.py` (library), `example.py` (usage, output in `runs/example.txt`).
- **Tests and runs:** `test_closure.py` (19 tests), `x31_axes.py`, `precision.py`, `gray_zone.py`,
  `jacobian_rank.py`, `projection_probe.py`, and `runs/*.txt|json`.
- **Runner:** `run.sh`. The sandbox hides `.venv/bin/python`, which links into `~/.local`, so `swarm/sw run` failed
  here. `run.sh` uses the same cores and caps with the system python3 3.14 plus the venv's pure-Python mpmath. Under
  the venv, all scripts also run as `swarm/sw run M178 <script>`.
