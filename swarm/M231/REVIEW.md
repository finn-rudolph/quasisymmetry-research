# M231 proof review · Transverse kernel rigidity (13)

**ACCEPTED for the conditional reduction and proved intermediate results.**
[Statement 13](../../lean-pressure/statements/TransverseKernelRigidity.md) remains **open in Lean**.
Its [proof](../../lean-pressure/QS/Proofs/TransverseKernelRigidity.lean#L11) depends on exactly
`QS.RankTransverse.movingInvariants` and `QS.RankTransverse.constantInvariants`.
Both are precise, plausible local obligations of smaller scope than 13. I found no mathematical GAP.

## Check

I ran `SW_MEM_GB=4 SW_CORES=0-1 LEAN_NUM_THREADS=1 SW_TIMEOUT=3600 swarm/sw lean-pressure M231 check.sh`
in the clean worktree at `1199952b1649a4937c5af4b4786050503de726ab`. **PASS**, exit 0. No comparator was requested or run.
The check output matches the [lane transcript](check.txt) apart from the wrapper and exit annotation.

| Check | Result |
|---|---|
| Register and hashes | 168 rows, 124 frozen hashes matched, 564 project files |
| Forbidden constructs | 0 hits |
| Build including tests | Exit 0, 53 declarations use `sorry` across the package |
| Axiom audit | 9,309 declarations outside tests. Allowed axioms were `propext`, `Classical.choice`, `Quot.sound` and the development allowance for `sorryAx` in proofs and library modules. |

The seven missing-file notes are for register entries under review. They concern `CoreRotation`,
`BinormalKernelRotation`, `BinormalTraceRotation`, `FormalRotation` and the three witnesses.
Relative to launch `384f2eb`, the project changes comprise seven new `RankTransverse*` proof modules
and the replacement of the 13 stub. The witness is unchanged.

## What the audit establishes

Of the 64 declarations in those eight modules, 61 are free of `sorryAx` in the checker's axiom output.
The only three reaching it are the two named lemmas and `QS.TransverseKernelRigidity.proof`.
Names below are in `QS.RankTransverse` unless qualified.

| Result | Status |
|---|---|
| `zero_law` | Proved on open $G=0$ intervals from regular V data and the tilt equation alone. |
| `law_glue`, `deriv_eq_zero_of_laws` | Proved. For smooth periodic $K$, affine or repeated-root laws on arbitrarily close subintervals near each point with $DK\ne0$ force $DK=0$ everywhere. |
| `invariant_law`, `movingLaw_of_invariants`, `constantState_of_invariants` | Proved. Convert the source conclusions into the laws needed by the assembly. |
| `rigidity_of`, `rigidity_of_invariants` | Proved implications to the frozen 13 from `MovingLaw` and `ConstantState`, or from `MovingInvariants` and `ConstantInvariants`, respectively. |
| `tilt_constant`, `tilt_of` | Proved implications. Constant curvature and torsion give constant periodic tilt without using the rows. The version starting from the rows takes `MovingLaw` and `ConstantState` as hypotheses. |
| `QS.TransverseKernelRigidity.proof` | Open on the two named lemmas above. |
| `QS.RankOneCircle.proof` | Inherits both and also needs `QS.RankOneDisk`, `QS.BinormalMixedRigidity` and `QS.BinormalSliceRigidity`. |

## The two new open lemmas

Each has a whole proof of `sorry` in [RankTransverseOpen](../../lean-pressure/QS/Proofs/RankTransverseOpen.lean). I checked their quantified [specifications](../../lean-pressure/QS/Proofs/RankTransverseSpec.lean#L46) against the [frozen target](../../lean-pressure/QS/Statements/TransverseKernelRigidity.lean) and [X157 §2](../X157/REVIEW.md#2-transverse-kernel).

Both take real data in [gauge V](../../lean-pressure/QS/Defs/RankOneSources.lean#L34) with $k>0$ and smooth $k,\tau,s$ on the line. Write $K=k^2$, $X=-s$, $p=Dk/k+X$ and $T=\tau-I+1/K$. On a nonempty open interval they take the tilt equation, positive $G=p^2+T^2$ and all six [post-solve rows](../../lean-pressure/QS/Defs/RankOneRows.lean#L110). Both return a nonempty open subinterval of that interval. The callers already have `RegularOn univ` and restrict the equations from the line. Continuity allows the positive-norm subinterval whenever the norm is positive somewhere. Open zero-norm arcs are handled separately. There is no assumption of a spatial realization, analytic data, periodicity in the local steps, or a globally nonzero chart pivot.

### [`movingInvariants`](../../lean-pressure/QS/Proofs/RankTransverseOpen.lean#L28) — acceptable open lemma

Here $DK\ne0$ on the interval, which is equivalent to $Dk\ne0$ since $K=k^2$ and $k>0$. The conclusion asks for one of two local laws. The [case without linear poles](../X157/bounded.md#global-use-of-b) gives constant $r_0=KX^2+1/K$ and $Z_0=KXp+T$. With $W=KX$, the rates give $DW=2Z_0-r_0$ and $W^2=r_0K-1$. Since $r_0>0$, differentiation yields the affine law without dividing by $W$. In the [all-linear case](../X157/linear.md#compactness-and-periodicity), $4(yK-c)(yK+g_1)^2/y^2$ has exactly the requested factorization with $r=-g_1/y$, $\alpha=4y$, $\beta=-4c$. The source gives real parameters with $y\ne0$.

This isolates the moving, positive-norm part of 13. A law on some subinterval of each eligible interval suffices for [`LocalLaws`](../../lean-pressure/QS/Proofs/RankTransverseLaw.lean#L45). Near a point with $DK\ne0$, continuity keeps $DK$ nonzero. Either $G$ vanishes throughout that neighborhood and `zero_law` applies, or a smaller interval has $G>0$. Gluing and the periodic turning-point contradiction are already proved.

### [`constantInvariants`](../../lean-pressure/QS/Proofs/RankTransverseOpen.lean#L32) — acceptable open lemma

Here $Dk=0$ throughout the interval. Smoothness and connectedness give constant positive $k$, so $p=X$. [X157 at constant curvature](../X157/algebraic.md#constant-curvature) gives constant $X,p,T$ on a positive-norm germ. The lemma only asks for constant $T$ on a subinterval. Since $T=\tau-I+1/K$, this supplies a point where $D\tau=0$. The [caller](../../lean-pressure/QS/Proofs/RankTransverseMain.lean#L40) has already obtained constant curvature from the moving argument. The global torsion conclusion still needs the zero-norm arcs and continuity.

## Row reduction and GAPs

I checked the corrections against [disk (2)](../X157/disk.md#L201) and [the transverse rates and weights](../X157/vrows.py#L31). In V, $D_4=H_{40}$ and $E_P=P(3-2b_{20})/4$ with $b_{20}=e/4$. The additions to the **reduced** $M,N$ equations are

$$
6KD_4+2E_P,\qquad -12K^2XD_4/5-2K(X+2p)E_P/5 .
$$

The first four raw rows are $R_{20},R_{32},R_{30},R_{43}$. Vanishing on an open interval allows differentiation of the lower equations. The [exact polynomial subtractions](../X157/vcheck.py) impose no division by a state coordinate along the solution. The two extra rows $R_{42},R_{40}$ and the V conditions $d_3=H_{31}=0$, $H_{40}\ge0$, $H_{40}=0\Rightarrow H_{50}=0$ remain available for the [bounded tests](../X157/bounded.md#L150).

I reran [X177/compare.py](../X177/compare.py) and [X157/vcheck.py](../X157/vcheck.py) sequentially through `swarm/sw run M231` on cores 0–1 with one thread. Both exited 0. Their outputs matched [the recurrence replay](replay/compare_rerun.txt) and [the multiplier replay](replay/vcheck_rerun.txt) byte for byte, including `DISK_V_PASS`. These checks cover a Python transcription of the recurrence through degree four and polynomial identities on free jets. They supply no Lean proof of the link from `Data.row` to those jets.

**No mathematical GAP reported or found.** Both open lemmas still need a Lean derivation of the corrected equations from the frozen recurrence and the relevant positive-norm germ arguments. The moving case also requires the pole classification and compactness argument. These are substantial formal obligations. No frozen change was made or proposed.

## Graph evidence

For [59416ee3](../../knowledge/graph/59416ee3.md), these lines cover the periodic argument and the implication from the two local hypotheses. The unconditional proof of 13 still depends on both open lemmas.

Lean: QS.RankTransverse.deriv_eq_zero_of_laws, commit 1199952b1649a4937c5af4b4786050503de726ab, check passed

Lean: QS.RankTransverse.rigidity_of_invariants, commit 1199952b1649a4937c5af4b4786050503de726ab, check passed

## Full status table

All 77 entries are frozen. The check reports 26 proved and 51 with named `sorry` dependencies.

<details>
<summary>All statements and witnesses at 1199952</summary>

| Declaration | Proved or named `sorry` dependencies |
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
| `QS.PeriodicMomentRigidity.proof` | `QS.PeriodicMoment.IsMixedArcState.false_of_place_mw` |
| `QS.PeriodicMomentRigidity_witness.proof` | proved |
| `QS.PreferredHelicity.proof` | `QS.PreferredHelicity` |
| `QS.PressureP6Rigidity.proof` | `QS.PressureP6Rigidity` |
| `QS.PressureP6Rigidity_witness.proof` | `QS.PressureP6Rigidity_witness` |
| `QS.PressureRigidity.proof` | `QS.PressureRigidity` |
| `QS.PressureRows.proof` | `QS.PressureRows` |
| `QS.PressureRows_witness.proof` | `QS.PressureRows_witness` |
| `QS.PrimitiveRanks.proof` | proved |
| `QS.PrimitiveRanks_witness.proof` | proved |
| `QS.PropagateRotation.proof` | `QS.PropagateRotation` |
| `QS.PropagateRotation_witness.proof` | proved |
| `QS.QuarticRigidity.proof` | `QS.QuarticRigidity` |
| `QS.QuarticRigidity_witness.proof` | `QS.QuarticRigidity_witness` |
| `QS.RadialTransport.proof` | `QS.RadialTransport` |
| `QS.RadialTransport_witness.proof` | `QS.RadialTransport_witness` |
| `QS.RankOneCircle.proof` | `QS.BinormalMixedRigidity`, `QS.BinormalSliceRigidity`, `QS.RankOneDisk`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants` |
| `QS.RankOneCircle_witness.proof` | `QS.RankOneCircle_witness` |
| `QS.RankOneDisk.proof` | `QS.RankOneDisk` |
| `QS.RankOneDisk_witness.proof` | `QS.RankOneDisk_witness` |
| `QS.RegularAngularAction.proof` | proved |
| `QS.RegularAngularAction_witness.proof` | proved |
| `QS.ResonantAzimuthal.proof` | `QS.ResonantAzimuthal` |
| `QS.ResonantAzimuthal_witness.proof` | proved |
| `QS.SingularDefectBounds.proof` | proved |
| `QS.SingularDefectBounds_witness.proof` | proved |
| `QS.TransverseKernelRigidity.proof` | `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants` |
| `QS.TransverseKernelRigidity_witness.proof` | `QS.TransverseKernelRigidity_witness` |
| `QS.ZeroHessianCircle.proof` | `QS.PeriodicMoment.IsMixedArcState.false_of_place_mw`, `QS.ZeroMoment.bracket_second_order`, `QS.ZeroMoment.first_moment`, `QS.ZeroMoment.second_moment`, `QS.ZeroMoment.trace_core` |
| `QS.ZeroHessianCircle_witness.proof` | proved |
| `QS.ZeroHessianMoments.proof` | `QS.ZeroMoment.bracket_second_order`, `QS.ZeroMoment.first_moment`, `QS.ZeroMoment.second_moment`, `QS.ZeroMoment.trace_core` |
| `QS.ZeroHessianMoments_witness.proof` | `QS.ZeroHessianMoments_witness` |
| `QS.ZeroPairingJoin.proof` | `QS.ZeroPairingJoin` |
| `QS.ZeroPairingJoin_witness.proof` | proved |

</details>
