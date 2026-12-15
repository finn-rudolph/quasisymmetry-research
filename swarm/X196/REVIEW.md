# X196 proof review · Rotation at a zero-Hessian core (39)

**ACCEPTED for the reduction. Statement 39 remains open in Lean.** The check passed at `ec7bc23214e666da26a0ebab1f2f6b5378d6c1ae`. The proof depends on two new analytic lemmas, `critical_gain` and `pressure_elimination`, and three unfinished lemmas from 32 and 33. Both witnesses are proved. I found no mathematical GAP or frozen statement change.

## Independent check

I confirmed the worktree was clean at the requested commit and ran the following from its root on cores 6–7, with a 4096 MiB cap and the [shared slot](INBOX.md). No comparator was requested or run.

```sh
SW_TIMEOUT=3000 SW_MEM_GB=4 flock -w 3600 swarm/.state/pressure-slot-1.lock swarm/sw lean-pressure X196 check.sh
```

| Check | Result |
|---|---|
| Overall | **PASS**, exit 0 |
| Register and hashes | 174 rows, all 136 frozen hashes matched, 957 project files |
| Forbidden constructs | 0 hits |
| Build including tests | 9,268 jobs, exit 0. Across the package 53 declarations use `sorry` directly. |
| Axiom audit | 18,640 declarations outside tests. Only `propext`, `Quot.sound`, `Classical.choice` and the development allowance for `sorryAx` in proofs and libraries. |

I filtered the fresh axiom audit to the 142 changed Lean modules. Of 3,068 declarations, 3,064 are free of `sorryAx`. The exceptions are the two new lemmas, their caller `QS.CoreZero.Background.exclude` and `QS.ZeroHessianRotation.proof`.

## What is proved for 39

