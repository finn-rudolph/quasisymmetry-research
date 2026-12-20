# M307 result · C flat-frontier estimates

No GAP.

## Statement

- `QS.FlatFrontierEstimates` (C), `QS.FlatFrontierEstimates.proof` in
  `lean-pressure/QS/Proofs/FlatFrontierEstimates.lean`: **proved**. It has no named `sorry` lemma of its own.
  - The only open obligation is **inherited**: `QS.TranslationDefect.proof` (B4.1d, lane M303).
  - It enters only through the σ and h items of C.3, as the B4.5 route prescribes. These are
    `sigma_bound_of_valid` and `source_bound_of_valid`, which use its formulas for σ and h.
  - There are **no new** obligations. All eight conjuncts are built from parts that are axiom-clean apart from that
    one input.

## Checks (lean-pressure/README "Proof checks")

Revision: last code commit `bfacde5` on branch M307. The result commit only adds notes.

**Build.** `swarm/sw lean-pressure M307 lake build QS.Proofs.FlatFrontierEstimates` (cached):
- Result: `Build completed successfully (6319 jobs)`.
- The only `sorry` warning is `QS/Proofs/TranslationDefect.lean:5:15`, which is inherited.
- Each part module was also built as its own target.

**Axioms.** `#print axioms`, via `swarm/sw lean-pressure M307 lake lean scratch/M307.lean` (scratch file, gitignored).

These roots depend only on `[propext, Classical.choice, Quot.sound]`:

| root | part |
|---|---|
| `departure_flat_of_valid` | C.1 |
| `departure_bound_of_valid` | C.2 |
| `mean_bound_of_valid` | C.3, Ψ − ψ |
| `star_bound_of_valid` | C.3, B − B_* |
| `rotatingMean_bound_of_valid` | C.5 |
| `closureRules_of` | C.4, all six rules |
| `smoothSubstitution_of_valid` | rule 3 |
| `modes_of_bound` | rule 4 |
| `displacedEvaluation_of_valid` | rule 6 |

These roots also depend on `sorryAx`, through `QS.TranslationDefect.proof` only:
- `sigma_bound_of_valid` (C.3, σ)
- `source_bound_of_valid` (C.3, h)
- `QS.FlatFrontierEstimates.proof`

**Forbidden list.**
- My files have no `sorry`, `native_decide`, axioms, local instances or `import Mathlib`.
- Every file is a `module`.
- Nothing imports `QS.Proofs.AngularRigidity`.

## Modules (new, `lean-pressure/QS/Proofs/`)

| module | content |
|---|---|
| `FlatFrontierEstimates` | assembly; `F_small`, `closureRules_of` |
| `FlatFrontierEstimatesRules` | rules 1, 2, 5 and the mode rules (generic: only `0 ≤ F`, `F` small) |
| `FlatFrontierEstimatesChart` | chart facts, periodic bounds, pointwise Faà di Bruno, C.1 |
| `FlatFrontierEstimatesInterpolate` | C.2; interpolation for one signal (`bound_one_of_order`) and for uniform families (`bound_of_family`) |
| `FlatFrontierEstimatesPhysical` | C.3 σ and h; physical derivatives through the inverse chart |
| `FlatFrontierEstimatesMean` | C.3 Ψ − ψ; derivatives of parametric integrals |
| `FlatFrontierEstimatesStar` | C.3 B − B_* |
| `FlatFrontierEstimatesRotating` | C.5 |
| `FlatFrontierEstimatesSubstitution` | rule 3 |
| `FlatFrontierEstimatesModes` | rule 4 |
| `FlatFrontierEstimatesDisplaced` | rule 6 |

## Route departures from M280 proofs/B4.5 §§1–3

- **C.2.** Interpolation by bootstrap instead of the I1–I3 grids.
  - A smooth signal has bounded derivatives of every order on the strip.
  - Its order-zero size is `O(F^{1-γ})`.
  - The usual interpolation inequality on short strips then gives every derivative at `O(F^{1-γ'})`.
  - For a family the same argument runs uniformly (`FBound`, `FGood`, `bound_of_family`).
