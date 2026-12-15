# X204 proof review · Transverse kernel invariants (13)

**ACCEPTED for the constant-curvature theorem and the conditional moving reduction.**
[`QS.RankTransverse.constantInvariants`](../../lean-pressure/QS/Proofs/RankTransverseOpen.lean#L23)
is proved. [`movingInvariants`](../../lean-pressure/QS/Proofs/RankTransverseOpen.lean#L19)
and [`QS.TransverseKernelRigidity.proof`](../../lean-pressure/QS/Proofs/TransverseKernelRigidity.lean#L11)
remain open on exactly the seven `QS.RankTransverse.V.Path` lemmas reviewed below.
The witness remains a separate, unchanged `sorry`.

## Check at the requested commit

**PASS**, exit 0 at `4405d8bcc67e7d2f1eb3bf3782a9aa0285c7d586` on 15 December 2026.
The run took 27 min 21 s including the shared queues. No comparator was requested or run.

```sh
SW_CORES=8-11 SW_MEM_GB=4 SW_TIMEOUT=3600 timeout 13200 flock swarm/.state/pressure-slot-1.lock swarm/sw lean-pressure X204 check.sh
```

| Check | Result |
|---|---|
| Register and hashes | 174 rows, 1,125 project files, all 136 frozen hashes matched |
| Forbidden constructs | 0 hits |
| Build including tests | Exit 0, 9,648 jobs, 49 declarations using `sorry` directly across the package |
| Axiom audit | 44,001 declarations outside tests. Only `Classical.choice`, `Quot.sound`, `propext` and the development allowance for `sorryAx` in proofs and libraries |

The pressure sources were clean. Relative to launch `483ce1e`, X204 added 185
`TransverseInv*` proof modules and replaced the bodies of the two local theorems
in `RankTransverseOpen`. The [specifications](../../lean-pressure/QS/Proofs/RankTransverseSpec.lean#L46)
are unchanged. In the checker's axiom output for those 186 modules, 26,332 of
26,350 declarations are free of `sorryAx`. The other 18 consist of the seven new
lemmas and eleven declarations that use them directly or transitively.

## What is proved

Write $K=k^2$, $X=-s$, $L=p-X=Dk/k$, $T=\tau-I+1/K$ and $G=p^2+T^2$.
The local inputs are smooth real data on the line with $k>0$ in
[gauge V](../../lean-pressure/QS/Defs/RankOneSources.lean#L34), with the tilt
equation, [six solved rows](../../lean-pressure/QS/Defs/RankOneRows.lean#L110)
and $G>0$ on a nonempty open interval. Neither local specification assumes a
period. Names in this table are relative to `QS.RankTransverse`.

| Declaration | Verdict and scope |
|---|---|
| `constantInvariants` | **Proved** with just the three standard axioms. If $Dk=0$ on the interval, $T=\tau-I+1/k^2$ is constant on a nonempty open subinterval. The [construction](../../lean-pressure/QS/Proofs/TransverseInvAssemble.lean#L67) takes the original interval. |
| `V.Flow.correct`, `V.Germ.path`, `V.Correct.constant`, `V.formalConstant` | **Proved.** The V reduction, construction of the moving path and fixed-curvature argument carry no open dependencies. |
| `V.Flow.algebraic`, `V.curve_power`, `V.Path.unit_test` | **Proved implications.** Algebraicity of the norm and tilt suffices for the state and the curve power rule under the stated hypotheses. Given `PlaceData` at $o(K)=0$, the finite nonzero curvature test proves $X,p,T$ regular. Obtaining `PlaceData` from `Path` still uses both algebraicity lemmas. |
| `V.finite_of_tests`, `V.end_dichotomy`, `V.Path.oriented`, `V.Path.tilt_lift`, `V.Common.conclusion`, `V.glue_repeated`, `V.moving_of_formal` | **Proved implications** with the local tests, expansion data or formal alternatives explicit where needed. |
| `V.Path.algebraic`, `V.Path.place`, `V.Path.at_end`, `V.Path.ordinary` | Open on `norm_algebraic` and `tilt_algebraic`. |
| `V.Path.zero_test`, `V.Path.bounded_test`, `V.Path.unbounded_test` | With place data supplied, these depend respectively on `zero_bounds`, `bounded_decay`, and the pair `fast_test`, `linear_test`. |
| `V.Path.common` | Open on `lift_test` and both algebraicity lemmas through `at_end`. |
| `V.Path.conclusion`, `V.formalMoving`, `movingInvariants` | **Open on all seven.** When $DK\ne0$ throughout the interval, the smooth target is a subinterval with constant $KX^2+1/K$ and $KXp+T$, or $(DK)^2=(K-r)^2(\alpha K+\beta)$ for real $r,\alpha,\beta$. |

The checker's dependency traversal for 13 reaches all seven through the moving
branch. `QS.RankOneCircle.proof`, `QS.AngularRigidity.proof`,
`QS.ForceFreeProfile.proof` and `QS.PressureRigidity.proof` inherit them along
with other open obligations listed in the full table.

## Seven new open lemmas

**All seven are precise, plausible and acceptable as open obligations.** Each is a named theorem with
a whole proof of `sorry`. Each isolates a smaller mathematical step. None assumes
a local invariant, a cubic law or periodic rigidity. The main work left in the
first two is substantial even though their conclusions are short.

### What the callers supply

[`Path`](../../lean-pressure/QS/Proofs/TransverseInvPath.lean#L22) comes from
a [real formal germ](../../lean-pressure/QS/Proofs/TransverseInvSystem.lean#L54)
in $\mathbb C((x))$. The constant terms of $K,G$ are positive, $DK\ne0$
as a series, and $D$ is formal differentiation. The hypotheses include
$DK=2KL$, $DX=X^2+2T/K-1/K^2$, all six rows in gauge V, the corrected
$Q,C,M,N$ and closure of the seven-generator field under $D$.
`On.germ` and `Germ.path` supply these inputs at moving Taylor centers.
Here $J^2=-1$ gives either choice of $i$, and
[`z.base J`](../../lean-pressure/QS/Proofs/TransverseInvCurve.lean#L27)
is $\mathbb R(J,K)=\mathbb C(K)$. Passing between $k$ and $K$ preserves
algebraicity since $k^2=K$.

1. [`Path.norm_algebraic`](../../lean-pressure/QS/Proofs/TransverseInvPath.lean#L45)
   **Accept.** Asks only that $G$ be algebraic over this base.
   [X157's generic pole argument](../X157/algebraic.md#L191) is plausible here
   even for formal germs. The field gives a prime ideal of relations by
   evaluation and the differential flow gives invariance. Also, the
   [polar system](../X157/algebraic.md#L25) is regular at the initial data
   since $K,G$ are units. Formal uniqueness there identifies its series with
   the Taylor series of the local analytic solution. This step cannot take
   the one-variable power rule for granted.
2. [`Path.tilt_algebraic`](../../lean-pressure/QS/Proofs/TransverseInvPath.lean#L49)
   **Accept.** Takes the preceding algebraicity of $G$ and asks for that of
   $X$. [X157](../X157/algebraic.md#L288) treats the signed cancellations
   and the case of algebraic $p,T$. `Path.algebraic` supplies the norm
   hypothesis directly. The remaining conic step is separate. With
   $E=D/L$, the Riccati equation expresses $T$ as affine in $p$ over
   algebraic coefficients. Substitution in $p^2+T^2=G\ne0$ gives a nonzero
   polynomial, as used in `Flow.algebraic`.

For the next four lemmas [`Path.at_end`](../../lean-pressure/QS/Proofs/TransverseInvPath.lean#L62)
supplies [`PlaceData`](../../lean-pressure/QS/Proofs/TransverseInvPlaceData.lean#L24)
from those steps. The order $o$ is rational-valued and trivial on nonzero real
constants. Bounds include the zero element. Since $o(K)\ne0$, the restriction
to the curve is nontrivial, and `speed_order` gives $o(L)=-\theta$.
The cases below exhaust the two ends. In the
[X157 conventions](../X157/disk.md#L190), $d=2-e$, $B_*=j/3$ and
[$c_{30}=H_{22}/3$](../X157/vcheck.txt#L3) because $d_3=0$.

3. [`Path.zero_bounds`](../../lean-pressure/QS/Proofs/TransverseInvTests.lean#L33)
   **Accept.** At $o(K)>0$, $G$ is regular and either
   $\theta\le o(K)$ with $KX=J'+O(K)$ for some $(J')^2=-1$, or
   $e=0$ and $G$ has strictly positive order. These are the speed bound
   $L=O(1/K)$ and the [zero-place estimates](../X157/poles.md#L143),
   retaining the $d=2$ small-residue exception. The sign is free at each
   place. `zero_test` derives the component bounds by drift.
   `finite_of_tests` handles the exception globally using regularity of $G$.
4. [`Path.bounded_decay`](../../lean-pressure/QS/Proofs/TransverseInvTests.lean#L45)
   **Accept.** At $o(K)<0$ with $X,L$ regular, both orders are at least
   $-o(K)/2$, exactly the $O(1/k)$ part of [X157 (B)](../X157/bounded.md#L3).
   The [matched powers](../X157/bounded.md#L150) can use `row42`, `row40`
   and $H_{40}=0\Rightarrow H_{50}=0$ from `h.system`.
   `bounded_test` obtains regular $T$ and $H_{22}=e/4$ separately.
5. [`Path.fast_test`](../../lean-pressure/QS/Proofs/TransverseInvTests.lean#L56)
   **Accept.** At a pole of $K$ with regular $X$ and a pole of $L$,
   [the speed comparison](../X157/poles.md#L133) gives
   $\theta=-o(K)/2$. [X157 (F1)](../X157/fast.md#L3) gives regular $T$,
   vanishing $X$ and $d\in\{0,-7/8\}$, hence $e\in\{2,23/8\}$.
   `unbounded_test` uses `fast_tilt` for the stronger $O(k^{-3})$ bound.
6. [`Path.linear_test`](../../lean-pressure/QS/Proofs/TransverseInvTests.lean#L62)
   **Accept.** At a pole of both $K$ and $X$, it asks for
   [`LinearEnd`](../../lean-pressure/QS/Proofs/TransverseInvEnds.lean#L47).
   After the [exponent tests](../X157/poles.md#L149) and
   [mixed-spin exclusion](../X157/linear.md#L42), the residue $y$ of $X^2/K$
   and $H_{22}/3$ form one of the pairs $(-1/9,79/162)$ or
   $(5/583,2414751/679778)$. With $g=4y$ the source's $d=8+20g$ gives
   $e=-6-80y$. These profile values let `end_dichotomy` force a single
   $y$ at every pole of $K$ if a linear end occurs.
7. [`Path.lift_test`](../../lean-pressure/QS/Proofs/TransverseInvTests.lean#L75)
   **Accept.** [`Path.conclusion`](../../lean-pressure/QS/Proofs/TransverseInvMoving.lean#L34)
   gets `Moving` from the finite-place results and `AllLinear` from the end
   dichotomy. `moving_pole` gives a pole of nonconstant $K$.
   [`Path.oriented`](../../lean-pressure/QS/Proofs/TransverseInvRoot.lean#L64)
   supplies $v^2=yK$ with $X/v$ of residue one, fixing the sign locally.
   The lemma asks for one set of real coefficients common to all such ends.
   With $z=1/v$, write $U=zT$, $V=zL$ and $\mathsf X=zX$ as in
   [X157's lifts](../X157/linear.md#L20). Then
   $K(T-t)=(U-tz)/(yz^3)$ and $K(p-2X)=(V-\mathsf X)/(yz^3)$.
   The common expansions through degree four, with fractional powers
   excluded, therefore give precisely the two
   [`Three`](../../lean-pressure/QS/Proofs/TransverseInvLift.lean#L22)
   bounds $av+b+c/v+O(v^{-2})$ and $d'v+e'+f/v+O(v^{-2})$.
   In particular $ya=U_2$ is $-j/3$ or $1821j/(3\cdot3203)$.
   The order-two $N$ identities agree with the [source calculation](../X157/linear_check.txt),
   $(I+t)(379I+131t)=0$ or $(I+t)(973973I+9943617t)=0$, respectively.
   `Path.common` recovers the tilt coefficient $yd'/2$ separately.
   The global argument producing
   the repeated-root law is outside this obligation.

## GAPs and frozen statements

The lane reported no mathematical GAP. I found none in the statement
comparisons or in the use of the seven obligations. The [lane's cutoff](result.md#L135)
was a verification timeout. The fixed-curvature proof takes a pole over the
constants of the derivation and avoids the moving-curve hypotheses. No
frozen change was proposed or made. The inherited comment in
[`TransverseKernelRigidity.lean`](../../lean-pressure/QS/Proofs/TransverseKernelRigidity.lean#L9)
still calls both steps open. Only the moving step remains open.

## Graph evidence

For [59416ee3](../../knowledge/graph/59416ee3.md), these lines cover the local
constant-curvature result, the corrected V reduction, and the finite nonzero
curvature test with its place hypotheses. The full periodic theorem remains
open in Lean.

Lean: QS.RankTransverse.constantInvariants, commit 4405d8bcc67e7d2f1eb3bf3782a9aa0285c7d586, check passed

Lean: QS.RankTransverse.V.Flow.correct, commit 4405d8bcc67e7d2f1eb3bf3782a9aa0285c7d586, check passed

Lean: QS.RankTransverse.V.Path.unit_test, commit 4405d8bcc67e7d2f1eb3bf3782a9aa0285c7d586, check passed

## Full pressure status table

All 88 entries are frozen. **45 proved, 43 open.** The table uses the full
names from the audit's `PROOF` records, retaining the final `.proof` where
the printed summary shortens a direct placeholder to the statement name.

<details>
<summary>All statements and witnesses at 4405d8b</summary>

| Declaration | Proved or named `sorry` dependencies |
|---|---|
| `QS.ActiveClockField.proof` | `QS.ActiveClockField.proof` |
| `QS.ActiveClockField_witness.proof` | `QS.ActiveClockField_witness.proof` |
| `QS.AngularDefect.proof` | proved |
| `QS.AngularDefect_witness.proof` | proved |
| `QS.AngularRigidity.proof` | `QS.DefiniteCircle.proof`, `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.V.Path.bounded_decay`, `QS.RankTransverse.V.Path.fast_test`, `QS.RankTransverse.V.Path.lift_test`, `QS.RankTransverse.V.Path.linear_test`, `QS.RankTransverse.V.Path.norm_algebraic`, `QS.RankTransverse.V.Path.tilt_algebraic`, `QS.RankTransverse.V.Path.zero_bounds`, `QS.ZeroHessianRotation.proof`, `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.AngularRigidity_witness_resonant.proof` | proved |
| `QS.AngularRigidity_witness_varying.proof` | proved |
| `QS.AxialStrength.proof` | proved |
| `QS.AxialStrength_witness.proof` | proved |
| `QS.BinormalKernelRotation.proof` | proved |
| `QS.BinormalKernelRotation_witness.proof` | proved |
| `QS.BinormalMixedRigidity.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row4_reduced` |
| `QS.BinormalMixedRigidity_witness.proof` | `QS.BinormalMixedRigidity_witness.proof` |
| `QS.BinormalSliceRigidity.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.rows`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes` |
| `QS.BinormalSliceRigidity_witness.proof` | `QS.BinormalSliceRigidity_witness.proof` |
| `QS.BinormalTraceRotation.proof` | proved |
| `QS.BinormalTraceRotation_witness.proof` | proved |
| `QS.CircleRotation.proof` | `QS.ZeroHessianRotation.proof` |
| `QS.CircleRotation_witness.proof` | proved |
| `QS.ClockCurveExclusion.proof` | `QS.ClockCurveExclusion.proof` |
| `QS.ClockCurveExclusion_witness.proof` | `QS.ClockCurveExclusion_witness.proof` |
| `QS.ClosedFrenetCircle.proof` | proved |
| `QS.ClosedFrenetCircle_witness.proof` | proved |
| `QS.CoreActionExtension.proof` | proved |
| `QS.CoreActionExtension_witness.proof` | proved |
| `QS.CubicFirstExclusion.proof` | `QS.CubicFirstExclusion.proof` |
| `QS.CubicFirstExclusion_witness.proof` | `QS.CubicFirstExclusion_witness.proof` |
| `QS.DefiniteBoozerDisk.proof` | proved |
| `QS.DefiniteBoozerDisk_witness.proof` | `QS.DefiniteBoozerDisk_witness.proof` |
| `QS.DefiniteCircle.proof` | `QS.DefiniteCircle.proof` |
| `QS.DefiniteCircle_witness.proof` | `QS.DefiniteCircle_witness.proof` |
| `QS.ForceFreeProfile.proof` | `QS.DefiniteCircle.proof`, `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.V.Path.bounded_decay`, `QS.RankTransverse.V.Path.fast_test`, `QS.RankTransverse.V.Path.lift_test`, `QS.RankTransverse.V.Path.linear_test`, `QS.RankTransverse.V.Path.norm_algebraic`, `QS.RankTransverse.V.Path.tilt_algebraic`, `QS.RankTransverse.V.Path.zero_bounds`, `QS.ZeroHessianRotation.proof`, `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.ForceFreeProfile_witness.proof` | proved |
| `QS.FormalRotation.proof` | proved |
| `QS.FormalRotation_witness.proof` | proved |
| `QS.IndependentClockDimension.proof` | `QS.IndependentClockDimension.proof` |
| `QS.IndependentClockDimension_witness.proof` | `QS.IndependentClockDimension_witness.proof` |
| `QS.IndependentClockExclusion.proof` | `QS.IndependentClockExclusion.proof` |
| `QS.IndependentClockExclusion_witness.proof` | `QS.IndependentClockExclusion_witness.proof` |
| `QS.JointBoozerAtlas.proof` | proved |
| `QS.JointBoozerAtlas_witness.proof` | proved |
| `QS.MagneticTimeAnalytic.proof` | proved |
| `QS.MagneticTimeAnalytic_witness.proof` | proved |
| `QS.NonzeroPairingJoin.proof` | proved |
| `QS.NonzeroPairingJoin_witness.proof` | proved |
| `QS.ParticularAlgebraicity.proof` | `QS.ParticularAlgebraicity.proof` |
| `QS.ParticularAlgebraicity_witness.proof` | `QS.ParticularAlgebraicity_witness.proof` |
| `QS.ParticularConics.proof` | `QS.ParticularConics.proof` |
| `QS.ParticularConics_witness.proof` | `QS.ParticularConics_witness.proof` |
| `QS.ParticularPlaces.proof` | `QS.ParticularPlaces.proof` |
| `QS.ParticularPlaces_witness.proof` | `QS.ParticularPlaces_witness.proof` |
| `QS.PeriodicMomentRigidity.proof` | proved |
| `QS.PeriodicMomentRigidity_witness.proof` | proved |
| `QS.PreferredHelicity.proof` | proved |
| `QS.PressureP6Rigidity.proof` | `QS.PressureP6Rigidity.proof` |
| `QS.PressureP6Rigidity_witness.proof` | `QS.PressureP6Rigidity_witness.proof` |
| `QS.PressureRigidity.proof` | `QS.DefiniteCircle.proof`, `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.V.Path.bounded_decay`, `QS.RankTransverse.V.Path.fast_test`, `QS.RankTransverse.V.Path.lift_test`, `QS.RankTransverse.V.Path.linear_test`, `QS.RankTransverse.V.Path.norm_algebraic`, `QS.RankTransverse.V.Path.tilt_algebraic`, `QS.RankTransverse.V.Path.zero_bounds`, `QS.ZeroHessianRotation.proof`, `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.PressureRows.proof` | `QS.PressureRows.proof` |
| `QS.PressureRows_witness.proof` | `QS.PressureRows_witness.proof` |
| `QS.PrimitiveRanks.proof` | proved |
| `QS.PrimitiveRanks_witness.proof` | proved |
| `QS.PropagateRotation.proof` | `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.PropagateRotation_witness.proof` | proved |
| `QS.QuarticRigidity.proof` | `QS.QuarticRigidity.proof` |
| `QS.QuarticRigidity_witness.proof` | `QS.QuarticRigidity_witness.proof` |
| `QS.RadialTransport.proof` | proved |
| `QS.RadialTransport_witness.proof` | `QS.RadialTransport_witness.proof` |
| `QS.RankOneCircle.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.V.Path.bounded_decay`, `QS.RankTransverse.V.Path.fast_test`, `QS.RankTransverse.V.Path.lift_test`, `QS.RankTransverse.V.Path.linear_test`, `QS.RankTransverse.V.Path.norm_algebraic`, `QS.RankTransverse.V.Path.tilt_algebraic`, `QS.RankTransverse.V.Path.zero_bounds` |
| `QS.RankOneCircle_witness.proof` | `QS.RankOneCircle_witness.proof` |
| `QS.RankOneDisk.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.rows` |
| `QS.RankOneDisk_witness.proof` | `QS.RankOneDisk_witness.proof` |
| `QS.RegularAngularAction.proof` | proved |
| `QS.RegularAngularAction_witness.proof` | proved |
| `QS.ResonantAzimuthal.proof` | proved |
| `QS.ResonantAzimuthal_witness.proof` | proved |
| `QS.SingularDefectBounds.proof` | proved |
| `QS.SingularDefectBounds_witness.proof` | proved |
| `QS.TransverseKernelRigidity.proof` | `QS.RankTransverse.V.Path.bounded_decay`, `QS.RankTransverse.V.Path.fast_test`, `QS.RankTransverse.V.Path.lift_test`, `QS.RankTransverse.V.Path.linear_test`, `QS.RankTransverse.V.Path.norm_algebraic`, `QS.RankTransverse.V.Path.tilt_algebraic`, `QS.RankTransverse.V.Path.zero_bounds` |
| `QS.TransverseKernelRigidity_witness.proof` | `QS.TransverseKernelRigidity_witness.proof` |
| `QS.ZeroHessianCircle.proof` | proved |
| `QS.ZeroHessianCircle_witness.proof` | proved |
| `QS.ZeroHessianMoments.proof` | proved |
| `QS.ZeroHessianMoments_witness.proof` | proved |
| `QS.ZeroHessianRotation.proof` | `QS.ZeroHessianRotation.proof` |
| `QS.ZeroHessianRotation_witness.proof` | proved |
| `QS.ZeroHessianRotation_witness_quartic.proof` | proved |
| `QS.ZeroPairingJoin.proof` | `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.ZeroPairingJoin_witness.proof` | proved |

</details>