[The target](../../lean-pressure/QS/Statements/ZeroHessianRotation.lean) requires equality with the **given oriented rotation** on an open neighborhood of the whole circle. The [proof](../../lean-pressure/QS/Proofs/ZeroHessianRotation.lean#L17) keeps that type. Relative to launch `94e21cd`, X196 replaced the single placeholder for 39 and added 141 `CoreZero*` proof modules. The project import closure of 39 includes `CircleTubeGeometry`, `CircleTubeOrbit` and `CircleTubeResonant`. It excludes both `CircleRotation` (40) and `CircleTubeMain`. [40 uses 39](../../lean-pressure/QS/Proofs/CircleRotation.lean#L17) in the other direction.

| Result | Status at this revision |
|---|---|
| `QS.AngularDefect.proof` (03), `QS.PrimitiveRanks.proof` (06), `QS.SingularDefectBounds.proof` (07), `QS.MagneticTimeAnalytic.proof` (31) | Proved |
| `QS.ResonantAzimuthal.proof` (32) | `QS.ResonantBand.jet_energy`, `QS.ResonantBand.jet_moment` |
| `QS.NonzeroPairingJoin.proof` (33) | Both from 32 and `QS.NonzeroJoin.carleman_unique_continuation` |
| `fit_descent`, `support_arcs`, `propagate`, `differentiated_traces`, `HighModes.modal`, `Elimination.estimates`, `Estimates.no_gain`, `contradiction` and `reduce` in `QS.CoreZero.Background` | Proved with their stated hypotheses |
| `QS.CoreZero.Background.exclude` | `QS.CoreZero.Background.critical_gain` and `QS.CoreZero.Background.pressure_elimination` |
| `QS.ZeroHessianRotation.proof` (39) | Both local lemmas and the three distinct dependencies from 32–33 |
| `QS.ZeroHessianRotation_witness.proof` and `QS.ZeroHessianRotation_witness_quartic.proof` | Proved, unchanged |

[`reduce`](../../lean-pressure/QS/Proofs/CoreZeroReduction.lean#L78) splits at a positive-pairing cutoff. A rotational shell gives the required equality via 33 and identification on the core. An open interval of zero speed supplies such a shell by 32. Otherwise nonzero speed is dense. This allows a locally constant primitive and arbitrary zeros accumulating at the axis. Neither the reduction nor the two new inputs require varying pressure, a current profile assumption or a first nonzero higher jet.

[`exists_ready`](../../lean-pressure/QS/Proofs/CoreZeroBackground.lean#L101) obtains `Ready` from the data of 39 and 06, 03, 07. [`fit_descent`](../../lean-pressure/QS/Proofs/CoreZeroOpen.lean#L30) gives `Ready`, the quadratic fit bound `SmallFit` and rigidity of inactive arcs on one tube. [`exclude`](../../lean-pressure/QS/Proofs/CoreZeroOpen.lean#L64) uses `pressure_elimination` there, then restricts all three facts to the returned open tube before invoking `critical_gain` and selecting arcs. The fit parameters at $z$ stay fixed in every spatial derivative. This supplies both lemmas' premises without assuming the desired rotation.

I separately checked the implication to the frozen target with **four explicit hypotheses**. I supplied 32, 33 and exactly the two lemma types below as variables, using the proved 03, 06, 07 and 31 directly. Lean accepted this without invoking `exclude` or either placeholder. `#print axioms` reported only `propext`, `Classical.choice` and `Quot.sound`.

<details>
<summary>Reproduce the conditional check from the worktree root</summary>

```sh
SW_TIMEOUT=1200 SW_MEM_GB=4 flock -w 3600 swarm/.state/pressure-slot-1.lock swarm/sw lean-pressure X196 lake env lean --stdin <<'REFEREE'
import QS.Proofs.CoreZeroOpen
import QS.Proofs.CoreZeroPropagate
import QS.Proofs.PrimitiveRanks
import QS.Proofs.AngularDefect
import QS.Proofs.SingularDefectBounds
import QS.Proofs.MagneticTimeAnalytic

namespace QS.CoreZero

theorem refereeConditional (res : ResonantAzimuthal) (join : NonzeroPairingJoin)
    (gain : ∀ (b : Background) (W : Set E3), b.Ready W → b.SmallFit W → b.HighModes W)
    (elim : ∀ (b : Background) (W : Set E3), b.Ready W → b.SmallFit W →
      ∃ V, V ⊆ W ∧ IsOpen V ∧ b.Γ ⊆ V ∧ ∃ w, b.Elimination V w) :
    ZeroHessianRotation := by
  refine Background.reduce join res PrimitiveRanks.proof AngularDefect.proof
    SingularDefectBounds.proof ?_
  intro b W t ready absent
  obtain ⟨V, rv, sv, fixed⟩ := Background.fit_descent ready
  obtain ⟨T, sub, op, core, w, rows⟩ := elim b V rv sv
  have rt := rv.restrict op core sub
  have st := sv.restrict op core
  have est := rows.estimates rt st
  have high := (gain b T rt st).modal rt st est.expansion
  have ha := MagneticTimeAnalytic.proof
  exact Background.contradiction rt absent
    (Background.support_arcs ha rt st absent) ((fixed t).restrict sub)
    (Background.propagate ha rt absent) (high.descent rt st est.expansion)
    (Background.differentiated_traces rt st) ⟨w, est⟩

#print axioms refereeConditional
end QS.CoreZero
REFEREE
```

</details>

## Verdicts on the two new `sorry` lemmas

Each is a whole named proof obligation in `QS.CoreZero.Background`. Both are exact, plausible and smaller than 39. Both still require substantial analytic work.

### [`critical_gain`](../../lean-pressure/QS/Proofs/CoreZeroOpen.lean#L48) — ACCEPTED as an open estimate

Given `Ready W` and `SmallFit W`, [`HighModes W`](../../lean-pressure/QS/Proofs/CoreZeroHighModes.lean#L722) concerns every [`Departing` sequence](../../lean-pressure/QS/Proofs/CoreZeroReduction.lean#L23). Each base point lies in $W$ and has positive $M_{16}$. Every choice of one phase per orbit must satisfy [`Critical`](../../lean-pressure/QS/Proofs/CoreZeroOrbit.lean#L80), including approach to the core, nonzero speed, both binormal tangencies, steep normal current and the slope bound. [`contradiction`](../../lean-pressure/QS/Proofs/CoreZeroReduction.lean#L66) gets such a sequence from the selected arcs. If an entire arc were inactive, the common fit and propagation using 31 would give a shell.

Write $s=\|\nabla\Psi\|+\|\nabla^2\Psi\|$, $a=\max|\lambda|$ on the orbit, and $M_j=\|J_j\|_2$ for the full Cartesian jet sum of $U,V$ through order $j$ in action time. For each sequence a single $C>0$ must give both bounds on a tail,
$$
 M_{16}\le C\|\chi\|_2,\qquad M_j\le C a^2 M_{j+1}\quad(j=14,15,16).
$$
Nonzero speed and a regular label give $|\nabla\Psi|>0$. The criticality and smallness assumptions give $B\cdot\nabla(p+|B|^2/2)=0$ and $|\nabla\Psi|=o(s)$, as required by [X168 (O6)](../X168/orbit.md#L105). The [last-index argument](../X168/orbit.md#L156) uses $M_{17}$ even if $M_{15}=0$. It forces $a>0$ from activity. No lower bound on $a/s$ enters. The two lower indices then give the fourth power of $a$ in [`HighModes.modal`](../../lean-pressure/QS/Proofs/CoreZeroHighModes.lean#L779).

**Check on the change of fit.** Use tildes for X168's harmonic fit. The [point fit](../../lean-pressure/QS/Proofs/CoreZeroFit.lean#L25) is a smooth function of the value and first derivative of the generator near the core. Applied to a nearby unit rotation at $z$, it recovers that same affine field, since the new center is the projection of $z$ onto its axis. Thus the difference of the two affine fields in coefficient norm is bounded by $C\|K-\widetilde R\|_{C^1}$ on the orbit, using ambient jets. By [X168 (O3) and (O5)](../X168/orbit.md#L48) the controlling norms satisfy
$$
 \widetilde M_2\ \lesssim\ \widetilde M_6\ \lesssim\ s\widetilde M_7.
$$
On a smaller tube the variations depend linearly on the frozen affine field with bounded smooth coefficients. This change therefore costs $O(s\widetilde M_j)$ in each jet norm for $14\le j\le17$, and $O(s\widetilde M_{16})$ in the projected amplitude. The [transport equations (49)](../X154/flat_frame.md#L59) exchange longitudinal slots for transverse ones without increasing total order. This gives uniform equivalence with the Cartesian norms. The projection differs from the positive harmonic coefficient by a lower row of size $O(\widetilde M_{15})$, also $O(s\widetilde M_{16})$ by (O5). The change is absorbable separately at each degree as $s\to0$, including zero masses by the undivided inequalities. Normalizing the period measure only changes a constant.

This comparison of the two fits explains why the reviewed [X168 argument](../X168/review/variants.md#descent-from-transported-strain) is relevant to this fit. Lean still needs relative control and both real coefficients in (O7), especially the estimate on $h k E_{j+1}$ for arbitrarily small $k$. The proved absolute $O(s^2)$ bound alone gives no relative comparison of the masses.

### [`pressure_elimination`](../../lean-pressure/QS/Proofs/CoreZeroOpen.lean#L61) — ACCEPTED as an open local calculation

From the same premises, find one open $V\subseteq W$ containing the core and one coefficient family satisfying [`Elimination`](../../lean-pressure/QS/Proofs/CoreZeroResponse.lean#L189) on $V$. For **all** $z,x\in V$ the identity $\lambda^2 d\chi_z=\Omega\chi_z+S_z$ must hold near $x$. The principal coefficients are independent of $z$. The identity precedes phase selection and must hold through zeros of $\lambda$ and $\chi_z$. The conclusion concerns local pressure equations and their bounds only. [`Elimination.estimates`](../../lean-pressure/QS/Proofs/CoreZeroResponse.lean#L277) and [`Estimates.no_gain`](../../lean-pressure/QS/Proofs/CoreZeroReduction.lean#L48) handle normalization and the contradiction separately.

* The [projection](../../lean-pressure/QS/Proofs/CoreZeroChooser.lean#L22) is $\partial_\zeta^7\partial_\eta^8\partial_\xi/16!$ on $V_z\cdot N$, with fixed derivative slots and varying normal in the input. Its value on $\zeta^{16}$ with $\zeta=\xi+i\eta$ is $i^8=1$. It kills the opposing and real types of widths 6 and 7 in [X168 (A3)](../X168/amplitude.md#L20). Equations (A4) determine $\lambda U'$ and $\lambda V'$ in succession, so multiplying (A5) by $\lambda^2$ leaves smooth lower rows of order 14. [X154 §3](../X154/zero_hessian.md#3-which-transverse-coefficients-must-agree-with-the-circular-model) checks the diagonal allowing nonzero third derivatives of $B$.
* Write $e^\flat=N^\flat+iL^\flat$. From (A1), $\Omega=B_*e^\flat+\lambda\beta$, so $\Omega(L)-i\Omega(N)=\lambda(\beta(L)-i\beta(N))$. Since $\nabla\Psi=B\times K$, $e^\flat(K)=(L\Psi-iN\Psi)/|B|$. This gives [`SpinRow`](../../lean-pressure/QS/Proofs/CoreZeroHighModes.lean#L473) with $A_*=\beta(K)$. For radius $\rho$ and core field strength $b_0$, scaling space by $\rho$ and field by $b_0$ gives $\lambda=(b_0/\rho)\widehat\lambda$ and $\Omega=(b_0^2/\rho^3)\widehat\Omega$ in unit directions. Hence (A2) gives $\Omega(N)=-b_0^2/(4\rho^3)$ and $A_*=b_0/(2\rho)$ on the core, both nonzero.
* For [`Remainder`](../../lean-pressure/QS/Proofs/CoreZeroResponse.lean#L54), $S_z=e^\flat S_0+\lambda S_1$ costs $J_{14}$. A spatial derivative costs $J_{15}$. At **each** $x$ take the point fit based at $x$ to see $|\lambda|=O(s)$ after shrinking. In $B=(A K+K\times\nabla\Psi)/|K|^2$, the fitted skew derivative has zero quadratic contraction, $e^\flat(K)=O(|\nabla\Psi|)$ and the first derivative error is $O(s^2)$. This estimate of the background leaves the parameter $z$ of the variations untouched. Thus $S_z(K)$ costs $sJ_{14}$. Its $L$ derivative costs $sJ_{15}+J_{14}$. Apply (O2) to the lower rows and use Cartan's formula to get this same cost for $dS_z(u,K)$ and $sJ_{16}+J_{15}$ after one $L$ derivative with $u$ fixed.
* [`Response`](../../lean-pressure/QS/Proofs/CoreZeroResponse.lean#L183) needs the Lie derivative of $\Omega$ and one $L$ derivative in a fixed unit-ball slot. For natural coefficients the rigid part differentiates the background by its variations. Commutation of $B,K$ and $Kp=0$ bound these by derivatives of $K-R_z$. [X168's derivative count](../X168/rotation.md#4-derivative-ledger) uses at most 12, within 13. Smooth coefficients on a smaller relatively compact tube allow uniform constants. Formalizing the specific coefficients, covariance and the lower rows is essential. M247's order bounds alone do not supply them.

## GAPs and frozen statements

X196 reported no source GAP. I found none requiring a mathematical change. Both analytic obligations remain open in Lean. [The continuation notes](continuation.md) propose further routes and are not evidence of completion. No frozen change was proposed or made.

**Reference correction.** [The lane report](result.md#L9) lists 06, 07, 08 at the call to `reduce`. The arguments there are 06, 03, 07 in that order. The [spatial defect estimates](result.md#L135) are 07. The [transport and mean identities](continuation.md#L59) come from [03](../../lean-pressure/QS/Defs/ActionAverage.lean#L58). Companion 08 is `ClosedFrenetCircle`.

## Graph evidence

For [809fb40f](../../knowledge/graph/809fb40f.md) and [b8cd0d0d](../../knowledge/graph/b8cd0d0d.md), these lines cover the fit, the conditional contradiction and the shell reduction under their stated hypotheses. A proof of 39 itself still needs all five open inputs.

Lean: QS.CoreZero.Background.fit_descent, commit ec7bc23214e666da26a0ebab1f2f6b5378d6c1ae, check passed

Lean: QS.CoreZero.Background.contradiction, commit ec7bc23214e666da26a0ebab1f2f6b5378d6c1ae, check passed

Lean: QS.CoreZero.Background.reduce, commit ec7bc23214e666da26a0ebab1f2f6b5378d6c1ae, check passed

## Full pressure status table

The checker reports **88 frozen proof entries, 39 proved and 49 open**. Each open row gives every reachable named `sorry` as printed by the checker. The two X196 lemmas also reach 40, 41, 43 and 44.

| Proof | Status or named dependencies |
|---|---|
| `QS.ActiveClockField.proof` | `QS.ActiveClockField` |
| `QS.ActiveClockField_witness.proof` | `QS.ActiveClockField_witness` |
| `QS.AngularDefect.proof` | Proved |
| `QS.AngularDefect_witness.proof` | Proved |
| `QS.AngularRigidity.proof` | `QS.BinormalKernelRotation`, `QS.BinormalTraceRotation`, `QS.CoreZero.Background.critical_gain`, `QS.CoreZero.Background.pressure_elimination`, `QS.DefiniteCircle`, `QS.FormalRotation`, `QS.NonzeroJoin.carleman_unique_continuation`, `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.jet_velocity`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants`, `QS.ResonantBand.jet_energy`, `QS.ResonantBand.jet_moment`, `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.AngularRigidity_witness_resonant.proof` | Proved |
| `QS.AngularRigidity_witness_varying.proof` | Proved |
| `QS.AxialStrength.proof` | Proved |
| `QS.AxialStrength_witness.proof` | Proved |
| `QS.BinormalKernelRotation.proof` | `QS.BinormalKernelRotation` |
| `QS.BinormalKernelRotation_witness.proof` | Proved |
| `QS.BinormalMixedRigidity.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.jet_velocity`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row4_reduced` |
| `QS.BinormalMixedRigidity_witness.proof` | `QS.BinormalMixedRigidity_witness` |
| `QS.BinormalSliceRigidity.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.jet_velocity`, `QS.RankDisk.rows`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes` |
| `QS.BinormalSliceRigidity_witness.proof` | `QS.BinormalSliceRigidity_witness` |
| `QS.BinormalTraceRotation.proof` | `QS.BinormalTraceRotation` |
| `QS.BinormalTraceRotation_witness.proof` | Proved |
| `QS.CircleRotation.proof` | `QS.BinormalKernelRotation`, `QS.BinormalTraceRotation`, `QS.CoreZero.Background.critical_gain`, `QS.CoreZero.Background.pressure_elimination`, `QS.FormalRotation`, `QS.NonzeroJoin.carleman_unique_continuation`, `QS.ResonantBand.jet_energy`, `QS.ResonantBand.jet_moment` |
| `QS.CircleRotation_witness.proof` | Proved |
| `QS.ClockCurveExclusion.proof` | `QS.ClockCurveExclusion` |
| `QS.ClockCurveExclusion_witness.proof` | `QS.ClockCurveExclusion_witness` |
| `QS.ClosedFrenetCircle.proof` | Proved |
| `QS.ClosedFrenetCircle_witness.proof` | Proved |
| `QS.CoreActionExtension.proof` | Proved |
| `QS.CoreActionExtension_witness.proof` | Proved |
| `QS.CubicFirstExclusion.proof` | `QS.CubicFirstExclusion` |
| `QS.CubicFirstExclusion_witness.proof` | `QS.CubicFirstExclusion_witness` |
| `QS.DefiniteBoozerDisk.proof` | `QS.DefiniteDisk.exists_local_disk` |
| `QS.DefiniteBoozerDisk_witness.proof` | `QS.DefiniteBoozerDisk_witness` |
| `QS.DefiniteCircle.proof` | `QS.DefiniteCircle` |
| `QS.DefiniteCircle_witness.proof` | `QS.DefiniteCircle_witness` |
| `QS.ForceFreeProfile.proof` | `QS.BinormalKernelRotation`, `QS.BinormalTraceRotation`, `QS.CoreZero.Background.critical_gain`, `QS.CoreZero.Background.pressure_elimination`, `QS.DefiniteCircle`, `QS.FormalRotation`, `QS.NonzeroJoin.carleman_unique_continuation`, `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.jet_velocity`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants`, `QS.ResonantBand.jet_energy`, `QS.ResonantBand.jet_moment`, `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.ForceFreeProfile_witness.proof` | Proved |
| `QS.FormalRotation.proof` | `QS.FormalRotation` |
| `QS.FormalRotation_witness.proof` | Proved |
| `QS.IndependentClockDimension.proof` | `QS.IndependentClockDimension` |
| `QS.IndependentClockDimension_witness.proof` | `QS.IndependentClockDimension_witness` |
| `QS.IndependentClockExclusion.proof` | `QS.IndependentClockExclusion` |
| `QS.IndependentClockExclusion_witness.proof` | `QS.IndependentClockExclusion_witness` |
| `QS.JointBoozerAtlas.proof` | Proved |
| `QS.JointBoozerAtlas_witness.proof` | Proved |
| `QS.MagneticTimeAnalytic.proof` | Proved |
| `QS.MagneticTimeAnalytic_witness.proof` | Proved |
| `QS.NonzeroPairingJoin.proof` | `QS.NonzeroJoin.carleman_unique_continuation`, `QS.ResonantBand.jet_energy`, `QS.ResonantBand.jet_moment` |
| `QS.NonzeroPairingJoin_witness.proof` | Proved |
| `QS.ParticularAlgebraicity.proof` | `QS.ParticularAlgebraicity` |
| `QS.ParticularAlgebraicity_witness.proof` | `QS.ParticularAlgebraicity_witness` |
| `QS.ParticularConics.proof` | `QS.ParticularConics` |
| `QS.ParticularConics_witness.proof` | `QS.ParticularConics_witness` |
| `QS.ParticularPlaces.proof` | `QS.ParticularPlaces` |
| `QS.ParticularPlaces_witness.proof` | `QS.ParticularPlaces_witness` |
| `QS.PeriodicMomentRigidity.proof` | Proved |
| `QS.PeriodicMomentRigidity_witness.proof` | Proved |
| `QS.PreferredHelicity.proof` | Proved |
| `QS.PressureP6Rigidity.proof` | `QS.PressureP6Rigidity` |
| `QS.PressureP6Rigidity_witness.proof` | `QS.PressureP6Rigidity_witness` |
| `QS.PressureRigidity.proof` | `QS.BinormalKernelRotation`, `QS.BinormalTraceRotation`, `QS.CoreZero.Background.critical_gain`, `QS.CoreZero.Background.pressure_elimination`, `QS.DefiniteCircle`, `QS.FormalRotation`, `QS.NonzeroJoin.carleman_unique_continuation`, `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.jet_velocity`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants`, `QS.ResonantBand.jet_energy`, `QS.ResonantBand.jet_moment`, `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.PressureRows.proof` | `QS.PressureRows` |
| `QS.PressureRows_witness.proof` | `QS.PressureRows_witness` |
| `QS.PrimitiveRanks.proof` | Proved |
| `QS.PrimitiveRanks_witness.proof` | Proved |
| `QS.PropagateRotation.proof` | `QS.NonzeroJoin.carleman_unique_continuation`, `QS.ResonantBand.jet_energy`, `QS.ResonantBand.jet_moment`, `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.PropagateRotation_witness.proof` | Proved |
| `QS.QuarticRigidity.proof` | `QS.QuarticRigidity` |
| `QS.QuarticRigidity_witness.proof` | `QS.QuarticRigidity_witness` |
| `QS.RadialTransport.proof` | Proved |
| `QS.RadialTransport_witness.proof` | `QS.RadialTransport_witness` |
| `QS.RankOneCircle.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.jet_velocity`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants` |
| `QS.RankOneCircle_witness.proof` | `QS.RankOneCircle_witness` |
| `QS.RankOneDisk.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.jet_velocity`, `QS.RankDisk.rows` |
| `QS.RankOneDisk_witness.proof` | `QS.RankOneDisk_witness` |
| `QS.RegularAngularAction.proof` | Proved |
| `QS.RegularAngularAction_witness.proof` | Proved |
| `QS.ResonantAzimuthal.proof` | `QS.ResonantBand.jet_energy`, `QS.ResonantBand.jet_moment` |
| `QS.ResonantAzimuthal_witness.proof` | Proved |
| `QS.SingularDefectBounds.proof` | Proved |
| `QS.SingularDefectBounds_witness.proof` | Proved |
| `QS.TransverseKernelRigidity.proof` | `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants` |
| `QS.TransverseKernelRigidity_witness.proof` | `QS.TransverseKernelRigidity_witness` |
| `QS.ZeroHessianCircle.proof` | Proved |
| `QS.ZeroHessianCircle_witness.proof` | Proved |
| `QS.ZeroHessianMoments.proof` | Proved |
| `QS.ZeroHessianMoments_witness.proof` | Proved |
| `QS.ZeroHessianRotation.proof` | `QS.CoreZero.Background.critical_gain`, `QS.CoreZero.Background.pressure_elimination`, `QS.NonzeroJoin.carleman_unique_continuation`, `QS.ResonantBand.jet_energy`, `QS.ResonantBand.jet_moment` |
| `QS.ZeroHessianRotation_witness.proof` | Proved |
| `QS.ZeroHessianRotation_witness_quartic.proof` | Proved |
| `QS.ZeroPairingJoin.proof` | `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.ZeroPairingJoin_witness.proof` | Proved |
