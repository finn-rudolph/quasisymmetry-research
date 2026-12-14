# M227 proof review · Algebraic dependence of shear and curvature

**Changes required.** The package check passed, but the only new `sorry`,
[`QS.MomentField.exists_puiseux_coef`](../../lean-pressure/QS/Lib/MomentFieldDependenceSeries.lean#L192),
is **false as stated**. Lean verified a counterexample. The caller already proves
the missing hypothesis `m ≠ 0`. I also checked that the reduction works with
the corrected lemma as an explicit assumption.

**ACCEPTED** for the chart contradiction and the intermediate results below.
[`IsMixedArcState.false_of_place_mw`](../../lean-pressure/QS/Proofs/MomentFieldDependence.lean#L42)
and [statement 10](../../lean-pressure/statements/PeriodicMomentRigidity.md)
remain open in Lean.

## Check

I ran `SW_CORES=12-13 SW_MEM_GB=4 SW_TIMEOUT=3600 swarm/sw lean-pressure M227 check.sh`
in the clean worktree at `2d203edf938bd64944ddc2639768db0101dddd55`.
**PASS**, exit 0, 4096 MiB scope, without comparator.

| Check | Result |
|---|---|
| Register and hashes | 154 rows, 119 frozen, 505 project files. All frozen hashes matched. |
| Forbidden constructs | 0 hits |
| Build including tests | Exit 0, 53 declarations using `sorry` |
| Axiom audit | 8,254 declarations outside tests. The check permits `propext`, `Classical.choice` and `Quot.sound`, plus `sorryAx` in proofs and library modules during development. |
| Frozen proof status | 22 proved and 51 open. The full table follows below. |

The five notes concern review entries with no file yet. They predate M227
and cover `RotationJets`, `PropagateRotation` and its witness, and
`ZeroPairingJoin` and its witness. Relative to launch `01bc7b1`, the lane added eight
Lean modules and edited `MomentFieldDependence.lean`. The target signature,
its consumer and all frozen files are unchanged. No frozen changes proposed.

## New open lemma and GAP

**REJECTED as written.** In [`IsOrder`](../../lean-pressure/QS/Lib/MomentFieldOrder.lean#L33)
the product and sum laws constrain only nonzero inputs and nonzero results.
The value `ord 0` is arbitrary. In particular, `ord z = -1` does not imply
`z ≠ 0`. This invalidates the transcendence inference in
[the lane report](result_initial.md#L29).

Take $K=\mathbb C(X)$, $I=i$, $r=X$, $z=0$ and $F=\mathbb R(I,r,z)$.
Give every nonzero element order zero and set `ord 0 = -1`. This satisfies
`IsOrder` and triviality on $\mathbb R(I,r)^\times$. The field is finitely
generated, $r$ is transcendental over $\mathbb R$, and the algebraicity
condition holds over $F$ itself. Yet [additivity](../../lean-pressure/QS/Lib/MomentFieldDependenceSeries.lean#L41)
forces `coef (-1) 0 = 0`, while [normalization](../../lean-pressure/QS/Lib/MomentFieldDependenceSeries.lean#L202)
requires `coef (-1) 0 = 1`.

**Minimal repair, open at this commit.** Insert `(hz0 : z ≠ 0)` before
`(hz : ord z = -1)` [in the lemma](../../lean-pressure/QS/Lib/MomentFieldDependenceSeries.lean#L198).
Pass `hm0 hm` in place of the final `hm` at the
[sole call](../../lean-pressure/QS/Proofs/MomentFieldDependenceState.lean#L629).
The state has $D m=2y/w\ne0$ by the mixed-arc hypotheses, giving
[`hm0`](../../lean-pressure/QS/Proofs/MomentFieldDependenceState.lean#L609)
independently of the order. The caller takes $r=x^2+y^2=E-w/4$ and
$F=\mathbb R(I,w,m,x,y,h)$. Its `hdim` and `halg` inputs give algebraicity,
and triviality on $\mathbb R(w)$ extends to $\mathbb R(I,r)$.

I replayed `false_of_place_mw_chart` through
`swarm/sw lean-pressure M227 lake env lean --stdin` under a fresh name,
giving it the corrected coefficient statement for its field as an explicit
hypothesis. I replaced the single invocation by that hypothesis applied
with `hm0 hm`. Lean accepted the proof with only the three standard axioms.
This checks that the repair suffices for the caller. Existence of the
coefficient data still needs proof.

**Plausible and smaller after repair.** With $z\ne0$, the
[valuation lemma](../../lean-pressure/QS/Lib/MomentFieldValuationBridge.lean#L95)
implies that $z$ is transcendental over $k=\mathbb R(I,r)$. Then $F/k(z)$
is finite separable. A Puiseux expansion at the **given** place in powers
of $z^{-1/e}$ over $\bar k$ would give the requested normalized coefficients.
Termwise differentiation in $r$ acts on coefficients and differentiation
in $z$ raises the order by at least one, allowing a zero derivative via
`OrdGe`. Separability gives uniqueness of the coordinate derivations and
the chain rule even for ambient derivations taking values in $K$.
This is a general field theory problem. It contains no mixed-arc equations
or chart contradiction. The older
[`exists_puiseux_order`](../../lean-pressure/QS/Lib/MomentFieldPuiseux.lean#L59)
constructs an order and assumes algebraic independence including $z$,
which already excludes zero.

<details>
<summary>Lean counterexample at the reviewed commit</summary>

Run this block through `swarm/sw lean-pressure M227 lake env lean --stdin`.
The argument `claim` has the exact declaration type at universe zero.
The refutation uses only `propext`, `Classical.choice` and `Quot.sound`.

```lean
import QS.Lib.MomentFieldDependenceSeries
import Mathlib.FieldTheory.RatFunc.AsPolynomial
import Mathlib.LinearAlgebra.Complex.Module

open QS.MomentField

theorem m227_counterexample (claim : type_of% (@exists_puiseux_coef.{0})) : False := by
  classical
  let i : RatFunc ℂ := algebraMap ℂ _ Complex.I
  let r : RatFunc ℂ := RatFunc.X
  let z : RatFunc ℂ := 0
  let S : Set (RatFunc ℂ) := {i, r, z}
  let F := IntermediateField.adjoin ℝ S
  let v : RatFunc ℂ → ℚ := fun a => if a = 0 then -1 else 0
  have hi : i ^ 2 = -1 := by
    unfold i
    rw [← map_pow, Complex.I_sq, map_neg, map_one]
  have hr : Transcendental ℝ r :=
    Transcendental.restrictScalars (algebraMap ℝ ℂ).injective RatFunc.transcendental_X
  have hv : IsOrder v := by
    constructor
    · intro a b ha hb
      simp [v, ha, hb, mul_ne_zero ha hb]
    · intro a b ha hb hab
      simp [v, ha, hb, hab]
  have hiF : i ∈ F := IntermediateField.subset_adjoin ℝ S (by simp [S])
  have hrF : r ∈ F := IntermediateField.subset_adjoin ℝ S (by simp [S])
  have hzF : z ∈ F := zero_mem F
  have ha : ∀ f ∈ F, IsAlgebraic F f := fun f hf =>
    isAlgebraic_algebraMap (A := RatFunc ℂ) (⟨f, hf⟩ : F)
  obtain ⟨κ, instK, instA, δ, c, dr, dz, _, hc, hz, _⟩ :=
    claim hi (F := F) ⟨S, Set.toFinite _, rfl⟩ hiF hrF hzF hr ha hv
      (fun a _ h => by simp [v, h]) (by simp [v, z])
  change c (-1) 0 = 1 at hz
  exact zero_ne_one ((hc.coef_zero (-1)).symm.trans hz)

#print axioms m227_counterexample
```

</details>

## What is proved

I checked the module audit and used the checker's `qsCheckSorries` and Lean's
`collectAxioms` for the intermediate conclusions. The only declarations
reaching `sorryAx` across the nine changed modules are the new lemma and the
three declarations in the last row.

| Declaration in `QS.PeriodicMoment` | Verdict with the stated hypotheses |
|---|---|
| [`IsChart.false`](../../lean-pressure/QS/Proofs/MomentFieldDependenceCore.lean#L36) | Proved from [`IsChart`](../../lean-pressure/QS/Proofs/MomentFieldDependenceChart.lean#L50), including both affine shapes and the square-root case. |
| `false_of_subfield`, [`IsMixedArcState.false_of_chart`](../../lean-pressure/QS/Proofs/MomentFieldDependenceState.lean#L482) | Proved with the supplied coefficient, derivative, pole and sign data. |
| `IsMixedArcState.isAlgebraic_over`, `IsMixedArcState.ord_trivial_adjoin_I`, `IsMixedArcState.false_of_bounded_Y`, `W_coef_data` | Proved. The bounded case explicitly assumes preservation of boundedness under the indicated bounds on $Dr,Dm$. |
| `IsMixedArcState.false_of_place_mw_chart`, `IsMixedArcState.false_of_place_mw`, `IsMixedArcState.not_algebraicIndependent_mw` | Each depends only on `QS.MomentField.exists_puiseux_coef` among the named `sorry` lemmas. |

The [module overview](../../lean-pressure/QS/Proofs/MomentFieldDependence.lean#L17)
still calls `exists_order_pole` open. Lean reports only the three standard
axioms for it. Statement 10 also uses `exists_puiseux_order` through §2.
The only frozen proofs affected by the false §3 lemma are
`QS.PeriodicMomentRigidity.proof` and `QS.ZeroHessianCircle.proof`.

### Square-root comparison

The lane reported no GAP in [X156 §3](../X156/rigidity.md#L355).
The compressed degree comparison is sound. Write $G$ for the leading
coefficient of $Y$ and $\rho$ for the order-zero coefficient of $r$.
In the square-root case $G^2=-4c\rho$ with $c$ a nonzero constant.
Since $\delta\rho=1$ and $\omega=4(E-\rho)$, we have
$$
\delta(G/\omega)=\frac{G(\omega+8\rho)}{2\rho\omega^2},
\qquad \delta(\omega+8\rho)=4 .
$$
Thus if $\sigma+\mu\ne0$, the $Y$ term after differentiation and multiplication
by $N$ has order $2q$ for $q=\operatorname{ord}Y<0$. The forcing term $W$
has order $-n$. By (14) the remaining terms have order at least
$\min(q,1-n)>\min(2q,-n)$. A tie $2q=-n$ would
equate an affine expression with a nonconstant affine function times
$\omega^2$, a cubic. No lower coefficient of $Y$ can change this comparison.
[`IsChart.root_false`](../../lean-pressure/QS/Proofs/MomentFieldDependenceRoot.lean#L44)
closes this case with only the standard axioms. The zero-input defect above
is confined to the formal library statement. It does not undermine the
mixed-arc argument in [68049543](../../knowledge/graph/68049543.md).

## Graph evidence

These lines cover the contradiction under the chart hypotheses and its
application with the chart data supplied.

Lean: QS.PeriodicMoment.IsChart.false, commit 2d203edf938bd64944ddc2639768db0101dddd55, check passed

Lean: QS.PeriodicMoment.IsMixedArcState.false_of_chart, commit 2d203edf938bd64944ddc2639768db0101dddd55, check passed

## Full status table

Every row is frozen. Open rows list all named `sorry` dependencies from the check.

| Proof | Status or named `sorry` dependencies |
|---|---|
| `QS.ActiveClockField.proof` | `QS.ActiveClockField` |
| `QS.ActiveClockField_witness.proof` | `QS.ActiveClockField_witness` |
| `QS.AngularDefect.proof` | proved |
| `QS.AngularDefect_witness.proof` | proved |
| `QS.AngularRigidity.proof` | `QS.AngularRigidity` |
| `QS.AngularRigidity_witness_resonant.proof` | proved |
| `QS.AngularRigidity_witness_varying.proof` | proved |
| `QS.AxialStrength.proof` | proved |
| `QS.AxialStrength_witness.proof` | proved |
| `QS.BinormalMixedRigidity.proof` | `QS.BinormalMixedRigidity` |
| `QS.BinormalMixedRigidity_witness.proof` | `QS.BinormalMixedRigidity_witness` |
| `QS.BinormalSliceRigidity.proof` | `QS.BinormalSliceRigidity` |
| `QS.BinormalSliceRigidity_witness.proof` | `QS.BinormalSliceRigidity_witness` |
| `QS.ClockCurveExclusion.proof` | `QS.ClockCurveExclusion` |
| `QS.ClockCurveExclusion_witness.proof` | `QS.ClockCurveExclusion_witness` |
| `QS.ClosedFrenetCircle.proof` | proved |
| `QS.ClosedFrenetCircle_witness.proof` | proved |
| `QS.CoreActionExtension.proof` | proved |
| `QS.CoreActionExtension_witness.proof` | proved |
| `QS.CubicFirstExclusion.proof` | `QS.CubicFirstExclusion` |
| `QS.CubicFirstExclusion_witness.proof` | `QS.CubicFirstExclusion_witness` |
| `QS.DefiniteBoozerDisk.proof` | `QS.DefiniteBoozerDisk` |
| `QS.DefiniteBoozerDisk_witness.proof` | `QS.DefiniteBoozerDisk_witness` |
| `QS.DefiniteCircle.proof` | `QS.DefiniteCircle` |
| `QS.DefiniteCircle_witness.proof` | `QS.DefiniteCircle_witness` |
| `QS.ForceFreeProfile.proof` | `QS.ForceFreeProfile` |
| `QS.ForceFreeProfile_witness.proof` | proved |
| `QS.IndependentClockDimension.proof` | `QS.IndependentClockDimension` |
| `QS.IndependentClockDimension_witness.proof` | `QS.IndependentClockDimension_witness` |
| `QS.IndependentClockExclusion.proof` | `QS.IndependentClockExclusion` |
| `QS.IndependentClockExclusion_witness.proof` | `QS.IndependentClockExclusion_witness` |
| `QS.JointBoozerAtlas.proof` | proved |
| `QS.JointBoozerAtlas_witness.proof` | proved |
| `QS.MagneticTimeAnalytic.proof` | proved |
| `QS.MagneticTimeAnalytic_witness.proof` | `QS.MagneticTimeAnalytic_witness` |
| `QS.NonzeroPairingJoin.proof` | `QS.NonzeroPairingJoin` |
| `QS.NonzeroPairingJoin_witness.proof` | proved |
| `QS.ParticularAlgebraicity.proof` | `QS.ParticularAlgebraicity` |
| `QS.ParticularAlgebraicity_witness.proof` | `QS.ParticularAlgebraicity_witness` |
| `QS.ParticularConics.proof` | `QS.ParticularConics` |
| `QS.ParticularConics_witness.proof` | `QS.ParticularConics_witness` |
| `QS.ParticularPlaces.proof` | `QS.ParticularPlaces` |
| `QS.ParticularPlaces_witness.proof` | `QS.ParticularPlaces_witness` |
| `QS.PeriodicMomentRigidity.proof` | `QS.MomentField.exists_puiseux_coef`, `QS.MomentField.exists_puiseux_order` |
| `QS.PeriodicMomentRigidity_witness.proof` | proved |
| `QS.PreferredHelicity.proof` | `QS.PreferredHelicity` |
| `QS.PressureP6Rigidity.proof` | `QS.PressureP6Rigidity` |
| `QS.PressureP6Rigidity_witness.proof` | `QS.PressureP6Rigidity_witness` |
| `QS.PressureRigidity.proof` | `QS.PressureRigidity` |
| `QS.PressureRows.proof` | `QS.PressureRows` |
| `QS.PressureRows_witness.proof` | `QS.PressureRows_witness` |
| `QS.PrimitiveRanks.proof` | proved |
| `QS.PrimitiveRanks_witness.proof` | `QS.CoreExample.meridian_radial`, `QS.CoreExample.meridian_vertical`, `QS.CoreExample.rotChart_radial`, `QS.CoreExample.rotChart_vertical` |
| `QS.QuarticRigidity.proof` | `QS.QuarticRigidity` |
| `QS.QuarticRigidity_witness.proof` | `QS.QuarticRigidity_witness` |
| `QS.RadialTransport.proof` | `QS.RadialTransport` |
| `QS.RadialTransport_witness.proof` | `QS.RadialTransport_witness` |
| `QS.RankOneCircle.proof` | `QS.RankOneCircle` |
| `QS.RankOneCircle_witness.proof` | `QS.RankOneCircle_witness` |
| `QS.RankOneDisk.proof` | `QS.RankOneDisk` |
| `QS.RankOneDisk_witness.proof` | `QS.RankOneDisk_witness` |
| `QS.RegularAngularAction.proof` | proved |
| `QS.RegularAngularAction_witness.proof` | proved |
| `QS.ResonantAzimuthal.proof` | `QS.ResonantAzimuthal` |
| `QS.ResonantAzimuthal_witness.proof` | proved |
| `QS.SingularDefectBounds.proof` | proved |
| `QS.SingularDefectBounds_witness.proof` | `QS.CoreExample.meridian_radial`, `QS.CoreExample.rotChart_radial` |
| `QS.TransverseKernelRigidity.proof` | `QS.TransverseKernelRigidity` |
| `QS.TransverseKernelRigidity_witness.proof` | `QS.TransverseKernelRigidity_witness` |
| `QS.ZeroHessianCircle.proof` | `QS.MomentField.exists_puiseux_coef`, `QS.MomentField.exists_puiseux_order`, `QS.ZeroHessianMoments` |
| `QS.ZeroHessianCircle_witness.proof` | proved |
| `QS.ZeroHessianMoments.proof` | `QS.ZeroHessianMoments` |
| `QS.ZeroHessianMoments_witness.proof` | `QS.ZeroHessianMoments_witness` |
