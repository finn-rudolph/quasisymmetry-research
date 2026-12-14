# M194 result: `QS.AngularDefect` (companion 03), integrated with companion 08

GAP: none.

## Status

| Statement | Status | Axioms (`#print axioms`, both imported together) |
|---|---|---|
| `QS.AngularDefect` (03, this lane) | **proved**, no named `sorry` lemmas | `propext`, `Classical.choice`, `Quot.sound` |
| `QS.ClosedFrenetCircle` (08, M195; checked, not changed) | proved | `propext`, `Classical.choice`, `Quot.sound` |

- `swarm/sw lean-pressure M194 check.sh` passes on the combined worktree. Its output:
  - 59 rows, 33 frozen, 118 project files;
  - 0 forbidden hits; build exit 0;
  - axiom audit over 1699 declarations, which now imports every module;
  - `QS.AngularDefect.proof frozen proved` and `QS.ClosedFrenetCircle.proof frozen proved`; PASS.

  The 14 remaining `sorry` declarations are other lanes' stubs. The one in `AngularDefect_witness` belongs to the
  witness lane.
- No comparator run (not requested). No frozen file and no M195 file was changed.

## Integration fix (this continuation)

The audit failed when importing `QS.Lib.Vector3`, because of a clash with `QS.Lib.FrenetCross` (M195). To find
every clash at once, I built two environments: one with my 7 modules, and one with every other module of the audit.
I then intersected their declaration names. That gave 5 clashes, all against `FrenetCross`:

| My declaration | M195's | Resolution |
|---|---|---|
| `QS.cross_swap` (`cross b a = -cross a b`) | same proposition, arguments swapped | **reused M195's**; deleted mine, swapped the arguments at 2 call sites |
| `QS.inner_cross_self_left` (`⟪a, a×b⟫ = 0`) | `⟪u×v, u⟫ = 0` | **reused M195's**; deleted mine, dropped a `real_inner_comm` rewrite at the call site |
| `QS.inner_cross_self_right` (`⟪b, a×b⟫ = 0`) | `⟪u×v, v⟫ = 0` | **reused M195's**, the same way |
| `QS.cross_cross_eq` (`(a×b)×c = ⟪a,c⟫b − ⟪b,c⟫a`) | `u×(v×w) = ⟪u,w⟫v − ⟪u,v⟫w`, a different identity | **renamed mine** to `QS.cross_cross_eq_left` |
| `QS.cross.eq_1` | the auto-generated equation lemma of the frozen `cross` | gone: `Vector3` now imports `FrenetCross` and uses its copy |

- `FrenetCross` has no proof dependencies: it imports only `QS.Defs.Space` and Mathlib, and has no `sorry` and no
  simp attributes. My files `Vector3`, `AngularDefectCurrent` and `AngularDefectBand` now import it.
- After the change, the clash test reports 169 names of mine and 0 clashes.
- My files rebuild with no warnings.
- The provenance docstring of `Vector3` records what is shared.
- Not changed: some of my lemmas have the same content as `FrenetCross` lemmas under different names, so they do not
  clash. These are `E3.ext3`/`eq_of_coords`, `cross_apply_*`/`cross_coord*`, `inner_eq_sum3`/`inner_eq_coords`,
  `norm_sq_eq_sum3`/`norm_sq_eq_coords`, and `cross_{add,sub,smul}_left`/`cross_*_left'`. They could be merged in a
  later library pass.

## The proof (unchanged from the first pass, see first_pass.md)

- Proof: `QS.AngularDefect.proof` in `lean-pressure/QS/Proofs/AngularDefect.lean`.
- Both conjuncts are proved exactly as frozen:
  - the band part (`HasRegularDefect` on a regular band, with zero phase speed allowed) is `regularDefect_of_band`;
  - the solid part (`HasAngularIdentities` on U, and `h = r_h = 0` on the axis) is `angularIdentities_of_filling`
    and `vanish_on_axis`.
- Zero phase speed is covered: `zero_speed_of_band` handles leaves with `a(s) = 0`, using the two-strength
  hypothesis of `HasAngularLeaves` only there.

## Files

All new, except the stub `QS/Proofs/AngularDefect.lean`. The calculus was written fresh from the frozen `Space`
definitions and Mathlib; nothing was ported from `lean/`. The three shared cross-product facts come from M195's
`QS/Lib/FrenetCross.lean`.

