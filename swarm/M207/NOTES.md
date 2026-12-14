STATUS 10:27 | now: done; result.md written | since last: analytic bridge, realness, clock, X156 §2 (2) in any differential field; final check.sh PASS on 4b46f2d | next: none (open: formal_mixed_arc_S_const)

# M207 notes · Taylor series of smooth data (field library, part 1)

## Files (lean-pressure/)
| File | Content |
|---|---|
| `QS/Lib/TaylorFieldSeries.lean` | `taylorSeries f s₀ : 𝕜⟦X⟧` (𝕜 RCLike), coefficients `f⁽ⁿ⁾(s₀)/n!`; `taylorSeries_deriv` (no hypothesis); germ locality; add/sub/neg/const/const_mul/div_const/mul/pow/inv/div under `ContDiffAt ℝ ∞`; `taylorSeries_ofReal`, `taylorSeries_conj`; nonvanishing and nonconstancy from values at `s₀` |
| `QS/Lib/TaylorFieldLaurent.lean` | Euler operator; Leibniz rule for Mathlib's `LaurentSeries.derivative` (Mathlib has none); `derivative_ofPowerSeries`; constants are `C c` (`derivative_eq_zero_iff`); `derivative_inv`, `derivative_pow`; `laurentMap`, `laurentConj`; `realToLaurent : ℝ⟦X⟧ →+* ℂ⸨X⸩` (injective, commutes with D, conj-fixed, inverses); `taylorLaurent` |
| `QS/Proofs/TaylorFieldMixedArc.lean` | generic `IsMixedArcSystem D …` in an ℝ-algebra; transport `IsMixedArcSystem.map`; `isMixedArcSystem_taylor` (ℝ⟦X⟧ at each center); `mixedArc_laurent` (ℂ⸨X⸩ + nonvanishing); open `formal_mixed_arc_S_const`; `mixed_arc_S_const_of_formal` = M204's `mixed_arc_S_const` |
| `QS/Lib/TaylorFieldAnalytic.lean` | formal identity → arc: pointwise (every center) or analytic (one center, identity theorem); Taylor of polynomial expressions |
| `QS/Lib/TaylorFieldReal.lean` | `sq_add_sq_eq_zero` in ℝ⟦X⟧; `exists_real_relation` (complex → real relation) |
| `QS/Lib/TaylorFieldClock.lean` | `exp(iκs)`: `D U = iκU`, `U ≠ 0`, `conj U = U⁻¹` |
| `QS/Tests/TaylorFieldTests.lean` | `type_of%` check that the formal route proves M204's exact statement; Taylor of `id`, `exp` |

## Key observation
M204's open step needs only `S' = 0` on the arc, a pointwise conclusion. At each center `s₀` the Taylor
series satisfy the formal system, so a purely formal lemma (`d⁄dX S = 0` in ℝ⟦X⟧) gives `S'(s₀) = 0`
via the constant coefficient. No analyticity of the arc solution, no "germ relation spreads over the arc".
Analyticity is needed only for M204's intermediate form (one polynomial `q` for the whole arc).

## Pitfalls met
- `Derivation R R⸨X⸩ R⸨X⸩` fails: Mathlib's `HahnSeries.instModule` vs `Algebra.toModule` not reducibly defeq;
  also two `Algebra ℝ ℂ⸨X⸩` instances (`HahnSeries.powerSeriesAlgebra` is chosen; use `algebraMap_apply'`).
- `(deriv f s : ℂ)` elaborates `deriv` at type ℂ; write `((deriv f s : ℝ) : ℂ)`.
- `simp (disch := first | assumption | fun_prop (disch := assumption)) only [taylorSeries_*]` computes
  Taylor series of whole expressions.
