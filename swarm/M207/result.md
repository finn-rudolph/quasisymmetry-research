# M207 result · Taylor series of smooth data at a real center (field library, part 1)

**No GAP found in the sources.** The field library is proved with no `sorry`
(`lean-pressure/QS/Lib/TaylorField{Series,Laurent,Analytic,Real,Clock}.lean`). The test transfers the
mixed arc of 10 to formal series at every real center. **M204's open step `mixed_arc_S_const`, with its
exact statement, now follows from a single purely formal lemma, `formal_mixed_arc_S_const`, in `ℝ⟦X⟧`.**
No analyticity of the arc solution is needed. The reason is that `S' = 0` is a pointwise conclusion: it
can be read off the constant coefficient at each center. `lean-pressure/check.sh` passes on the last
commit. Forbidden-construct search: 0 hits. Axioms: standard, plus `sorryAx` only through
`formal_mixed_arc_S_const`. No frozen file and no file of another lane was edited. Nothing was ported
from (N): everything is written from Mathlib only.

## Per declaration

There is no frozen target in this lane. Status of what I built:

| Declaration(s) | Status |
|---|---|
| `TaylorField.taylorSeries` and all its lemmas: derivative, germ locality, `+ − ·`, constants, powers, reciprocal, division, `ℝ → ℂ`, conjugation, nonvanishing, nonconstancy | **proved** |
| Leibniz rule for Mathlib's `LaurentSeries.derivative` (`euler_mul`, `derivative_mul`), `derivative_ofPowerSeries`, constants `derivative_eq_zero_iff`, `derivative_inv/pow/one/C`, `laurentMap`, `laurentConj`, `realToLaurent` (injective, commutes with `D`, fixed by conjugation, preserves inverses), `taylorLaurent` | **proved** |
| `TaylorFieldAnalytic`: a formal identity at one center gives the identity on a connected arc for real-analytic data; Taylor series of polynomial expressions | **proved** |
| `TaylorFieldReal`: `sq_add_sq_eq_zero` in `ℝ⟦X⟧`; `exists_real_relation` (complex relation gives a real one) | **proved** |
| `TaylorFieldClock`: `u = exp(iκs)` gives `D U = iκ U`, `U ≠ 0` and `conj U = U⁻¹` in `ℂ⸨X⸩` | **proved** |
| `PeriodicMoment.IsMixedArcSystem` (generic), `.map` (transport), `.exists_h` (X156 §2 display (2)), `isMixedArcSystem_taylor`, `mixedArc_laurent`, `mixedArc_laurent_exists_h`, `mixed_arc_relation_of_formal` | **proved** |
| `PeriodicMoment.mixed_arc_S_const_of_formal` (= M204's `mixed_arc_S_const`, checked by `type_of%` in `QS/Tests/TaylorFieldTests.lean`) | proved except for `formal_mixed_arc_S_const` |
| `QS.PeriodicMomentRigidity.proof` | unchanged. It still uses M204's two lemmas, because I could not edit M204's file. See the proposal below. |

### The open lemma `PeriodicMoment.formal_mixed_arc_S_const` (`QS/Proofs/TaylorFieldMixedArc.lean`)

* **Statement.** Take `w x y m : ℝ⟦X⟧` with `IsMixedArcSystem (d⁄dX) E g λ C α β p₀ p₁ p₂ p₃ w x y m`.
  This is X156 (1) with `w' = 2wx`, `m' = 2y w⁻¹`, `x² + y² = E − w/4`, and the two rows written through
  `fS`, `fG`, `fT`. Assume `E > 0`, `w(0) > 0`, `x(0) ≠ 0`, `y(0) ≠ 0` and `(p₁,p₂,p₃) ≠ 0`. Then
  `d⁄dX (fS (d⁄dX) E x y) = 0`.
* **Source.** X156/rigidity §§2–4, graph 68049543, ACCEPTED (X156 REVIEW verdict 5).
* **Why it is open.** It is the whole differential-algebraic core: transcendence degree ≤ 2 (§2), the
  Puiseux analysis of independent `m, w` (§3), and holomorphy of `S` on the compact curve of `ℂ(ν, m, ν')`
  (§4). Mathlib has none of this, and neither has this project.
* **What a proof may use.** All of the following is proved and available.
  - `mixedArc_laurent` gives the images in the field `ℂ⸨X⸩`: they satisfy the same system for the
    ordinary derivative, and `W, X, Y, W', M'` are nonzero, so `w` and `m` are nonconstant.
  - `laurentConj_realToLaurent` says the data are fixed by conjugation.
  - `derivative_eq_zero_iff` says the constants of the derivative are exactly `ℂ`.
  - `realToLaurent_sq_add_sq_ne_zero` gives `r ≠ 0`. `mixedArc_laurent_exists_h` gives X156's scalar `h`
    with `S = rh + wy/2`, `S' = r h'` and `G = g − (h+λ)S`.
  - `exists_real_relation` passes from a complex relation in `m, w` to a real one.
  - Realness gives the positivity in §4: `1 + m_ν²` has real constant coefficient `≥ 1`, because
    `ν'(0) ≠ 0`.
  - The formal lemma loses nothing compared with the analytic germ field, except the germ's analyticity,
    which §§2–4 do not use.
* **How it is used.** `mixed_arc_S_const_of_formal` applies it at every `s₀` of the arc, through
  `isMixedArcSystem_taylor`. It then reads `S'(s₀)` as the constant coefficient
  (`eq_zero_of_taylorSeries_eq_zero`).
* **Truth.** The lemma is implied by the source's argument, which is formal throughout. Statement 10
  itself (no mixed arc) is ACCEPTED.

## What passes from local identities to a real arc (the question of the brief)

1. **Pointwise conclusions need nothing.** If a formal identity is proved at every center, the function
   vanishes on the arc (`eqOn_zero_of_forall_taylorSeries_eq_zero`). This is all that 10 needs.
2. **"One relation along the whole arc" needs real analyticity.** This is the form of M204's
   `mixed_arc_dependent`. `mixed_arc_relation_of_formal` proves the step exactly: with
   `AnalyticOnNhd ℝ m (Ioo a b)` and `AnalyticOnNhd ℝ w (Ioo a b)`, a formal relation `q(T m, T w) = 0` at
   one center gives `q(m(s), w(s)) = 0` on the arc. It uses Mathlib's analytic order and identity
   theorem through `taylorSeries_eq_zero_iff` and `eqOn_eval_of_formal`. The missing input is that
   solutions of the analytic ODE on the arc are real analytic (X156 §2, first paragraph). Mathlib has no
   analytic ODE theory, so this would be a substantial new library (majorants or Cauchy–Kovalevskaya
   for ODEs). **The formal route avoids it.**
3. Smooth data carry no information away from `s₀`: the Taylor map kills flat functions. Every formal
   argument must therefore end in a pointwise statement at its own center, as in 1.

## Route and departures from the plan

* **Following the plan.** I take Taylor coefficients over ℝ, embed them into `ℂ⸨X⸩ = ℂ((z))` with the
  ordinary formal derivative, and prove product, reciprocal for nonzero constant term, differentiation
  and conjugation. I use no fraction field of smooth germs.
* **Departure: the real step stays in `ℝ⟦X⟧`.** Real positivity and nonvanishing are stated in `ℝ⟦X⟧`
  (`constantCoeff`), and only then pushed to `ℂ⸨X⸩` by the injective ring map `realToLaurent`, which
  commutes with `D`. The open lemma is stated in `ℝ⟦X⟧`. That is the strongest formal form, and it
  keeps "real positivity" separate from "comparisons at complex places", as the plan asks.
* **Product rule.** It is proved by induction on the coefficient index from
  `coeff (n+1) T f = coeff n T f' / (n+1)`, with no Leibniz sums. The same induction gives `ofReal` and
  conjugation.
* **Derivative of Laurent series.** Mathlib has `LaurentSeries.derivative` but no product rule. I prove
  it through the Euler operator `z d/dz`, whose Leibniz rule is a direct sum over the antidiagonal.
* **No `Derivation` object.** `Derivation R R⸨X⸩ R⸨X⸩` cannot be built: Mathlib's
  `HahnSeries.instModule` and `Algebra.toModule` are not reducibly defeq. The `ℤ`-version hits the
  analogous `ℤ`-smul mismatch. The lemmas `derivative_mul`, `derivative_pow`, `derivative_inv` and
  `derivative_one` cover the use.
* **Generic system.** `IsMixedArcSystem D …` lives in any commutative ℝ-algebra with a map `D` and an
  inverse. `IsMixedArcSystem.map` transports it along any ring map commuting with `D`, the real
  constants and `w⁻¹`. The same predicate serves `ℝ⟦X⟧`, `ℂ⸨X⸩` and any later Puiseux field.

## Available objects in each branch (plan: "record which constants … are available")

* **10, mixed arc** (`mixedArc_laurent`, `mixedArc_laurent_exists_h`).
  - Real constants `E, g, λ, C, α, β, pᵢ` enter through `algebraMap ℝ`. The constants of `D` are `ℂ`.
  - `w, x, y, m` are real (conjugation-fixed) with `w, x, y, r, w', m'` nonzero. `h` exists.
  - Both rows are available as differentiated equations: `D(D S)` and `D T`.
* **19, clock branch** (`TaylorFieldClock`).
  - `U = T(exp(iκs))` satisfies `D U = iκU` and `U ≠ 0`. Conjugation fixes real data and sends `U` to
    `U⁻¹`.
  - X162/fields §1's "norm `p² + Y_c²` nonzero in the field" is `realToLaurent_sq_add_sq_ne_zero`.
  - Not done: oscillator amplitudes `A_± ξ^{±m}`, and the finite extension over `ℂ(k, ξ)`, which needs
    Mathlib's `Differential` extension to separable extensions. The latter needs a `Derivation`, which
    is blocked by the diamond above.

## Proposed changes

* **Rewire 10 (outside my files).** In `QS/Proofs/PeriodicMomentMixedArc.lean`, M204 could prove
  `mixed_arc_S_const := mixed_arc_S_const_of_formal …`, importing `QS.Proofs.TaylorFieldMixedArc`. The
  identical type is checked in `QS/Tests/TaylorFieldTests.lean`. Then 10 depends on one formal lemma
  instead of two analytic ones, and M204's `mixed_arc_dependent` and `mixed_arc_S_const_of_dependent`
  can be retired.
* **Frozen statements.** No change proposed.

## What I noticed

* The analyticity remark in M204's docstring ("analyticity on the arc spreads a germ relation over the
  whole arc") names a real dependency of their split: real analyticity of ODE solutions is not in
  Mathlib. The formal route removes it.
* In `mixed_arc_S_const`, the hypothesis `a < b` is unused. `x ≠ 0, y ≠ 0` are needed only at the
  center.
* **Mathlib gaps worth upstreaming.**
  - The Leibniz rule for `LaurentSeries.derivative`.
  - A `CharZero (LaurentSeries K)` instance (absent). `NeZero (2 : ℂ⸨X⸩)` fails for the same reason.
  - Two non-reducibly-defeq instances of `Algebra ℝ ℂ⸨X⸩`; `HahnSeries.powerSeriesAlgebra` is the one
    found.
* **Reusable tactic pattern.**
  `simp (disch := first | assumption | fun_prop (disch := assumption)) only [taylorSeries_add, …]`
  computes the Taylor series of a whole smooth expression. That is how both rows of 10 transfer, in a
  few lines.
* `IsMixedArcSystem.exists_h` holds in any characteristic-zero field with a derivation. It uses only
  `w' = 2wx` and the energy relation.

## Files

`lean-pressure/QS/Lib/TaylorFieldSeries.lean`, `TaylorFieldLaurent.lean`, `TaylorFieldAnalytic.lean`,
`TaylorFieldReal.lean`, `TaylorFieldClock.lean`; `lean-pressure/QS/Proofs/TaylorFieldMixedArc.lean`;
`lean-pressure/QS/Tests/TaylorFieldTests.lean`. Notes: `swarm/M207/NOTES.md`.

## Reproduce

```sh
swarm/sw lean-pressure M207 check.sh    # exit 0, PASS
swarm/sw lean-pressure M207 lake build QS.Tests.TaylorFieldTests
```
