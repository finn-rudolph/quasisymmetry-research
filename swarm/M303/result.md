# M303 result: B4.1a–d

No GAP. All four statements are proved with no named `sorry` lemmas, new or inherited.

## Checks (lean-pressure README, "Proof checks")

- Revision: `46cee9a` on branch `M303` (last code commit; this report is committed on top).
- Cached `swarm/sw lean-pressure M303 lake build` of `QS.Proofs.FamilyTranslation`,
  `QS.Proofs.RotationIsTranslation`, `QS.Proofs.SymmetryOfMatch`, `QS.Proofs.TranslationDefect`, plus
  their new helpers `QS.Proofs.FamilyTranslationBasic`, `QS.Proofs.TranslationDefectCalc` and
  `QS.Proofs.RotationIsTranslationLeaf`: success, no warnings in these files.
- `#print axioms` (`scratch/M303.lean`, not committed) for all four `.proof`s:
  `[propext, Classical.choice, Quot.sound]`. There is no `sorryAx`, so no inherited obligations either.
- Rule scan of the seven files: no `sorry`, `axiom`, `native_decide`, `#exit`, `import Mathlib`,
  notation, macros, local instances or `maxHeartbeats`. Every file starts with `module`. No file
  imports `QS.Proofs.AngularRigidity`, and no frozen file is changed.
- `check.sh` was not run, as the README says. The orchestrator runs it on the combined batch.

## Per statement

| statement | result | files |
|---|---|---|
| `QS.FamilyTranslation` (B4.1a) | proved | `FamilyTranslationBasic.lean`, `FamilyTranslation.lean` |
| `QS.RotationIsTranslation` (B4.1b) | proved | `RotationIsTranslationLeaf.lean`, `RotationIsTranslation.lean` |
| `QS.SymmetryOfMatch` (B4.1c) | proved | `SymmetryOfMatch.lean` (uses `FamilyTranslationBasic`) |
| `QS.TranslationDefect` (B4.1d) | proved | `TranslationDefectCalc.lean`, `TranslationDefect.lean` |

## Departures from the source (M280 `proofs/B4.1.md`)

- **B4.1a.** The properties (Steps 4–5) are proved for every translation, not only the constructed
  one. The orbit clause fixes `Z` on `V` as the frame field `Z = W(A(s), a(s))`, with
  `A = b(N, M)` and `a = c(N, M)` (`Translation.gen_eq`). The lemmas `fderiv_chart`, `field_inv` and
  `det_eq` are restated from lane M202's `RegularActionCalc`. Its `Setting` needs a primitive phase,
  which B4.1 does not have. Smoothness of the constructed action is M196's
  `JointBoozer.contDiffOn_orbit`. Freeness is Bezout (`RegularAction.sameAngle_pair_iff`).
- **B4.1b.**
  - *Chart step.* Steps 2–4 (the lifted flow on ℝ²) are replaced by M196's frame uniqueness
    `eq_of_frame`. `T_v ∘ X_t` has the same constant Boozer coframe as `X_t`, since
    `Q_v W(β, γ) = W(β, γ) ∘ T_v` (`frameField_rot`). So `T_v X_t(u) = X_t(u + d)` (`rot_chart`).
  - *Step 5.* A smooth local lift of `v ↦ T_v(X_t 0)` comes from the local inverse of
    `(t, u) ↦ X_t u` (`LevelMap.exists_local_inverse`). It gives `R(X_t u) = DX_t(u) κ_t` with one
    `κ_t` per leaf (`rot_local`).
  - *Continuity.* The vector `κ_t` is written explicitly by Cramer's rule with the chart rows and
    the two Boozer values of `R` at `X_t 0` (`rotVec`). That makes continuity in `t` immediate.
  - *Integrality and constancy (Step 6).* ODE uniqueness for `x' = R(x)` and `T_{2π} = id` make
    `κ_t` integral. A continuous integer-valued function on the interval is constant
    (`eq_of_int_valued`).
  - *Primitivity.* If `g = gcd(M, N) > 1`, the rotation through `2π/g` would fix `X_{t₀}(0)`, which
    is off the axis.
  - *Off the axis.* No point of `V` lies on the axis, and this needs no extra hypothesis
    (`rotationField_ne_zero`). On the axis, `T_π` would fix both `B` and `∇s`, making both parallel
    to `e`, which contradicts `B ⊥ ∇s` with `B ≠ 0` and `∇s ≠ 0`.
- **B4.1c.** This follows the source. Uniqueness for the linear ODE on the invariant set
  `V_E = {x ∈ V | s x ∈ E}`, as in lane M235's `PropagateFlow`. Then `DΦ_v = Q_v` with
  `DΦ_v Y = Y ∘ Φ_v` for `Y = B/F` and `|Q_v y| = |y|` give `F ∘ T_v = F` and `B ∘ T_v = Q_v B`.
- **B4.1d.**
  - *Divergence.* `div Z = -σ` comes from the explicit `Z = F⁻¹(A(s) B + a(s) ∇s × B)`, using
    `div B = 0` and `∇s · curl B = 0`, not from the derivative of `det DΦ_v`.
  - *λ.* λ is explicit: `λ = A'(s) + A(s) P'(s)/F + λ_J a(s)`, with `p = P ∘ s`. It comes from
    03's Cartan formula `lieMagneticForm_eq_cartan`.
  - *Transport.* `Bλ = -σ P'(s)` follows from 03's `IsEquilibrium.fderiv_parallelCurrentCoeff`.
  - No differential forms and no commutator of Lie derivatives are needed.
  - *Means.* Integrals of `∂_v log F(Φ_v x)` and of 03's `hasDerivAt_pullback_form` over one period.

## Proposed changes to frozen statements

None.

## Noticed

- In B4.1b only part of `IsRegularBand` is used: the label (open, connected, nonempty interval;
  smooth regular label; `B ⊥ ∇s`; compact leaves) and the smoothness and non-vanishing of `B`. Force
  balance, pressure and connectedness of the leaves are not used.
- In B4.1a the generator of any translation of the family is determined on `V` by `(X, N, M)`
  (`gen_eq`). So `Z` is unique, and `Φ` is unique on `V` by the orbit clause.
- Lemmas worth reusing (public unless marked):
  - `QS.RotTrans.rot_chart`: any rotation symmetry acts by a translation in every joint chart of
    every leaf.
  - `QS.RotTrans.rot_local`, `QS.RotTrans.rotationField_ne_zero`, `QS.RotTrans.frameField_rot`,
    `QS.RotTrans.gradient_rot`.
  - `QS.Translation.gen_eq`, `field_inv`, `det_eq`.
  - From `TranslationDefectCalc`: `sigma_eq` (`σ = ZF/F`), `lieBracket_eq` (`[Z, B] = σB`),
    `divergence_eq` (`div Z = -σ`).
  - `coprime_of_period` (a private lemma in `RotationIsTranslation.lean`): a pair whose common
    periods are exactly `2πℤ` is primitive.
- M196's `eq_of_frame` (uniqueness for maps with one constant coframe) replaces lifted-flow
  arguments cleanly wherever a map preserves the frame field.
