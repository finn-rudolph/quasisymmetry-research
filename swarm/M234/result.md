# M234 result: `exists_puiseux_coef` (statement 10, PeriodicMomentRigidity)

**GAP: none.**

## Statement

[`QS.MomentField.exists_puiseux_coef`](../../lean-pressure/QS/Lib/MomentFieldDependenceSeries.lean#L226)
is **proved**, with no `sorry` anywhere below it. The statement is unchanged: it has the corrected
hypothesis `z ≠ 0` and the given place, and the full conclusion is proved. `#print axioms` reports
only `propext`, `Classical.choice` and `Quot.sound`.

The proof is `CoefSeries.puiseux_coef_unfolded` plus repackaging of `IsSeriesCoef`. Because of
this, the check now lists `QS.PeriodicMomentRigidity.proof` and `QS.PeriodicMomentRigidity_witness.proof`
as **proved**. Per M227's report, this lemma was the only open input of
`IsMixedArcState.false_of_place_mw`.

There are no named `sorry` lemmas. The Hensel step `exists_unramified_root` was one at commit
`3ba781f`. Commit `158c380` proves it.

Check on commit `158c380`: **PASS**, exit 0.
- Command: `swarm/sw lean-pressure M234 check.sh`, in a 4096 MB scope.
- Register: 173 rows, 131 frozen, 613 project files.
- Forbidden constructs: 0 hits.
- Build: exit 0. 55 declarations use `sorry`, none of them in `MomentFieldCoef*` or
  `MomentFieldDependenceSeries`.
- Axioms: 10683 declarations, only the allowed axioms.
- Notes: the five "state review, but no file" notes predate M234.

## Files

New modules, all in `QS/Lib`. None needs a register row.
- [`MomentFieldCoefSeries`](../../lean-pressure/QS/Lib/MomentFieldCoefSeries.lean): Puiseux
  coefficients defined by approximation, with their laws.
- [`MomentFieldCoefAssemble`](../../lean-pressure/QS/Lib/MomentFieldCoefAssemble.lean): pull-back
  from `Ω` to `F`, and `puiseux_coef_of_data`.
- [`MomentFieldCoefData`](../../lean-pressure/QS/Lib/MomentFieldCoefData.lean): the data in
  `Ω = AlgebraicClosure K`, `δ` on `k̄`, smallness of `k̄`, and `puiseux_coef_unfolded`.
- [`MomentFieldCoefHensel`](../../lean-pressure/QS/Lib/MomentFieldCoefHensel.lean): the primitive
  element, Newton's iteration and `exists_unramified_root`.

Edited: `MomentFieldDependenceSeries`. Only the proof of `exists_puiseux_coef`, one import, and the
docstrings changed; the docstrings no longer say "open" and now describe the formal route. No frozen
module and no other lane's file was touched.

## Route (where it departs from the source)

X156 §3 and M227's outline go through the completion `k_v((π))` and an embedding into `k̄((t))`.
They identify derivations by uniqueness over a separable extension. The formal route uses **no
completion and no series ring**. Notation: `k = ℝ(i, r)`, and `k̄` is the set of elements of `Ω`
algebraic over `k`.

1. **Setting.** Work in `Ω = AlgebraicClosure K`, with `ord` extended by M218's
   `exists_isOrder_extend_general`.
2. **Unramified root** (`exists_unramified_root`). There are `e ≥ 1` and `t` with `tᵉ z = 1` such
   that every nonzero element of `E = k̄(t, F)` has order in `(1/e) ℤ`. Proof:
   - A primitive element `h₀` gives `F ⊆ E₀ = k̄(z, h₀)`.
   - M222's `exists_uniformizer_core` gives `π ∈ E₀` with `ord π = 1/e`.
   - `v = t/π` is a unit with `vᵉ = u ∈ E₀`. Its residue `c ∈ k̄` comes from M222's
     `exists_residue_core`, applied on `k̄(z, h₁) ∋ h₀, t`.
   - Newton's iteration `a ↦ a - (aᵉ - u)/(e cᵉ⁻¹)` runs in `E₀`, using `ord e = 0` because
     `e ∈ ℝ ⊆ k`. It approximates `v` to every order.
   - So each `p(v)` with `p ∈ E₀[X]` has the order of some `p(a) ∈ E₀`, and `E ⊆ E₀(v)`.
3. **Coefficients** (`MomentFieldCoefSeries`). `coef q f ∈ k̄` is the coefficient of `t^{eq}`. It is
   the `c` such that `f - P - c tʲ` has order `≥ (j+1)/e`, where `P` is a Laurent polynomial in `t`
   over `k̄` with exponents `< j`.
   - The coefficient is unique in `Ω`.
   - It exists on `E` because the residues of `E` lie in `k̄` (M222, for the scaled order `e · ord`)
     and its orders lie in `(1/e) ℤ`.
   - All five `IsSeriesCoef` laws follow from this definition.
   - `κ = Shrink.{0} k̄`; `k̄` is small by a cardinality bound.
4. **Derivations.**
   - `δ` extends `d/dr` (`i ↦ 0`, `r ↦ 1`) from `k` to `k̄` by the minimal-polynomial formula
     (`exists_derivOn_algClosure`). No choice of an extension is needed.
   - On `E`, M222's extension lemmas give `D_r` (`δ` on `k̄`, `t ↦ 0`) and `θ` (`k̄ ↦ 0`,
     `t ↦ -t/e`).
   - `∂_r = D_r` and `∂_z = θ/z` are pulled back to `F`.
   - The chain rule follows from M222's uniqueness lemmas.
   - The bounds "does not lower orders" come from M222's `ordGe_derivOn_core`. It is applied to one
     element at a time, so no global primitive element is needed.

