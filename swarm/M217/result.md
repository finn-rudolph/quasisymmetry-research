# M217 · Circularity at a zero primitive Hessian (companion 11)

**No GAP.** No mathematical issue found. The frozen 08–10 are used as stated, and no frozen
statement needs to change.

| statement | status |
|---|---|
| `QS.ZeroHessianCircle_witness.proof` | **proved**. Axioms: `propext`, `Classical.choice`, `Quot.sound` |
| `QS.ZeroCircle.zeroHessianCircle_of : ClosedFrenetCircle → ZeroHessianMoments → PeriodicMomentRigidity → ZeroHessianCircle` | **proved**, standard axioms only |
| `QS.ZeroHessianCircle.proof` | **proved except for the open proofs of 09 and 10**. It is `zeroHessianCircle_of` applied to `ClosedFrenetCircle.proof` (sorry-free), `ZeroHessianMoments.proof` (a whole-proof `sorry`) and `PeriodicMomentRigidity.proof` (four named open lemmas, listed below). My files contain no `sorry`. |

`swarm/sw lean-pressure M217 check.sh` **PASS** at `14314e5` (Lean files unchanged since then;
[check.txt](check.txt)): 144 rows, 109 frozen hashes, no forbidden constructs, full build,
7190 declarations audited. The status table reads:

~~~
QS.ZeroHessianCircle.proof          sorry: QS.MomentField.exists_order_pole, QS.MomentField.exists_power_rule,
                                           QS.MomentField.exists_puiseux_order,
                                           QS.PeriodicMoment.IsMixedArcState.false_of_place_mw, QS.ZeroHessianMoments
QS.ZeroHessianCircle_witness.proof  proved
~~~

## Files (all new helpers prefixed `ZeroCircle`, all in `lean-pressure/QS/Proofs/`)

| file | content |
|---|---|
| `ZeroCircleScale.lean` | field units in a filling. For `c > 0`, `c • B` with pressure `c² p` is an angular filling on the same `U, Γ, s, I` (`isAngularFilling_smul`). Every representation, joint chart and family of `c • B` comes from one of `B` (`…_of_smul`). `fieldTangent`, `fieldCurvature` and `λ` do not change. The axis trajectory `γ` becomes `t ↦ γ (c t)` of period `L / c` (`isClosedCurve_comp_mul`). |
| `ZeroCircleCore.lean` | core data of 05: `hasCoreData_smul` with the same `Φ, K`, primitive `c Ψ + C`, profiles `c A, c a`, constants `(c² F₀, c A₀, c Ψ₀ + C)`. Also `hasPrimitiveSignature_smul` (the Hessian scales by `c > 0`) and `hasPrimitiveSignature_const` (a constant primitive has rank zero). |
| `ZeroCircleFrenet.lean` | `hasConstantFrenetData_of_moments`: given 10 as a hypothesis, `HasPhysicalMoments` on a closed curve gives `HasConstantFrenetData η P k(0) (λ₀/2)`. `w = k²` has zero derivative, so `k > 0` is constant, and `y = 0` gives `τ = λ₀/2`. |
| `ZeroCircleAssembly.lean` | `zeroHessianCircle_of` (08, 09 and 10 as hypotheses) |
| `ZeroHessianCircle.lean`, `ZeroHessianCircle_witness.lean` | the two public proofs |

## Route

This follows X176/result §11 and X176/REVIEW "For the proof lanes" item 1. Put `c = F₀^{-1/2}`.
Rescale to `c • B`, `c² p`, `c Ψ`, `c A`, `c a`, `(1, c A₀, c Ψ₀)`. Keep `U, Γ, s, I, Φ, K`.

1. Apply 09 to the rescaled filling, core data and signature, with the curve `η(l) = γ(c l)` and
   period `P = L / c`, where `γ, L` is the filling's axis trajectory. Here `η′ = (c • B)(η)`, and
   `η` is a closed curve with range `Γ`. Take initial shear `h = 0`.
2. The `solution` field of `HasPhysicalMoments` is exactly the hypothesis of 10. Then 10 gives
   `x = k′/k = 0` and `y = τ − λ₀/2 = 0`. From `w′ = 2wx = 0` and smoothness of `w`, `w = k²` is
   constant, and `k > 0` gives constant `k`. Regularity, unit speed and periodicity come from
   `HasPhysicalMoments` and `IsClosedCurve`.
