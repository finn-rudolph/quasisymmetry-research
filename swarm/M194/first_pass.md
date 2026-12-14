# M194 result: `QS.AngularDefect` (companion 03)

GAP: none.

## Status

| Statement | Status | Axioms (`#print axioms QS.AngularDefect.proof`) |
|---|---|---|
| `QS.AngularDefect` | **proved**, no named `sorry` lemmas | `propext`, `Classical.choice`, `Quot.sound` |

- Proof: `QS.AngularDefect.proof` in `lean-pressure/QS/Proofs/AngularDefect.lean`.
- Both conjuncts are proved exactly as frozen:
  - the band part (`HasRegularDefect` on a regular band, with zero phase speed allowed) is `regularDefect_of_band`;
  - the solid part (`HasAngularIdentities` on U, and `h = r_h = 0` on the axis) is `angularIdentities_of_filling` and `vanish_on_axis`.
- Zero phase speed is covered: `zero_speed_of_band` handles leaves with `a(s) = 0`, using the two-strength
  hypothesis of `HasAngularLeaves` only there.
- `swarm/sw lean-pressure M194 check.sh` passes: 44 rows, 24 frozen, 93 project files, 0 forbidden hits,
  1456 declarations checked, `QS.AngularDefect.proof frozen proved`, PASS.
- `--comparator` cannot run: `lean-pressure/` has no `comparator.json` (for ORCH).
- No frozen file was edited. `lean/` is untouched.

## Files

All new, except the stub `QS/Proofs/AngularDefect.lean`. The calculus was written fresh from the frozen `Space`
definitions and Mathlib; nothing was ported, and the vacuum `lean/QS/Lib/GradientCross.lean` was not used.

| File | Content |
|---|---|
| `QS/Lib/Vector3.lean` | E3 components of `cross`/`curl`/`divergence`, triple products, `cross_cross_eq`, curl as antisymmetric part of `fderiv`, `divergence_add/smul/cross/congr`, `curl_gradient_eq_zero`, `divergence_curl_eq_zero`, regularity of `curl`/`gradient`/`cross` |
| `QS/Lib/PeriodicMean.lean` | `integral_period_shift`, `integral_eq_of_hasDerivAt_period` (integration by parts over one period), `hasDerivAt_weighted_shift` |
| `QS/Lib/LevelDeriv.lean` | `exists_level_curve` (1D inverse function theorem along `∇s`), `level_deriv_eq` |
| `QS/Proofs/AngularDefectFlow.lean` | `IsFreeCircleAction.*`: period, invariance, variational equation `hasDerivAt_fderiv_apply`, `hasDerivAt_pullback_form`, smoothness and derivatives of orbit integrals (`contDiffOn_actionMean`, `fderiv_actionMean`, ...) |
| `QS/Proofs/AngularDefectCurrent.lean` | `IsEquilibrium.curl_eq` (J = λB + F⁻¹ B×∇p), `IsEquilibrium.fderiv_parallelCurrentCoeff` (Bλ = dF(B×∇p)/F²) |
| `QS/Proofs/AngularDefectBand.lean` | band part: Cartan formula, averaged identity, `lie_eq`, means, fluctuation, `K r_h`, zero speed, B-transport, `regularDefect_of_band` |
| `QS/Proofs/AngularDefect.lean` | solid part: density of U \ Γ, extension of the identities, Γ is Φ-invariant, `vanish_on_axis`, `QS.AngularDefect.proof` |

## Where the route departs from the source (X172 / statements/AngularDefect.md)

1. **B h = 0.** This is not done through J = −p′K − (A′+h)B and division by w_s. It uses three facts:
   - the general identity Bλ = dF(B×∇p)/F², from div J = 0, div(X×Y), curl ∇p = 0 and div(fX);
   - Bλ̄ = mean(Bλ), by differentiating under the orbit integral;
   - Bλ is Φ-invariant. At a ≠ 0 this is the formula Bλ = P·A·(BF)/(a F²). On zero-speed leaves Bλ = 0.

   This removes the division by w_s and treats a = 0 uniformly.
2. **Zero speed.** The source says "the coefficients in ds are constant on the torus". This is now `level_deriv_eq`: if p is constant on the
   levels of a regular s, then dp(∇s)/|∇s|² is constant on each level, proved by a level curve from the 1D inverse
   function theorem. Two strengths then give A′ = 0 = dp/ds, so Bλ = 0 and K ∥ B on the leaf, and h = 0.
3. **Fluctuation and the mean of r_h.** These come from one integration-by-parts lemma on a periodic orbit function
   (`integral_eq_of_hasDerivAt_period`), not from an invariance argument. K r_h comes from
   r_h(Φ_t x) = −(1/2π)∫_t^{t+2π}(u−t)g(u)du.
4. **Solid extension.** The source says "extend smoothly". Here, smoothness on U follows directly from the parametric integral. The identities
   extend from U \ Γ by density: Γ is the range of a C¹ curve, so it has dense complement
   (`Differentiable.dense_compl_range_of_finrank_lt_finrank`). On Γ, h = r_h = 0 (`vanish_on_axis`) because:
   - Γ is Φ-invariant (`IsExtendedAngularAction.mem_axis`). Φ_v maps U \ Γ onto itself, and Φ_{−v} ∘ Φ_v = id
     on U, so Φ_v cannot send a point of Γ out of Γ;
   - f is constant on Γ = range γ, because γ′ = B(γ) and B f = 0;
   - so f equals its orbit mean, which is 0.

   This needs only B-transport and the zero mean, not K ∥ B on the axis.

## Proposed changes to frozen statements

None required. The following hypotheses are not used, so the statement could be weakened if that ever helps a caller:

- `IsRegularAngularAction`: `orbit`, `orientation`, `volume_invariant`, `tangent` (Ks = 0), `commute`
  ([K,B] = 0) and `solenoidal` (div K = 0) are not used.
- `IsFreeCircleAction`: `nonzero` (K ≠ 0) and the → direction of `free` are not used; of `free`, only
  Φ_{2π} = id is.
- The label: `interval_connected`, `interval_nonempty`, `compact` and `connected` are not used.
- `IsAngularFilling`: `solid`, `enclosed` and `shrinking` are not used.
- `IsExtendedAngularAction.primitive`: only the smoothness of Ψ on U is used, not `gradient_eq` on U.

## What I noticed

- **Stronger forms.** The following hold on any open set with an equilibrium and a free circle action, with no band, no label and no
  leaves: `defect_mean`, `potential_deriv` and `potential_mean` (`defect_mean_of_action`,
  `potential_deriv_of_action`, `potential_mean_of_action`). `HasAngularLeaves` is needed only at zero-speed leaves,
  as X172 REVIEW note 4 says.
- **Reusable lemmas.**
  - `IsEquilibrium.fderiv_parallelCurrentCoeff` (Bλ = dF(B×∇p)/F²) holds for any equilibrium.
  - `level_deriv_eq` and `exists_level_curve`.
  - `IsFreeCircleAction.hasDerivAt_pullback_form`, the pullback derivative of a 1-form along a smooth circle action.
  - `integral_eq_of_hasDerivAt_period` and `hasDerivAt_weighted_shift`.
  - The whole of `QS/Lib/Vector3.lean`.
- **Dense complement of a curve.** `IsMagneticAxis.dense_compl`: the complement of a C¹ axis is dense in E3. It is reusable wherever
  an identity proved off the axis must be extended to it.