**Leading versus higher coefficients.** Some identities concern only leading coefficients:
`lead`, `low`, `mul` at lower bounds, `coef (-1) z = 1` and `const`. The termwise law
`coef q (∂_r f) = δ (coef q f)` is proved for **every** `q`, so it covers arbitrary higher
coefficients too (`IsCoefAt.deriv`, `coefQ_deriv`). The reason: `D_r` maps a Laurent approximation of
`f` to one of `D_r f` with each coefficient differentiated, since it kills `t`, preserves `k̄` and
does not lower orders.

## Proposed changes to frozen statements

None.

## Noticed

- **Possible simplifications for the caller.** At
  [`MomentFieldDependenceState.lean:628`](../../lean-pressure/QS/Proofs/MomentFieldDependenceState.lean#L628):
  - The caller discards the conjunct `δ (coef 0 r) = 1`, so it could be removed from
    `exists_puiseux_coef`.
  - The caller uses `hdr` only at lower bounds of the order. It uses `hdr` through
    `ordGe_of_coef_termwise` and at line 721. So
    `∀ q f, OrdGe ord f q → coef q (dr f) = δ (coef q f)` would suffice, after a matching change to
    `ordGe_of_coef_termwise`.
  - Both changes are unnecessary, since the stronger form is proved.
- **Every hypothesis is used.**
  - `hfg`: through the primitive element, it gives one ramification index `e`.
  - `hI`: `r` is transcendental over `ℝ(i)`, which `D_r` needs.
  - `hr`, `halg`, `hk`, `hz`, `hz0`: used directly.
- **Lemmas worth reusing.**
  - `exists_unramified_root`: a Newton–Puiseux ramification statement in an algebraically closed
    field.
  - `newton_iter`, `ordGe_root_sub`, `exists_ord_eq_aeval`: Hensel-type steps without completions.
  - `exists_primitive`: the primitive element theorem for intermediate fields over ℝ.
  - The `IsCoefAt` / `coefQ_*` calculus: Puiseux coefficients without a series type.
  - Also `exists_derivOn_algClosure`, `small_algClosure`, `isAlgebraic_map`, `isAlgebraic_of_map`
    and `isDerivOn_pullback`.
- **Toolchain.** `if_pos`, `dif_pos` and `ite_cond_eq_true` are deprecated. Use
  `ite_eq_left_of_eq_true`, `ite_eq_right_of_eq_false` and `dite_eq_left_of_eq_true`.
- **Remaining warnings.** In `MomentFieldCoefSeries` there are only unused-section-variable linter
  warnings, e.g. for `coefQ_zero`. They are harmless; I kept them so that call sites stay stable.