| File | Content |
|---|---|
| `QS/Lib/Vector3.lean` | E3 components of `cross`/`curl`/`divergence`, `cross_cross_eq_left`, `inner_cross_eq`, curl as antisymmetric part of `fderiv`, `divergence_add/smul/cross/congr`, `curl_gradient_eq_zero`, `divergence_curl_eq_zero`, regularity of `curl`/`gradient`/`cross` |
| `QS/Lib/PeriodicMean.lean` | `integral_period_shift`, `integral_eq_of_hasDerivAt_period` (integration by parts over one period), `hasDerivAt_weighted_shift` |
| `QS/Lib/LevelDeriv.lean` | `exists_level_curve` (1D inverse function theorem along `∇s`), `level_deriv_eq` |
| `QS/Proofs/AngularDefectFlow.lean` | `IsFreeCircleAction.*`: period, invariance, variational equation `hasDerivAt_fderiv_apply`, `hasDerivAt_pullback_form`, smoothness and derivatives of orbit integrals |
| `QS/Proofs/AngularDefectCurrent.lean` | `IsEquilibrium.curl_eq` (J = λB + F⁻¹ B×∇p), `IsEquilibrium.fderiv_parallelCurrentCoeff` (Bλ = dF(B×∇p)/F²) |
| `QS/Proofs/AngularDefectBand.lean` | band part: Cartan formula, averaged identity, `lie_eq`, means, fluctuation, `K r_h`, zero speed, B-transport, `regularDefect_of_band` |
| `QS/Proofs/AngularDefect.lean` | solid part: density of U \ Γ, extension of the identities, Γ is Φ-invariant, `vanish_on_axis`, `QS.AngularDefect.proof` |

## Where the route departs from the source (X172 / statements/AngularDefect.md)

1. **B h = 0.** This is not done through J = −p′K − (A′+h)B and division by w_s. It uses three facts:
   - the general identity Bλ = dF(B×∇p)/F², from div J = 0;
   - Bλ̄ = mean(Bλ);
   - Bλ is Φ-invariant: Bλ = P·A·(BF)/(a F²) at a ≠ 0, and Bλ = 0 on zero-speed leaves.

   This removes the division by w_s and treats a = 0 uniformly.
2. **Zero speed.** The source says "the coefficients in ds are constant on the torus". This is now `level_deriv_eq`,
   proved with the 1D inverse function theorem. Two strengths then give A′ = 0 = dp/ds, so Bλ = 0 and K ∥ B on the
   leaf, and h = 0.
3. **Fluctuation and the mean of r_h.** These come from one integration-by-parts lemma over a period, not from an
   invariance argument.
4. **Solid extension.** Smoothness on U follows directly from the parametric integral. The identities extend from
   U \ Γ by density: a C¹ curve has dense complement. On Γ, h = r_h = 0 because:
   - Γ is Φ-invariant, since Φ_v maps U \ Γ onto itself and is invertible on U;
   - f is constant on Γ, since γ′ = B(γ) and B f = 0;
   - so f equals its orbit mean, which is 0.

## Proposed changes to frozen statements

None required. These hypotheses are not used:
- `IsRegularAngularAction`: `orbit`, `orientation`, `volume_invariant`, `tangent`, `commute` and `solenoidal`.
- `IsFreeCircleAction`: `nonzero`, and the → direction of `free`.
- The label: `interval_connected`, `interval_nonempty`, `compact` and `connected`.
- `IsAngularFilling`: `solid`, `enclosed` and `shrinking`.
- `IsExtendedAngularAction.primitive`: `gradient_eq` on U.

## What I noticed

- **Stronger forms.** `defect_mean`, `potential_deriv` and `potential_mean` hold on any open set with an equilibrium
  and a free circle action (`*_of_action`). `HasAngularLeaves` is needed only at zero-speed leaves.
- **Reusable lemmas.** `IsEquilibrium.fderiv_parallelCurrentCoeff`, `level_deriv_eq`,
  `IsFreeCircleAction.hasDerivAt_pullback_form`, `integral_eq_of_hasDerivAt_period`, `IsMagneticAxis.dense_compl`,
  and the vector calculus in `QS/Lib/Vector3.lean`.
- **Name clashes.** A build of each module on its own does not catch clashes between libraries of concurrent lanes;
  only the audit's combined import does. I checked by intersecting names across environments. Lanes adding to
  `QS/Lib/` would avoid this with a lane prefix or a namespace for helper names.
