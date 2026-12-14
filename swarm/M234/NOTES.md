STATUS 15:26 | now: proving the named lemma exists_unramified_root (Hensel) | since last: exists_puiseux_coef proved except for exists_unramified_root (commit 3ba781f); modules MomentFieldCoefSeries/Assemble/Data | next: Hensel step, check.sh, result.md

# M234 notes

Target: `QS.MomentField.exists_puiseux_coef` (`lean-pressure/QS/Lib/MomentFieldDependenceSeries.lean`).
Run Lean with `SW_CORES=0-1 SW_MEM_GB=4 swarm/sw lean-pressure M234 ...` (no cores file in swarm/.state).

## Route (departs from the M227 outline: no completion, no Laurent series type)

Work in `Ω = AlgebraicClosure K` with an extension of `ord` (M218 `exists_isOrder_extend_general`).
`kb = algClosure k` (M222), `k = ℝ(i, r)`.

1. `MomentFieldCoefSeries` (abstract): field `Ω`, order `ord`, coefficient field `C` (ord trivial),
   `t` with `ord t = σ > 0`. `IsCoefAt g j c`: `c ∈ C` and `g - P - c t^j` has order `≥ (j+1)σ` for some
   `P ∈ span_C {t^i | i < j}`. Uniqueness of `c` in `Ω` (no field `E` needed). Existence for elements
   with approximations (from value group `σℤ` and residue field `C`). Laws: add, mul at lower bounds,
   lead, low, const, and a derivation `D` with `D C ⊆ C`, `D t = 0`, not lowering orders acts termwise
   on every coefficient (the full `∀ q` statement, not only leading ones).
2. Coordinate derivations `∂_r, ∂_z` of `F`, chain rule, `∂_z` bound (M222 `ordGe_derivOn_of_isAlgebraic`
   with `θ = z ∂_z`, `μ = 1`).
3. Puiseux input (named lemma if not finished): for `E = kb(t⁻¹, h)` with `t^e z = 1`, all orders lie in
   `(1/e)ℤ` (Hensel for `e`-th roots of units); the residue field is `kb` by M222 `exists_residue_core`
   applied to `e · ord` and `t⁻¹`.
4. `κ = Shrink.{0} kb'` with transported structure (`Shrink.algEquiv`).
