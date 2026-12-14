# M227 proof review · Algebraic dependence of shear and curvature

**ACCEPTED for the repair and the reduction.** The assigned
[`IsMixedArcState.false_of_place_mw`](../../lean-pressure/QS/Proofs/MomentFieldDependence.lean#L42)
rules out a place over $m=\infty$ trivial on $\mathbb R(w)$ under the
mixed-arc and dimension hypotheses with nonconstant forcing. It still
depends on one named lemma, `QS.MomentField.exists_puiseux_coef`.
Its corrected statement is exact, plausible and smaller than the target.
The chart contradiction is proved. [Statement 10](../../lean-pressure/statements/PeriodicMomentRigidity.md)
remains open in Lean.

## Check at 5db36d45339f99100b5870c25b0e1112e051cd81

I ran the following in the clean M227 worktree. It **passed** with exit 0
in about 2 min 51 s in a 4096 MiB scope, without the comparator.

```sh
SW_CORES=12-13 SW_MEM_GB=4 SW_TIMEOUT=3600 LEAN_NUM_THREADS=1 swarm/sw lean-pressure M227 check.sh
```

| Check | Result |
|---|---|
| Register | 154 rows, 119 frozen, 505 project files. All frozen hashes matched. |
| Forbidden constructs | 0 hits |
| Build including tests | Exit 0. 53 declarations use `sorry` directly. |
| Axiom audit | 8,254 declarations outside tests. Only `propext`, `Classical.choice`, `Quot.sound` and the development allowance for `sorryAx` in `QS/Lib` and `QS/Proofs`. |
| Frozen proofs | 22 proved, 51 open. The full table is below. |

The five notes concern missing files in review for `RotationJets`,
`PropagateRotation` and its witness, and `ZeroPairingJoin` and its witness.
All predate this lane. Against launch `01bc7b1`, the pressure diff adds
eight modules and edits `MomentFieldDependence.lean`. The target signature,
its consumer and all frozen files are unchanged. **No frozen changes proposed.**

## GAP and repair

**Closed.** The [first review](REVIEW_initial.md) correctly rejected the
original library statement. [`IsOrder`](../../lean-pressure/QS/Lib/MomentFieldOrder.lean#L33)
allows `ord 0 = -1`. A trivial order on nonzero elements with this value
at zero admitted $z=0$ even though additivity forces $c_{-1}(0)=0$ and
normalization requires $c_{-1}(z)=1$. Commit `724140b` adds exactly
[`hz0 : z ≠ 0`](../../lean-pressure/QS/Lib/MomentFieldDependenceSeries.lean#L220)
to the hypotheses.

The [sole call](../../lean-pressure/QS/Proofs/MomentFieldDependenceState.lean#L629)
supplies `hm0 hm`. Here $z=m$ and $Dm=2y/w\ne0$ since $y,w\ne0$ in the
field. As $D0=0$, this gives [`m ≠ 0`](../../lean-pressure/QS/Proofs/MomentFieldDependenceState.lean#L609)
independently of the order. This is a statement about the field element.
It imposes no pointwise nonvanishing condition along a periodic solution.
I separately checked in Lean that normalization with `IsSeriesCoef` forces
$z\ne0$ and that `IsMixedArcState` with $y\ne0$ forces $m\ne0$ in characteristic
zero. Both used only the three standard axioms.

The caller takes $r=x^2+y^2=E-w/4$ and $F=\mathbb R(I,w,m,x,y,h)$.
Here $Dr=-wx/2$ and $Dw=2wx$ are nonzero, so $r,w$ are transcendental
over $\mathbb R$. The [valuation lemma](../../lean-pressure/QS/Lib/MomentFieldValuationBridge.lean#L95)
applied with `hm0` excludes algebraicity of $m$ over $\mathbb R(w)$.
With the two dimension inputs `hdim` and `halg`, [`isAlgebraic_over`](../../lean-pressure/QS/Proofs/MomentFieldDependenceState.lean#L94)
gives algebraicity of $F$ over $\mathbb R(I,r,m)$.
[`ord_trivial_adjoin_I`](../../lean-pressure/QS/Proofs/MomentFieldDependenceState.lean#L145)
gives triviality on $\mathbb R(I,r)^\times$. Thus all inputs are available.

## The one new `sorry`

[`QS.MomentField.exists_puiseux_coef`](../../lean-pressure/QS/Lib/MomentFieldDependenceSeries.lean#L214)
is **accepted in outline, open in Lean**. For $I^2=-1$ and $r$ transcendental
over $\mathbb R$, put $k=\mathbb R(I,r)$. The subfield $F\subseteq K$ is
finitely generated over $\mathbb R$, contains $I,r,z$ with $z\ne0$, and is
algebraic over $k(z)$. The given order of $K$ is trivial on $k^\times$ and
takes $z$ to $-1$. The conclusion supplies coefficients on $F$ at this
very place, an $\mathbb R$-derivation on their field, and two maps $F\to F$
satisfying the derivative identities, order bound and chain rule. It contains
no mixed-arc equations or rigidity claim.

I checked the construction against the quantifiers and the
[coefficient laws](../../lean-pressure/QS/Lib/MomentFieldDependenceSeries.lean#L42).

1. A nonzero algebraic element over $k$ has order zero, so $z$ is transcendental.
   Thus $F/k(z)$ is finite separable. In a nonzero polynomial over $k$ in
   $z$, the leading term uniquely minimizes order among nonzero terms.
   Hence $k(z)$ has value group $\mathbb Z$ and residue field $k$.
2. Elements of $F^\times$ with orders distinct modulo $\mathbb Z$ are linearly
   independent over $k(z)$ by the same minimum argument. Residue-independent
   units are also independent, by scaling a putative relation to minimum
   coefficient order zero and reducing. Thus the group is $(1/e)\mathbb Z$
   and the residue field $l$ is finite over $k$. In the completion, lift a
   primitive element of $l/k$ by its separable minimal polynomial and Hensel
   lifting. This gives a coefficient field fixing $k$. Expansion in a
   uniformizer $\pi$ now gives $l((\pi))$.
3. Write $z^{-1}=\pi^e u$ for a unit $u$. Over $\bar k$ choose an $e$-th
   root of its constant term and lift it to a root of $u$. The change
   $t=\pi u^{1/e}$ has invertible linear term and gives $z=t^{-e}$.
   Take $c_q(f)=[t^{eq}]f$, zero for nonintegral $eq$. This normalizes
   $c_{-1}(z)=1$ and gives coefficients algebraic over
   $\mathbb R(c_0(I),c_0(r))$. In the product law at bounds $a,b$, only
   exponents $ea,eb$ can contribute at $e(a+b)$. If either is nonintegral
   or either factor is zero, both sides vanish. The field $\bar k$ can be
   taken in `Type` using $k\simeq\mathbb C(r)$ even for a larger ambient $K$.
4. Extend $d/dr$ to $\bar k$ and apply it coefficientwise with $t$ fixed.
   This gives $\delta c_0(r)=1$. The other derivative is
   $-t^{e+1}(d/dt)/e$, raising order by at least one, with zero allowed
   by `OrdGe`. Both agree on $F$ with the unique extensions of the coordinate
   derivations of $k(z)$ by separability. For any derivation $D$ of $K$
   killing $\mathbb R$ and $I$, the maps $D|_F$ and
   $(Dr)\partial_r+(Dz)\partial_z$ agree on $k(z)$ and hence
   as derivations $F\to K$. This does not require $D(F)\subseteq F$.

The remaining task is to formalize this existence result. The separate
[`exists_puiseux_order`](../../lean-pressure/QS/Lib/MomentFieldPuiseux.lean#L59)
constructs a place in the dimension argument and already assumes algebraic
independence including $z$.

## Scope of the proofs

I inspected the check's axiom output and ran `collectAxioms` and the checker's
`qsCheckSorries` on the intermediate results via
`swarm/sw lean-pressure M227 lake env lean --stdin`. Of 196 declarations
across the nine changed modules, only the new lemma and the three declarations
in the last row below reach `sorryAx`. Names here are relative to `QS.PeriodicMoment`.

| Result | Verdict and scope |
|---|---|
| [`IsChart.false`](../../lean-pressure/QS/Proofs/MomentFieldDependenceCore.lean#L36), `IsChart.affine_false`, `IsChart.root_false` | **ACCEPTED.** The [chart hypotheses](../../lean-pressure/QS/Proofs/MomentFieldDependenceChart.lean#L50) imply a contradiction, covering both affine shapes and the square-root case. |
| `false_of_subfield`, [`IsMixedArcState.false_of_chart`](../../lean-pressure/QS/Proofs/MomentFieldDependenceState.lean#L482) | **ACCEPTED** with the stated coefficient, derivative, pole and sign data. |
| `IsMixedArcState.isAlgebraic_over`, `IsMixedArcState.ord_trivial_adjoin_I`, `IsMixedArcState.false_of_bounded_Y`, `W_coef_data` | **ACCEPTED** under their stated hypotheses. The bounded case requires preservation of boundedness when $Dr,Dm$ are bounded. |
| `IsMixedArcState.false_of_place_mw_chart`, `IsMixedArcState.false_of_place_mw`, `IsMixedArcState.not_algebraicIndependent_mw` | **Open.** Each has exactly one named dependency, `QS.MomentField.exists_puiseux_coef`. |

I found no further GAP in [X156 §3](../X156/rigidity.md#L172).
In the [square-root comparison](../X156/rigidity.md#L355), write
$\rho=c_0(r)$, $\omega=4(E-\rho)$ and $G^2=-4c\rho$ with $\delta c=0$,
$c\ne0$. Then $\delta(G/\omega)=G(\omega+8\rho)/(2\rho\omega^2)$
and $\delta(\omega+8\rho)=4$. This rules out loss of the top term when
$\sigma+\mu\ne0$. At a tie $2\operatorname{ord}Y=-n$, clearing $\omega^2$
would equate an affine expression to a cubic with nonzero leading coefficient
since the leading coefficient of $W$ has nonzero slope. The comparison needs
no lower coefficients of $Y$. The repair changes no mathematics of
[68049543](../../knowledge/graph/68049543.md).

## Graph evidence

The following lines cover the chart contradiction and its application with
chart data supplied. The full periodic theorem still needs both Puiseux lemmas.

Lean: QS.PeriodicMoment.IsChart.false, commit 5db36d45339f99100b5870c25b0e1112e051cd81, check passed

Lean: QS.PeriodicMoment.IsMixedArcState.false_of_chart, commit 5db36d45339f99100b5870c25b0e1112e051cd81, check passed

## Full status table

All 73 rows are frozen. Each open row gives every named `sorry` dependency
as printed by the check. Only `PeriodicMomentRigidity.proof` and
`ZeroHessianCircle.proof` reach the new lemma.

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
