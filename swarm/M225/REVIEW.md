# M225 proof review · The strength and area disk at rank one (12)

**ACCEPTED for the free identities and the reduction of the physical implication.**
[Statement 12](../../lean-pressure/QS/Statements/RankOneDisk.lean#L14) remains
**open in Lean**. All four new `sorry` lemmas are in the physical part.
The [witness](../../lean-pressure/QS/Proofs/RankOneDisk_witness.lean)
is a separate, unchanged placeholder.

## Check

I ran `SW_CORES=14-15 SW_MEM_GB=4 SW_TIMEOUT=3600 swarm/sw lean-pressure M225 check.sh`
in the clean worktree at `b00cdf8ea04aed88d8ce3ae7cceff70f3984d251`.
**PASS**, exit 0, 4096 MiB scope. No comparator was requested or run.

| Check | Result |
|---|---|
| Register and hashes | 149 rows, 119 frozen, 488 project files. All frozen hashes matched. |
| Forbidden constructs | 0 hits |
| Build including tests | Exit 0. The package has 56 declarations using `sorry`. |
| Axiom audit | 8,088 declarations outside tests. Only `propext`, `Classical.choice`, `Quot.sound` and the development allowance for `sorryAx` in proofs and library modules. |

Relative to launch `c26ba79`, M225 added twelve `RankDisk*` library modules
and replaced the single placeholder in
[`QS.RankOneDisk.proof`](../../lean-pressure/QS/Proofs/RankOneDisk.lean#L16).
Its type is unchanged. No frozen file changed.

## What is proved

[`QS.RankDisk.freeIdentitiesOn`](../../lean-pressure/QS/Lib/RankDiskFree.lean#L34)
proves the **entire second conjunct** with only the three standard axioms.
It requires regular data and the tilt law on an open set. It assumes no
vanishing rows, physical disk or periodicity.

* [`change_coeff`](../../lean-pressure/QS/Lib/RankDiskChange.lean#L482)
  computes every column of the change for every $m\ge2$, even without
  regularity or the tilt law. The frozen statement uses $2\le m\le4$.
* [`recentered_row`](../../lean-pressure/QS/Lib/RankDiskRiccati.lean#L210)
  gives $R_{21}=4DE+K(d_3-2se+s^2j)+j/K$ for $b=0$. It retains arbitrary
  $h$ and the full cubic, including the $j$ terms needed by 15.

I inspected the check's axiom output and ran its `qsCheckSorries` on the
intermediate results via `swarm/sw lean-pressure M225 lake env lean --stdin`.
Of the 533 declarations in the twelve libraries and the target module,
eight reach `sorryAx`. They are the four open lemmas and the four dependent
results below. Names in the table are in `QS.RankDisk` unless qualified.

| Declaration | Status or exact open dependencies |
|---|---|
| `central`, `regular`, `periodic`, `free` | Proved for any `IsStrengthDisk`. The underlying `free_contDiff` and `free_periodic` hold for every degree. |
| `riccatiOn_of_row_one`, `coeff_shape_four_L`, `row_zero_of_b` | Proved. These supply the algebra for the tilt, selection and time laws. |
| `riccati` | `row_one` |
| `reconstruction` | `reconstructed`, `rows` |
| `hasRows_of_isStrengthDisk` | `row_one`, `reconstructed`, `rows` |
| `QS.RankOneDisk.proof` | `exists_gauged_disk`, `row_one`, `reconstructed`, `rows` |

Below I identify the additional implications I checked in Lean on stdin.
Each used only the three standard axioms. The geometric arguments are
plausibility checks for the remaining obligations.

## Four new open lemmas

**ACCEPTED as open obligations.** Each is a named theorem with `sorry`
as its whole body. The [caller](../../lean-pressure/QS/Proofs/RankOneDisk.lean#L18)
passes the original hypotheses unchanged to the first lemma. Its outputs
`hcov.disk`, `hdiag` and `hbranch` supply all premises of the other three
on the same disk. None assumes [`HasRows`](../../lean-pressure/QS/Defs/PhysicalRankOneRows.lean#L70).

### 1. [`exists_gauged_disk`](../../lean-pressure/QS/Lib/RankDiskPhysical.lean#L31)

This is still a substantial construction. From the filling, core data and
rank-one signature it asks for one scale and one disk satisfying
[`Covers`](../../lean-pressure/QS/Defs/RankOneDisk.lean#L123),
$H_{xy}(0)=0$ and `InV ∨ InL`. It leaves the tilt, jet comparison and
finite curl equations to later steps.

I checked in Lean that these precise inputs give the angular identities
of 03, the signed label for the **given** $\epsilon$ via
[06's `signedLabel`](../../lean-pressure/QS/Proofs/PrimitiveRankLabel.lean#L368),
and an orbit product with Hamiltonian projection, central speed $1/A_0$
in action time and relative defect bounds via 06–07. The construction
still has to use these results.

The [strength coordinate argument](../../rounds/R22/strategy/strategy.tex#L926)
applies because the axial strength gradient is nonzero by the core data.
Integrating the quotient density gives the other coordinate. With
$b_0^2=F_0$ and dilation $d>0$, the signed similarity gives
$g=dA_0/b_0$ and $H=\epsilon d(\Psi-\Psi_0)/A_0$.
The pulled-back magnetic form scales by $d/b_0$, so its fluctuation is
$\rho\,dH$ with $\rho=\epsilon A_0 r_h/b_0$.
The derivatives of the chart and the inverse of its differential are
bounded on a smaller closed disk over one period, allowing the spatial
estimates of 07 to transfer.

After sign normalization the Hessian is positive semidefinite of rank
one. The length factors on $h,b$ are $d,d^{-3}$, so one can normalize
the positive pivot. Centering on $H_y=0$ in V kills $d_3,H_{31}$.
The minimum on that graph gives the pure fourth and fifth degree
conditions. In L the minimum along $x=-ey^2/2$ gives $H_{04}\ge e^2/8$,
and a shear changes $d_3$ by a multiple of $2e$. The radial gauge for
the mean can be restored by a longitude shift after these area changes.
This agrees with the [normalization audit](../X177/result.md#L35) for
either sign and allows constant pressure.

### 2. [`row_one`](../../lean-pressure/QS/Lib/RankDiskPhysical.lean#L99)

This asks for just $R_{10}=0$ at all longitudes given a strength disk
and diagonal gauge. No branch assumption is necessary. At the center
$q=1$, $dq=0$ by normalization and $X_x,X_y$ are perpendicular to $T$
by the pairings. Differentiating $|B/F|^2=1/F$ there fixes their normal
components to $1/k,0$. The area orientation then gives
$X_x=N/k+skL$ and $X_y=kL$.

With $W=B/F$ and $K=k^2$, the difference
$W_x\cdot X_y-W_y\cdot X_x$ has frame contribution $Ks'+2\tau$
and Hamiltonian contribution $Kh+b(Ks^2+1/K)$. The covariant equations
give $2I$ for the same difference. This is precisely the single
physical tilt equation, which remains to be proved.

[The lane's lemma](../../lean-pressure/QS/Lib/RankDiskTilt.lean#L106)
proves the implication from row vanishing to `RiccatiOn`.
I checked the full equivalence in Lean for $K\ne0$ by combining
`row_one_eq` with the two linear coefficient identities. Thus this
reformulation isolates the tilt field of `HasRows`. It leaves the
geometric content of that field open.

### 3. [`reconstructed`](../../lean-pressure/QS/Lib/RankDiskPhysical.lean#L114)

This asks only for the five [jet comparisons](../../lean-pressure/QS/Defs/PhysicalRankOneRows.lean#L61)
in the moving coordinates, through degree four for $q$ and each
displacement component and degree three for $\Lambda$. In each of
degrees one to three, normalization gives $q_i$ before the force equation
gives $\Lambda_i$ with divisor $i+2$. Normalization then gives $q_4$.
Since $H$ vanishes to second order, the right profile derivatives through
order two suffice.
The velocity needs $H$ through degree five.

There is an important dependency in the [suggested induction](result.md#L41).
Besides the listed inputs, use `covariant_x`, `covariant_y` and the
flatness of the fluctuation. The radial pairing determines the tangent
term, the norm determines the normal term and area determines the
binormal term up to $f_m x^m$. In L the recurrence keeps that coefficient.
In V [`selectFree`](../../lean-pressure/QS/Defs/RankOneRows.lean#L69)
already solves a curl column, so identifying the actual $f_m$ requires
more than the three pivots.

To avoid circularity, first use the physical curl on the **trial** shape
`addFree m (before m) f` with the actual coefficient. The change in
column $i=1$ is $-m(m-1)bKf$. I verified in Lean that vanishing of this
trial column implies $f(l)=\mathrm{selectFree}(m,\mathrm{before}(m))(l)$
for $m\ge2$ and $bK(l)\ne0$, using `change_coeff`. This identifies
the recursive shape at each degree without invoking `rows` for a shape
whose agreement is still to be proved. In the other direction I checked
that `Reconstructed.binormal` and `coeff_shape_four_L` alone give the
reported selection equality through degree four in either branch.

### 4. [`rows`](../../lean-pressure/QS/Lib/RankDiskPhysical.lean#L120)

This asks for all nine $R_{mi}=0$ with $2\le m\le4$ and $0\le i<m$.
It takes the same disk and gauge hypotheses as `reconstructed`.
The latter is available to call with those hypotheses. No row or jet
agreement has to be supplied by the caller.

The [description of the curl](result.md#L46) needs a normalization
correction. At fixed longitude let $d_\perp$ differentiate in $x,z$,
with $y=z-sx$. Before truncation, the physical one-form corresponding to
the [frozen residual pair](../../lean-pressure/QS/Defs/RankOneRows.lean#L40)
satisfies

$$
 E_1\,dx+E_2\,dz=(\rho/F)\,d_\perp H,\qquad
 d_\perp E=d_\perp(\rho/F)\wedge d_\perp H .
$$

The expression $d_\perp\rho\wedge d_\perp H$ applies to the fluctuation
before division by $F$. Both curls are flat. I verified in Lean that
`RelativeBounds` at power one and `critical` alone make every
`iteratedFDeriv` of $\rho$ zero at every center point. Transport and
zero mean are unnecessary for this step.

At degree $m$, the next displacement contributes to the pairing only
through the gradient of its tangent component, since $W_0=T$.
The curl kills that gradient before extraction of degree $m-1$.
Thus the cumulative jets suffice even at $m=4$, as in
[X157 §1](../X157/REVIEW.md#L31). I separately checked the L time
law in Lean from $b=0$, $K(l)\ne0$ and just the $i=0$ row at that
degree using `row_zero_of_b`.

## GAPs and frozen statements

M225 reported no mathematical GAP. I found none in the source argument.
The extra inputs to the reconstruction and the factor $1/F$ above
clarify the proof plan. The frozen definitions already provide both.
No frozen statement change was proposed or is needed. The four Lean
obligations remain open.

## Graph evidence

For [f5853066](../../knowledge/graph/f5853066.md), this line covers the
two free identities only. The physical implication remains open.

Lean: QS.RankDisk.freeIdentitiesOn, commit b00cdf8ea04aed88d8ce3ae7cceff70f3984d251, check passed

## Package status

All 73 rows are frozen. The check reports 21 proved and 52 open.
The right column gives the checker's names for all reachable `sorry`
declarations in each open proof.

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
| `QS.CoreActionExtension_witness.proof` | `QS.CoreActionExtension_witness` |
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
| `QS.PeriodicMomentRigidity.proof` | `QS.MomentField.exists_power_rule`, `QS.MomentField.exists_puiseux_order`, `QS.PeriodicMoment.IsMixedArcState.false_of_place_mw` |
| `QS.PeriodicMomentRigidity_witness.proof` | proved |
| `QS.PreferredHelicity.proof` | `QS.PreferredHelicity` |
| `QS.PressureP6Rigidity.proof` | `QS.PressureP6Rigidity` |
| `QS.PressureP6Rigidity_witness.proof` | `QS.PressureP6Rigidity_witness` |
| `QS.PressureRigidity.proof` | `QS.PressureRigidity` |
| `QS.PressureRows.proof` | `QS.PressureRows` |
| `QS.PressureRows_witness.proof` | `QS.PressureRows_witness` |
| `QS.PrimitiveRanks.proof` | proved |
| `QS.PrimitiveRanks_witness.proof` | `QS.PrimitiveRanks_witness` |
| `QS.QuarticRigidity.proof` | `QS.QuarticRigidity` |
| `QS.QuarticRigidity_witness.proof` | `QS.QuarticRigidity_witness` |
| `QS.RadialTransport.proof` | `QS.RadialTransport` |
| `QS.RadialTransport_witness.proof` | `QS.RadialTransport_witness` |
| `QS.RankOneCircle.proof` | `QS.RankOneCircle` |
| `QS.RankOneCircle_witness.proof` | `QS.RankOneCircle_witness` |
| `QS.RankOneDisk.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.reconstructed`, `QS.RankDisk.row_one`, `QS.RankDisk.rows` |
| `QS.RankOneDisk_witness.proof` | `QS.RankOneDisk_witness` |
| `QS.RegularAngularAction.proof` | proved |
| `QS.RegularAngularAction_witness.proof` | proved |
| `QS.ResonantAzimuthal.proof` | `QS.ResonantAzimuthal` |
| `QS.ResonantAzimuthal_witness.proof` | proved |
| `QS.SingularDefectBounds.proof` | proved |
| `QS.SingularDefectBounds_witness.proof` | `QS.SingularDefectBounds_witness` |
| `QS.TransverseKernelRigidity.proof` | `QS.TransverseKernelRigidity` |
| `QS.TransverseKernelRigidity_witness.proof` | `QS.TransverseKernelRigidity_witness` |
| `QS.ZeroHessianCircle.proof` | `QS.MomentField.exists_power_rule`, `QS.MomentField.exists_puiseux_order`, `QS.PeriodicMoment.IsMixedArcState.false_of_place_mw`, `QS.ZeroHessianMoments` |
| `QS.ZeroHessianCircle_witness.proof` | proved |
| `QS.ZeroHessianMoments.proof` | `QS.ZeroHessianMoments` |
| `QS.ZeroHessianMoments_witness.proof` | `QS.ZeroHessianMoments_witness` |
