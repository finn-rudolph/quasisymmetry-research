# M246 proof review · Definite Boozer disk (17)

**ACCEPTED for the reduction. [Statement 17](../../lean-pressure/QS/Statements/DefiniteBoozerDisk.lean#L12) remains open in Lean.**
The only missing proof is `QS.DefiniteDisk.exists_local_disk`. It must construct
smooth local coordinates for the prescribed action and establish both Boozer
forms through the axis. The lane proved the steps from such a chart to the
normalized disk with complete small leaves. The [separate witness](../../lean-pressure/QS/Proofs/DefiniteBoozerDisk_witness.lean#L5)
remains a stub outside this assignment.

## Check

I ran `SW_CORES=2-3 SW_MEM_GB=4 SW_TIMEOUT=3600 swarm/sw lean-pressure M246 check.sh`
in the clean worktree at `cce3bba38ea7112965c4eb44bdc90e1b0fc847f4`.
**PASS**, exit 0, in the 4096 MiB scope. No comparator was requested or run.

| Check | Result |
|---|---|
| Register and hashes | 174 rows, 136 frozen, 680 project files. All frozen hashes matched. |
| Forbidden constructs | 0 hits |
| Build including tests | Exit 0. Across the package 59 declarations use `sorry` directly. |
| Axioms | 12,305 declarations outside tests. The check allows `propext`, `Quot.sound` and `Classical.choice`, plus `sorryAx` in proofs and library modules during development. |

Relative to launch `9dcda0f`, the Lean changes replace the proof stub for 17
and add 14 `DefiniteDisk*` proof modules. Of the 446 declarations in these
15 modules, 442 are free of `sorryAx`. The other four form one chain, from
[`exists_local_disk` through `exists_raw_core`](../../lean-pressure/QS/Proofs/DefiniteDiskConstruction.lean#L36)
to [`exists_raw_disk`](../../lean-pressure/QS/Proofs/DefiniteDiskLeaves.lean#L233)
and [`QS.DefiniteBoozerDisk.proof`](../../lean-pressure/QS/Proofs/DefiniteBoozerDisk.lean#L21).

## What is proved

Each row is proved under its stated hypotheses. Names are in `QS.DefiniteDisk`.

| Declarations | Result |
|---|---|
| [`exists_oriented_chart`](../../lean-pressure/QS/Proofs/DefiniteDiskOrient.lean#L134), [`speed_zero_sign` and `exists_local_chart`](../../lean-pressure/QS/Proofs/DefiniteDiskTransverse.lean#L58) | Given the chart, obtain positive $g,S$, then $\epsilon w(0)>0$ from the definite Hessian and $w\ne0$ on a smaller interval. |
| [`isLocalDisk_normalized`](../../lean-pressure/QS/Proofs/DefiniteDiskChart.lean#L195), [`exists_linear`](../../lean-pressure/QS/Proofs/DefiniteDiskRotate.lean#L341) | Choose arclength, recover the strength and $I=2\psi J$, and rotate to $db(0)=\kappa\,du$ with $\kappa>0$. |
| [`isRawDisk_of_local` and `rawCore_of_local`](../../lean-pressure/QS/Proofs/DefiniteDiskLocal.lean#L457) | Recover the disk and core data in the original units, including the whole axis, curvature, generator, primitive differential and sign. |
| [`exists_leaves`](../../lean-pressure/QS/Proofs/DefiniteDiskLeaves.lean#L72) | Given `IsRawDisk` and `RawCore`, shrink the flux interval to obtain an increasing bijection onto an initial label interval and equality with each **entire** leaf. |
| [`isEquilibrium_scale`](../../lean-pressure/QS/Proofs/DefiniteDiskEquilibrium.lean#L96), [`isBoozerDisk_scaled`](../../lean-pressure/QS/Proofs/DefiniteDiskNormal.lean#L111), [`coversCore_scaled`](../../lean-pressure/QS/Proofs/DefiniteDiskCover.lean#L79) | Transfer equilibrium, disk and covering data to the new units. With $m=b(0)$, $e=\kappa/\sqrt m$, $r=\kappa/m$, one has $e^2/m=r^2$ and $\kappa/(rm)=1$. |

## Verdict on the new `sorry`

**Accept as a precise, plausible, smaller obligation.** [`exists_local_disk`](../../lean-pressure/QS/Proofs/DefiniteDiskConstruction.lean#L36)
has exactly the input quantifiers and hypotheses of 17. Its only caller,
`exists_raw_core`, supplies them directly. Both signs and constant pressure
are allowed. The whole body is `sorry`.

[`IsBoozerChart`](../../lean-pressure/QS/Proofs/DefiniteDiskLocal.lean#L53)
asks for a positive flux interval, a smooth map into $U$ with exactly the
longitude fibers modulo $2\pi g$, one base point on $\Gamma$, and
$X(l+gt,z)=\Phi_t(X(l,z))$ for every $t$. It requires smooth $\beta$ on the
chart, smooth $G,J,\omega,p_{\rm phys}$ up to zero flux, the pressure row,
$B(X)=W/S$ and all three covariant components. The chart leaves `b` and `I`
unconstrained. It also leaves orientation, arclength, the strength
normalization, the signed primitive relation and the full leaf correspondence
to the checked steps above.

Working in the original units adds no hidden restriction. As a check, given
a normalized disk with scales $m,e$, take $r=e/\sqrt m$ and pull it back by
$X(l,z)=X'(el,rz)/e$, $g=g'/e$, $\delta=\delta'/r^2$. Then $S=S'/m$
and $W=W'$ at corresponding points if $\omega=e\omega'$. The covariant
rows give $G=mG'$, $J=eJ'$ and $\beta=e\beta'$, and pressure scales back by
$m^2$. This inverse calculation only checks the scope of the obligation.

### Why the local construction is plausible

I checked the signs and center conditions against [X162 §4](../X162/geometry.md#4-a-direct-definite-boozer-disk)
and [X164 §3](../X164/audit.md#3-the-definite-case-and-all-rational-plateaus).
One can take $g=1$ at this stage.

1. On a transverse [product section](../../lean-pressure/QS/Proofs/CoreActionSlice.lean#L260)
   the signed Hessian is positive definite since it kills $K$ and is positive on
   $K^\perp$ after multiplication by $\epsilon$. Use Morse coordinates with
   $\tau=\epsilon(\Psi-\Psi_0)=|z|^2/2$. The [signed label](../../lean-pressure/QS/Proofs/PrimitiveRankLabel.lean#L368)
   already gives smooth profiles for $A=B\cdot K$ and $p$ in $\tau$ near the core.
2. Put $F=|B|^2$, $Y=B/F$. Then $\iota_Y\iota_K(F\Omega)=-d\Psi$.
   After averaging the positive area density to $J_d(\tau)$ and shifting the
   longitude, $Y=Q(\tau)\partial_\phi+\nu(\tau)\partial_\theta$ with
   $\nu=\epsilon/J_d$ and $Q(0)=1/A_0>0$. The first change has positive
   angular derivative $j/J_d$ for original density $j$. The second adds a
   smooth function of the disk point to $\phi$. These changes preserve the
   action and its fibers. With $l=\phi$,
   $d\psi=J_d Q\,d\tau$ and $\omega=\nu/Q$, this gives
   $\iota_B\Omega=d\psi\wedge(d\theta-\omega\,dl)$, the required $W/S$
   in the $u,v,l$ orientation. The positive smooth ratio $\psi/\tau$ at zero
   gives a regular Cartesian radius change.
3. Pairing $B^\flat$ with $K$ and $Y$ gives $G=A$ and $I=(1-AQ)/\nu$,
   so $I(0)=0$. Thus $J=I/(2\psi)$ extends smoothly. After removing
   $G\,dl+J(u\,dv-v\,du)$, the smooth remainder $a\,du+c\,dv$ satisfies
   $uc=va$. Hence $a$ vanishes on $u=0$ and $c$ on $v=0$. Smooth division
   by the respective coordinates gives two quotients agreeing on the dense
   set $uv\ne0$, hence one smooth $\beta$ through the axis.

This is a plausibility check. Formalizing the coordinate changes and the
smooth divisions with parameters remains part of the open lemma.
The [lane's list of missing tools](result.md#L38) overlooks some existing
ingredients. [`even_profile`](../../lean-pressure/QS/Proofs/PrimitiveRankProfile.lean#L210)
applies on a diameter with $\varphi(r)=r^2/2$ to a smooth rotation invariant
function. [`hasDerivAt_weighted_shift`](../../lean-pressure/QS/Lib/PeriodicMean.lean#L46)
gives the angular derivative of the weighted integral for a zero mean source.
[`contDiffOn_paramIntegral_infty`](../../lean-pressure/QS/Lib/ParametricIntegral.lean#L96)
supplies parameter smoothness after rescaling integration to $[0,1]$.
All three pass the axiom audit without `sorryAx`.

## GAPs and frozen statements

The lane reported no mathematical GAP. I found none in the reduction.
No changes to frozen statements were proposed or made.

**Correction to [result.md, lines 125–126](result.md#L125).** The action time
$t$ stays fixed. The longitude and its speed both scale by $e$. For $T(x)=ex$,
[`CoversCore`](../../lean-pressure/QS/Defs/DiskScaling.lean#L43) and
[the scaling lemmas](../../lean-pressure/QS/Proofs/DefiniteDiskCover.lean#L69) give
$$
\Phi'_t(Tx)=T(\Phi_t x),\qquad
\Psi'(Tx)=\frac{e^2}{m}\Psi(x)=r^2\Psi(x).
$$
The new level $h$ is the dilation of the original level $h/r^2$, with label
$t_{\rm old}(h/r^2)$. The Lean proof implements these transformations correctly.

## Graph evidence

These lines support the indicated implications for [75fd8d98](../../knowledge/graph/75fd8d98.md)
and [b29712d1](../../knowledge/graph/b29712d1.md). Each requires the input
chart or raw disk specified above. Statement 17 has no unconditional Lean evidence yet.

Lean: QS.DefiniteDisk.speed_zero_sign, commit cce3bba38ea7112965c4eb44bdc90e1b0fc847f4, check passed

Lean: QS.DefiniteDisk.exists_linear, commit cce3bba38ea7112965c4eb44bdc90e1b0fc847f4, check passed

Lean: QS.DefiniteDisk.exists_leaves, commit cce3bba38ea7112965c4eb44bdc90e1b0fc847f4, check passed

Lean: QS.DefiniteDisk.isBoozerDisk_scaled, commit cce3bba38ea7112965c4eb44bdc90e1b0fc847f4, check passed

Lean: QS.DefiniteDisk.coversCore_scaled, commit cce3bba38ea7112965c4eb44bdc90e1b0fc847f4, check passed

## Full check status

All 88 rows are frozen. The audit reports 33 proved (10 statements and 23
witnesses) and 55 open. Names in the right column follow the checker's
convention of dropping the final `.proof` on a direct stub.

<details>
<summary>All statements and witnesses at the reviewed commit</summary>

| Frozen declaration | Proved or named `sorry` dependencies |
|---|---|
| `QS.ActiveClockField.proof` | `QS.ActiveClockField` |
| `QS.ActiveClockField_witness.proof` | `QS.ActiveClockField_witness` |
| `QS.AngularDefect.proof` | proved |
| `QS.AngularDefect_witness.proof` | proved |
| `QS.AngularRigidity.proof` | `QS.CircleRotation`, `QS.DefiniteCircle`, `QS.NonzeroPairingJoin`, `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.reconstructed`, `QS.RankDisk.row_one`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row20_identity`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row32_identity`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants`, `QS.ZeroMoment.first_moment`, `QS.ZeroMoment.second_moment`, `QS.ZeroPairingJoin` |
| `QS.AngularRigidity_witness_resonant.proof` | proved |
| `QS.AngularRigidity_witness_varying.proof` | proved |
| `QS.AxialStrength.proof` | proved |
| `QS.AxialStrength_witness.proof` | proved |
| `QS.BinormalKernelRotation.proof` | `QS.BinormalKernelRotation` |
| `QS.BinormalKernelRotation_witness.proof` | proved |
| `QS.BinormalMixedRigidity.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.reconstructed`, `QS.RankDisk.row_one`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row20_identity`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row32_identity`, `QS.RankMixed.row4_reduced` |
| `QS.BinormalMixedRigidity_witness.proof` | `QS.BinormalMixedRigidity_witness` |
| `QS.BinormalSliceRigidity.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.reconstructed`, `QS.RankDisk.row_one`, `QS.RankDisk.rows`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes` |
| `QS.BinormalSliceRigidity_witness.proof` | `QS.BinormalSliceRigidity_witness` |
| `QS.BinormalTraceRotation.proof` | `QS.BinormalTraceRotation` |
| `QS.BinormalTraceRotation_witness.proof` | proved |
| `QS.CircleRotation.proof` | `QS.CircleRotation` |
| `QS.CircleRotation_witness.proof` | proved |
| `QS.ClockCurveExclusion.proof` | `QS.ClockCurveExclusion` |
| `QS.ClockCurveExclusion_witness.proof` | `QS.ClockCurveExclusion_witness` |
| `QS.ClosedFrenetCircle.proof` | proved |
| `QS.ClosedFrenetCircle_witness.proof` | proved |
| `QS.CoreActionExtension.proof` | proved |
| `QS.CoreActionExtension_witness.proof` | proved |
| `QS.CubicFirstExclusion.proof` | `QS.CubicFirstExclusion` |
| `QS.CubicFirstExclusion_witness.proof` | `QS.CubicFirstExclusion_witness` |
| `QS.DefiniteBoozerDisk.proof` | `QS.DefiniteDisk.exists_local_disk` |
| `QS.DefiniteBoozerDisk_witness.proof` | `QS.DefiniteBoozerDisk_witness` |
| `QS.DefiniteCircle.proof` | `QS.DefiniteCircle` |
| `QS.DefiniteCircle_witness.proof` | `QS.DefiniteCircle_witness` |
| `QS.ForceFreeProfile.proof` | `QS.CircleRotation`, `QS.DefiniteCircle`, `QS.NonzeroPairingJoin`, `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.reconstructed`, `QS.RankDisk.row_one`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row20_identity`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row32_identity`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants`, `QS.ZeroMoment.first_moment`, `QS.ZeroMoment.second_moment`, `QS.ZeroPairingJoin` |
| `QS.ForceFreeProfile_witness.proof` | proved |
| `QS.FormalRotation.proof` | `QS.FormalRotation` |
| `QS.FormalRotation_witness.proof` | proved |
| `QS.IndependentClockDimension.proof` | `QS.IndependentClockDimension` |
| `QS.IndependentClockDimension_witness.proof` | `QS.IndependentClockDimension_witness` |
| `QS.IndependentClockExclusion.proof` | `QS.IndependentClockExclusion` |
| `QS.IndependentClockExclusion_witness.proof` | `QS.IndependentClockExclusion_witness` |
| `QS.JointBoozerAtlas.proof` | proved |
| `QS.JointBoozerAtlas_witness.proof` | proved |
| `QS.MagneticTimeAnalytic.proof` | proved |
| `QS.MagneticTimeAnalytic_witness.proof` | proved |
| `QS.NonzeroPairingJoin.proof` | `QS.NonzeroPairingJoin` |
| `QS.NonzeroPairingJoin_witness.proof` | proved |
| `QS.ParticularAlgebraicity.proof` | `QS.ParticularAlgebraicity` |
| `QS.ParticularAlgebraicity_witness.proof` | `QS.ParticularAlgebraicity_witness` |
| `QS.ParticularConics.proof` | `QS.ParticularConics` |
| `QS.ParticularConics_witness.proof` | `QS.ParticularConics_witness` |
| `QS.ParticularPlaces.proof` | `QS.ParticularPlaces` |
| `QS.ParticularPlaces_witness.proof` | `QS.ParticularPlaces_witness` |
| `QS.PeriodicMomentRigidity.proof` | proved |
| `QS.PeriodicMomentRigidity_witness.proof` | proved |
| `QS.PreferredHelicity.proof` | `QS.PreferredHelicity` |
| `QS.PressureP6Rigidity.proof` | `QS.PressureP6Rigidity` |
| `QS.PressureP6Rigidity_witness.proof` | `QS.PressureP6Rigidity_witness` |
| `QS.PressureRigidity.proof` | `QS.CircleRotation`, `QS.DefiniteCircle`, `QS.NonzeroPairingJoin`, `QS.PreferredHelicity`, `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.reconstructed`, `QS.RankDisk.row_one`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row20_identity`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row32_identity`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants`, `QS.ZeroMoment.first_moment`, `QS.ZeroMoment.second_moment`, `QS.ZeroPairingJoin` |
| `QS.PressureRows.proof` | `QS.PressureRows` |
| `QS.PressureRows_witness.proof` | `QS.PressureRows_witness` |
| `QS.PrimitiveRanks.proof` | proved |
| `QS.PrimitiveRanks_witness.proof` | proved |
| `QS.PropagateRotation.proof` | `QS.NonzeroPairingJoin`, `QS.ZeroPairingJoin` |
| `QS.PropagateRotation_witness.proof` | proved |
| `QS.QuarticRigidity.proof` | `QS.QuarticRigidity` |
| `QS.QuarticRigidity_witness.proof` | `QS.QuarticRigidity_witness` |
| `QS.RadialTransport.proof` | `QS.RadialTransport` |
| `QS.RadialTransport_witness.proof` | `QS.RadialTransport_witness` |
| `QS.RankOneCircle.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.reconstructed`, `QS.RankDisk.row_one`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row20_identity`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row32_identity`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants` |
| `QS.RankOneCircle_witness.proof` | `QS.RankOneCircle_witness` |
| `QS.RankOneDisk.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.reconstructed`, `QS.RankDisk.row_one`, `QS.RankDisk.rows` |
| `QS.RankOneDisk_witness.proof` | `QS.RankOneDisk_witness` |
| `QS.RegularAngularAction.proof` | proved |
| `QS.RegularAngularAction_witness.proof` | proved |
| `QS.ResonantAzimuthal.proof` | `QS.ResonantAzimuthal` |
| `QS.ResonantAzimuthal_witness.proof` | proved |
| `QS.SingularDefectBounds.proof` | proved |
| `QS.SingularDefectBounds_witness.proof` | proved |
| `QS.TransverseKernelRigidity.proof` | `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants` |
| `QS.TransverseKernelRigidity_witness.proof` | `QS.TransverseKernelRigidity_witness` |
| `QS.ZeroHessianCircle.proof` | `QS.ZeroMoment.first_moment`, `QS.ZeroMoment.second_moment` |
| `QS.ZeroHessianCircle_witness.proof` | proved |
| `QS.ZeroHessianMoments.proof` | `QS.ZeroMoment.first_moment`, `QS.ZeroMoment.second_moment` |
| `QS.ZeroHessianMoments_witness.proof` | `QS.ZeroMomentExample.exists_meridianLabel` |
| `QS.ZeroHessianRotation.proof` | `QS.ZeroHessianRotation` |
| `QS.ZeroHessianRotation_witness.proof` | proved |
| `QS.ZeroHessianRotation_witness_quartic.proof` | `QS.ZeroMomentExample.exists_meridianLabel` |
| `QS.ZeroPairingJoin.proof` | `QS.ZeroPairingJoin` |
| `QS.ZeroPairingJoin_witness.proof` | proved |

</details>