- **C.3, B − B_*.** No rule 3.
  - `B = |Z|⁻² (Z × ∇Ψ + A(Ψ) Z)`.
  - The pointwise estimate uses a Lipschitz constant of `A` on the compact image `Ψ(core)`, which is an interval.
  - It also uses `|∇Ψ − ∇ψ| ≤ C F^{1-γ}`.
  - Interpolation then finishes the item.
- **Rule 3.** Proved by family interpolation:
  - Faà di Bruno bounds every derivative of `Ξ(y, f(y))` uniformly.
  - Mean values in `u` give the order-zero sizes `|f|` and `|f|²`.
  - This needs a valid collar (rapid `F`, from C.1), which `C` provides.
- **Rule 4.** Integration by parts `a` times in the periodic azimuth:
  - It gives `|n|^a |f̂_n| = |(∂_φ^a f)^_n|`.
  - `∂_φ^a f` is in the same class by rule 2.
  - All derivatives in `(r, m)` pass under the integral over `[0, 1]`.
  - The edge `r = 0` needs care, because `ContDiffAt ∞` at each edge point does not give one `C^∞` neighbourhood:
    - smoothness there goes by finite orders, the tube lemma and a finite-order tube version of the parametric
      integral lemma;
    - the bounds pass to the edge by continuity from `r > 0`.
  - Generic: no condition on `F`, and it holds for every real class exponent `k`.
- **Rule 6.** Uses `|f(χ+Δ) − f(χ)| ≤ (|Df(χ)| + C|Δ|)|Δ|`.
  - `|Df(χ)| = O(F^{b/2})` comes from the chart derivative and the bounded inverse differential of the chart.
  - The displaced points stay in `W` by a `cthickening` margin around the compact core.
  - Faà di Bruno gives the uniform derivative bounds, and family interpolation gives `𝔔`.
- **C.5.** The second-order step uses a Lipschitz constant of `Dv` on a compact thickening instead of `sup |D²v|`.
  The Lean reason: nested operator norms of `fderiv` meet non-exposed instances.
- **C.1.** Follows the source, using `PropagateFlat.matchesRotationToAllOrders_of_below` and periodic strip bounds.

## Proposed changes to frozen statements

None.

## Observations

**Unneeded hypotheses and stronger conclusions.**
- The flux-jets hypothesis of `C` is not used. Every part uses only `FlatCollar.Valid`.
- Rules 1, 2, 4 and 5 and the mode rules hold for every flat collar without `Valid`. They need at most `0 ≤ F` and
  `F` small on short slabs; rule 4 needs no condition on `F` at all.
- Rules 3 and 6 use `Valid`: rapid `F`, and compactness and invertibility of the chart.

**Lemmas worth reusing.**
- `bound_one_of_order` and `bound_of_family` (Interpolate): interpolation for one signal and for uniform families.
- `fin_uniform` (Substitution): uniform constants over a finite index type.
- `periodic_bound` and `chart_bound` (Chart): derivative bounds for periodic smooth functions on a strip.
- `norm_iteratedFDeriv_comp_le_at` (Chart) and `norm_iteratedFDeriv_comp_le_at'` (Substitution): pointwise Faà di
  Bruno.
- `orbit_comparison` (Rotating): exit-time Grönwall on a compact set.
- `mean_smooth` and `mean_mem_orbit` (Star).
- `contDiffOn_paramIntegral_on` (Modes): finite order, smoothness only on a tube `U × v` with `[0, 1] ⊆ v`.
  It would fit in `QS.Lib.ParametricIntegral`.

**Lean pitfalls.**
- `φ` is notation for `Nat.totient` under `open scoped Nat`, so it cannot be a binder name in such files.
- Hand-written nested operator norms of `fderiv` do not unify with the norms Mathlib produces. Use the
  `iteratedFDeriv` norms (`norm_iteratedFDeriv_one`, `norm_iteratedFDeriv_fderiv`) or Lipschitz constants.
