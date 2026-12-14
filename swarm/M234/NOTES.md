STATUS 16:02 | now: done (result.md written) | since last: exists_unramified_root proved, commit 158c380; exists_puiseux_coef has no sorry; check.sh PASS on 158c380 (PeriodicMomentRigidity.proof listed proved) | next: none

# M234 notes

Target: `QS.MomentField.exists_puiseux_coef` (`lean-pressure/QS/Lib/MomentFieldDependenceSeries.lean`).
Run Lean with `swarm/sw lean-pressure M234 ...` (absolute path; no cores file in swarm/.state).

## Route (departs from the M227 outline: no completion, no Laurent series type)

Work in `Ω = AlgebraicClosure K` with an extension of `ord` (M218 `exists_isOrder_extend_general`).
`kb = algClosure k` (M222), `k = ℝ(i, r)`.

1. `MomentFieldCoefSeries` (abstract): field `Ω`, order `ord`, coefficient field `C` (ord trivial),
   `t` with `ord t = σ > 0`. `IsCoefAt g j c`: `c ∈ C` and `g - P - c t^j` has order `≥ (j+1)σ` for some
   `P ∈ span_C {t^i | i < j}`. Uniqueness of `c` in `Ω` (no field `E` needed). Existence for elements
   with approximations (from value group `σℤ` and residue field `C`). Laws: add, mul at lower bounds,
   lead, low, const, and a derivation `D` with `D C ⊆ C`, `D t = 0`, not lowering orders acts termwise
   on every coefficient (the full `∀ q` statement, not only leading ones).
2. Coordinate derivations `∂_r, ∂_z` of `F`, chain rule, `∂_z` bound (M222 `ordGe_derivOn_core`
   element by element, with the scaled order `e · ord`).
3. Puiseux input `exists_unramified_root` (`MomentFieldCoefHensel`, proved 15:40): for some `e`, `t`
   with `t^e z = 1`, all orders on `kb(t, S)` lie in `(1/e)ℤ`. Proof: primitive element `h₀` with
   `S ⊆ E₀ = kb(z, h₀)`; M222 `exists_uniformizer_core` gives `π`, `ord π = 1/e`; `v = t/π` unit with
   `v^e = u ∈ E₀`; residue `c ∈ kb` of `v` by M222 `exists_residue_core` on `kb(z, h₁) ∋ h₀, t`;
   Newton `a ↦ a - (a^e - u)/(e c^{e-1})` in `E₀` approximates `v` to every order; each `p(v)`,
   `p ∈ E₀[X]`, then has the order of an element of `E₀`; `kb(t, S) ⊆ E₀(v)`.
4. `κ = Shrink.{0} kb` with transported structure (`Shrink.algEquiv`); smallness by cardinality.

## Log

- 15:26 commit 3ba781f: all but `exists_unramified_root`.
- 15:40 `exists_unramified_root` proved; consumer `QS.Proofs.MomentFieldDependenceState` builds.
- 15:55 commit 158c380 (Hensel module, docstrings, deprecated lemma names); check.sh PASS on it
  (173 rows, 0 forbidden hits, 55 sorry declarations none in M234 files, axioms allowed only).
- 16:02 result.md written.