3. The first part of 08 gives `λ₀/2 = 0` and `IsAxisCircle (range η) o e k⁻¹`, with `range η = Γ`.
4. `λ` and the unit tangent do not depend on field units. On `Γ`, `|c • B| = 1`, so
   `η′ = c • B = T`. Also `λ(η l) = λ₀ = 0`.

**The flat primitive needs no separate case.** 09 and 10 are stated for every quartic, the zero
quartic included (`p_i = 0`). 10's own proof splits off the constant forcing (`rigid_of_const`).
My route does not depart from the source. It never uses the second part of 08, the cubic
vanishing of 09 or the transverse return of 09.

**Witness.** I used M192's `isAngularFilling_resonant (p₀ / b²)` and M206's
`hasCoreData_resonant (p₀ / b²)` (unit strength, `Ψ = 0`, `A = 1`, `a = 0`). The scaling lemmas
with `c = b` and shift `C = c` turn them into the specified data:
`b • resonant`, pressure `p₀`, `Ψ = c`, `A = b`, `a = 0`, `(b², b, c)`.
`hasPrimitiveSignature_const` supplies rank zero with `σ = 1`. The orbit and orientation
clauses, which X176/REVIEW item 6 flags as non-elementary, come from M206's proved data through
`isPrimitiveRepresentation_of_smul` and its family analogues. Every chart of `b • resonant` is a
chart of `resonant`, with waveform divided by `b`.

## Open dependencies of `QS.ZeroHessianCircle.proof`

None of these lemmas is mine, and none is in my files. Each is used only as part of the
proof term of 09 or 10.

| open lemma | owner | how 11 uses it |
|---|---|---|
| `QS.ZeroHessianMoments` (whole-proof `sorry` of `ZeroHessianMoments.proof`) | 09 (lane M216 was launched on it) | 11 uses only the moment data: for the one trajectory `η(l) = γ(c l)`, period `L / c` and shear `0`, some `m, α, β, a₄…e₄` with `HasPhysicalMoments (c • B) (c Ψ) η (L / c) (c A₀) E λ₀ γ …`. Only its fields `smooth`, `unit_speed`, `curvature_pos`, `current` and `solution` are read. |
| `QS.MomentField.exists_order_pole`, `QS.MomentField.exists_power_rule`, `QS.MomentField.exists_puiseux_order`, `QS.PeriodicMoment.IsMixedArcState.false_of_place_mw` | 10 (`QS/Lib/MomentFieldPlace`, `QS/Lib/MomentFieldLocal`, `QS/Lib/MomentFieldPuiseux`, `QS/Proofs/MomentFieldDependence`) | Only in 10's nonconstant-forcing branch, which shows that `m` and `w` are dependent (X156 §3). 11 applies `PeriodicMomentRigidity.proof` once, to the `solution` field, to get `x = y = 0`. |

If 09 and 10 are completed as stated, `QS.ZeroHessianCircle.proof` becomes fully proved with no
change. `zeroHessianCircle_of` already carries only the standard axioms.

## What I noticed

- **Unused hypotheses.** Only rank zero of the signature is used, and only to feed 09. Neither `σ`
  nor `Ψ₀` is used. 11 needs only the first conjunct of 08 and only the moment data of 09, for
  one trajectory and one shear. 09's cubic vanishing and identity return are not used.
- **What else the proof gives.** The period of `η` is `P = L √F₀`, where `L` is the least
  magnetic period of the axis. The injectivity clause in the first part of 08 also gives
  `P = 2π/k` and a bijection `[0, P) → Γ`, since `η` is injective on `[0, P)`. 11 does not state
  this. X176/REVIEW row 14 notes that it is implied.
- **Reusable lemmas.** Field rescaling of `IsAngularFilling`, `HasCoreData`, `IsRegularAngularAction`,
  `IsExtendedAngularAction`, `HasAxialStrength` and `HasPrimitiveSignature`, with an affine
  primitive `c Ψ + C`, and its inverse for representations, charts and families. 16
  (`RankOneCircle`, "undo the changes of units") and other witnesses with a field strength other
  than one can use them. With `c = 1` the same lemmas shift the primitive by a constant.
- **The constant-forcing branch of 10 suffices for the flat case.** If the primitive is flat, the
  quartic coefficients vanish and the `p_i = (3/A₀)·(coefficient)` are zero. Then 10's branch
  `IsPeriodicMomentSolution.rigid_of_const` applies, and it is proved with standard axioms only
  (checked with `#print axioms`). So for a flat primitive, 11 rests mathematically on 09 alone.
  The Lean term of `PeriodicMomentRigidity.proof` still references both branches, so the status
  table lists the four lemmas in every case.
