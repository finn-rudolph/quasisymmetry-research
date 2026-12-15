# X200 proof review · Places of moving algebraic pressure data (21)

**ACCEPTED for the reduction. [Companion 21](../../lean-pressure/QS/Statements/ParticularPlaces.lean#L15) remains open in Lean.** The [proof](../../lean-pressure/QS/Proofs/ParticularPlaces.lean#L8) reaches exactly the 13 named lemmas below. The zero-norm case is proved. The [separate witness](../../lean-pressure/QS/Proofs/ParticularPlaces_witness.lean#L5) remains an unchanged stub outside the assignment.

## Check at the requested commit

I ran the following in the clean X200 worktree at `899cea72b540a4d3938cc583131743fdd06eca54`, using the [shared slot](INBOX.md). No comparator was requested or run.

```sh
SW_CORES=14-15 SW_MEM_GB=4 SW_TIMEOUT=3600 flock -w 3600 swarm/.state/pressure-slot-3.lock swarm/sw lean-pressure X200 check.sh
```

**PASS, exit 0** in the 4096 MiB scope.

| Check | Result |
|---|---|
| Register and hashes | 174 entries, 136 frozen, 1,119 project files. All frozen hashes matched. |
| Forbidden constructs | 0 hits |
| Build including tests | 9,602 jobs, exit 0. The package has 57 declarations that directly use `sorry`. |
| Axiom audit | 21,274 declarations outside tests. Allowed axioms were `Classical.choice`, `Quot.sound` and `propext`, with `sorryAx` allowed in `QS/Proofs` and `QS/Lib` during development. |

Relative to launch `747602c`, the lane added 213 libraries and 13 proof modules and replaced the stub for 21. The only other changes were lane files. The last commit after `8f84157` changed only the notes and report. The new code credits the selective ports from pressure X199 at `5ebae95`. It uses the assumed `LowerAlgebraicAt` at the specified center. I found no dependency on proofs of 20 or 22, the vacuum theorem or a P6 exclusion. Two redundant `<;>` warnings remain in [SpeedValue](../../lean-pressure/QS/Lib/ParticularPlaceSpeedValue.lean#L40).

## What is proved

Of the 4,204 declarations audited in the 227 changed Lean modules, 4,171 are free of `sorryAx`. The remaining 33 include the 13 missing proofs, their users and `QS.ParticularPlaces.proof`. I also ran the checker's `qsCheckSorries` on intermediate results and `collectAxioms` on selected library lemmas via `swarm/sw lean-pressure X200 lake env lean --stdin` under the same slot lock.

* All the zero-norm ingredients, including `norm_zero`, `Motion.null_regular`, `Motion.null_zero` and `null_pole`, use only the three standard axioms. The proof splits on equality of germs and handles this case before introducing `Orbit`.
* The raw $Q_2,C_{32},Q_3$ identities, the reduced $C,M$ identities, and the general compactness arguments are proved under their respective hypotheses. In particular, `Fast.exclude` proves the new pure-fast contradiction given motion, finite-place data and the fast expansion at every pole. `Tilt.rational`, `Tilt.shape`, `Tilt.double_curve`, `shape_real`, `Spin.relations` and `Pole.choice` are also free of `sorryAx`.
* For nonzero norm the following table gives the exact open dependencies within `QS.PressurePlace.Orbit`. Closing `n_projection` alone would finish the finite nonzero case. At infinity the final proof obtains `InfinityTypes` from `BoundedInfinity` with $\gamma=0$.

| Intermediate result | Status or open lemmas |
|---|---|
| `curve`, `motion`, `q`, `c`, `zero_growth`, `zero_first`, `zero_second`, `finite_polar`, `bounded_shift`, `half_shift` | proved |
| `finite`, `speed_test` | `n_projection` |
| `zero_vanishing` | `zero_one_sided` |
| `zero` | `zero_one_sided`, `zero_slow` |
| `speed_pole` | `fast_coeff` |
| `spin_pole` | `n_projection`, `spin_fine` |
| `tilt_pole` | `linear_coeff`, `n_projection`, `tilt_both` |
| `local_list` | `fast_coeff`, `linear_coeff`, `n_projection`, `spin_fine`, `tilt_both` |
| `half_mixture` | `half_residual` |
| `no_fast` | `fast_coeff`, `n_projection`, `zero_one_sided`, `zero_slow` |
| `no_linear` | `double_test`, `linear_coeff`, `linear_test`, `n_projection`, `zero_one_sided`, `zero_slow` |
| `no_spin` | `n_projection`, `spin_lift`, `spin_test`, `zero_one_sided`, `zero_slow` |
| `pole` | all 13 listed below |

## The 13 new open lemmas

**I accept each of these as an exact, plausible, smaller obligation.** All are whole-body `sorry` theorems in `QS.PressurePlace.Orbit`. None proves 21 by assuming it. The hypotheses shared via [`Orbit`](../../lean-pressure/QS/Proofs/ParticularPlaceState.lean#L12) are the frozen inputs at the given center plus $G\ne0$ as a germ. This allows zeros of $G$ at individual places. Write $K=k^2$, $p=p_d$, $L=p-x$, $G=p^2+Y^2$. The shifted spin $Y$ is $T$ in X151. The [pole predicates](../../lean-pressure/QS/Lib/ParticularPlaceTypes.lean#L21) include the [profile equations](../../lean-pressure/QS/Lib/ParticularPlaceShifts.lean#L19). `All` and `SomeAt` quantify over poles of $k$ in the same field. No unramifiedness or reality of a chosen place is assumed.

### Polynomial input and zeros

1. [`n_projection`](../../lean-pressure/QS/Proofs/ParticularPlaceN.lean#L32) asks for one [weighted polynomial identity](../../lean-pressure/QS/Lib/ParticularPlaceLinear.lean#L18) on the actual jets. The vanishing of $C_{43}$ and differential consequences of earlier rows are available from P5 for [H's subtraction](../X151/infinity.md#degree-reduction). The residual can have arbitrary constant coefficients, but must satisfy all four degree bounds together. Its two uses are the weaker `n_identity` and the linear tilt calculation.
2. [`zero_slow`](../../lean-pressure/QS/Proofs/ParticularPlaceZero.lean#L50) is [D §2](../X151/zero_places.md#L88). The caller has residues $(Kx,Kp,KY)/n\to(J,J,1)$. Only $G$ and $x-Jn/K$ must be bounded. Here $KL\to0$, so division by a leading speed would fail. D uses $V=2Jn(p-JY)/K$ and a triangular reduction instead. The small signed factor follows from the product and the opposite pole.
3. [`zero_one_sided`](../../lean-pressure/QS/Proofs/ParticularPlaceZero.lean#L58) is the last edge of [D §3](../X151/zero_places.md#excluding-a-pole-smaller-than-h). With $Kp,KY\to0$ and $p-JY=O(K)$, it bounds $p+JY$. `pair_final` supplies the small side after the bilinear test. Either sign must work independently of the tilt sign. D treats both, including the exponent-one exception by $C_{42}$.

### Local poles

4. [`fast_coeff`](../../lean-pressure/QS/Proofs/ParticularPlaceFast.lean#L26) starts with bounded $x,Y$ and $L/k\to y$, $y^2=-1/4$. [I](../X151/affine.md#first-corrections-at-infinity) gives $2A^2=-n^2$ for $A=\lim x$, $L-yk=O(1/k)$, $Y-t=O(1/K)$ with the stated `spinConst`, and the two profile equations through order three. The $A/n$ terms retain the complex contributions before separation by reality. `speed_pole` and `fast_lift` use different parts of this same result.
5. [`spin_fine`](../../lean-pressure/QS/Proofs/ParticularPlaceSpin.lean#L28) takes the three leading alternatives and the $\Delta$ equation already available in `spin_pole`. [J](../X151/spin.md#local-restrictions) gives $H=0$, the cleared equation $(d-3JB+9g)(2g-1)+g=0$ at $r=-1$, and rejects $-7/16$ by the order-three $A_{42}$ combination. The cleared equation works also at $g=-1/2$. The other surviving pair is $(-2/3,-1)$.
6. [`tilt_both`](../../lean-pressure/QS/Proofs/ParticularPlaceOptions.lean#L26) rejects only the simultaneous residues $x/k\to A$, $Y/k\to Z$, $A^2=-3711/57904$, $4A^2+Z^2=29/16$ delivered by `line_list`. Both amplitudes are nonzero. Riccati recovers $L/k\to A$. [K](../X151/mixed.md#linear-tilt-with-divergent-spin-is-locally-impossible) obtains the nonzero residual $602796n/1237$ using the higher rows and real profiles.
7. [`linear_coeff`](../../lean-pressure/QS/Proofs/ParticularPlaceOptions.lean#L33) is conditional at each bounded-spin pole with equal leading coefficients of $x,L$ and fixed square $y=-1/9$ or $5/583$. It gives $b_{11}=0$ and common $t,u$ in [`Tilt.Lift`](../../lean-pressure/QS/Lib/ParticularPlaceTilt.lean#L21). In I's coordinate $\xi=1/(Ak)$, $x,L$ start with $1/\xi$ and have zero constant term. The order-two normalized corrections, common across these poles, give $u=(X_2-V_2)/y$ in $K(x-L)-uL=O(1)$. [I](../X151/affine.md#first-corrections-at-infinity) and [L](../X151/algebraic_rigidity.md#linear-tilt-forces-a-rational-curve) fix the required coefficients before any later resonance. `tilt_profile` uses the single-pole consequence and `linear_lift` the uniform one.

### Excluding individual pole classes and mixtures

8. [`double_test`](../../lean-pressure/QS/Proofs/ParticularPlaceTilts.lean#L47) concerns only $b=2$ in $Y=t+bn/K$ when every pole has bounded spin and linear tilt. `no_linear` supplies the affine identities, real $t$, $p=2x$ and $x^2=yK-n^2-nt/K-n^2/K^2$. The simple pole at infinity of this rational function of $K$ justifies [I's even-part test](../X151/affine.md#only-poles-with-linear-tilt) for both $y$ values.
9. [`linear_test`](../../lean-pressure/QS/Proofs/ParticularPlaceTilts.lean#L64) starts at $b\ne2$, $y=5/583$, $z^2=yK-c$, $K(x-z)=ez$, with real parameters and $c>0$ supplied by `no_linear`. The numerator coefficient of [L1](../X151/algebraic_rigidity.md#linear-tilt-forces-a-rational-curve) is $ye$. Substituting it gives exactly $e^2c=n^2$, $c+(b-4)ey=n^2$ and $2nt=4ec-be^2y$. The [remaining elimination](../X151/algebraic_rigidity.md#exact-rejection-of-l2) includes $b=0$, where cancelling the extra factor in $Q_1$ would be invalid.
10. [`spin_lift`](../../lean-pressure/QS/Proofs/ParticularPlacePole.lean#L22) assumes that every pole has divergent spin with the same $(r,g)$. It asks only for common multiples of $f=K(1+x^2/n^2)+1/K$ making $G-gK$ and $Kxp+nY+(1+r)n^2K$ regular there after subtraction. This is [J before J1](../X151/spin.md#global-pole-comparison-fixes-even-the-resonant-jet). The fractional candidates $3/5,3/2$ in J matter for the regular remainders.
11. [`spin_test`](../../lean-pressure/QS/Proofs/ParticularPlacePole.lean#L28) starts after `Spin.relations` has turned those remainders into constants. It excludes this pure class under both J1 identities. [J](../X151/spin.md#a-quadratic-in-a-sinusoid) still has to fix the resonant coefficient, obtain the quadratic relation, and test differential consistency. The constants in the Lean assumptions are complex. The common identities on real germs and nonconstant $f$ allow recovery of their reality.
12. [`half_residual`](../../lean-pressure/QS/Proofs/ParticularPlacePole.lean#L45) needs a bounded half-speed pole, a fast or bounded-spin linear pole and one of [three specific $(d,H,W)$ triples](../../lean-pressure/QS/Lib/ParticularPlaceHalf.lean#L40). `half_mixture` supplies these via `half_shift` and `half_three`. All three triples agree with [P](../X151/level5.md#excluding-mixtures). It remains to retain both resonant equations and use the higher coefficients, including both pairs of resultants in each linear comparison.
13. [`finite_mixture`](../../lean-pressure/QS/Proofs/ParticularPlacePole.lean#L71) is the other comparison needed by `Pole.choice`. It rules out the existence of a fast pole and a bounded-spin linear pole with the common profiles. It allows distinct spin limits, as required for [K's two-limit calculation](../X151/mixed.md#mixed-finite-spins-cannot-occur). It leaves both pure classes to other arguments.

## Additional check on `n_projection`

I compared the coefficients over $\mathbb Q$ using `swarm/sw run X200 -c` and [`pole7.build()`](../X151/pole7.py#L40). This checks the proposed degree bounds against the X151 exporter. The proof that the unrestricted P5 rows imply the identity in Lean is still required.

* Decode the 2,392 terms of [`jet_N_0`](../../lean-pressure/QS/Data/RowLiftJetN.lean) in [base 256](../../lean-pressure/QS/Data/RowLiftBase.lean#L20), with slots 19–24 zero and slots 31–34 set to $b_{03},j_2,j_4,j_2/n^2$ as in [`auxData`](../../lean-pressure/QS/Lib/ParticularPlaceInputs.lean#L26). This leaves 2,143 terms. The [register](../../lean-pressure/STATEMENTS.md#L95) marks this data file `draft M190`. I separately checked its SHA-256 against the recorded digest and it matched.
* Add [`nLeading`](../../lean-pressure/QS/Lib/ParticularPlaceN.lean#L25), subtract $360N$ from the unrestricted exporter and reduce using `a.red` in its Laurent ring. I obtained 105 terms with integer coefficients. The remainder uses no jets above order six.
* For each monomial let $q$ be the net $k$ exponent, $t$ the number of spin factors counting multiplicity, and $d$ the weight giving $x$ weight one, $D^ip$ weight $i+1$ and $D^iY$ weight $i$, with other weights zero. The respective maxima of $(d+t,q,q+t,q+d+t)$ were $(4,2,3,6)$ against limits $(4,3,3,6)$. Thus the same remainder works for all four tests.

## GAPs and frozen statements

The [lane report](result.md) and [notes](NOTES.md) report no mathematical GAP. I found none in the statement comparisons. The changed arguments for finite tests, pure fast poles and the affine parameters are checked implications with the dependencies above. The local coefficient lifts and final eliminations remain substantial formal work. No change to any frozen statement was proposed or made.

## Graph evidence

For [8760daf8](../../knowledge/graph/8760daf8.md), the following evidence covers only the named results with their stated hypotheses. Companion 21 remains conditional.

Lean: QS.PressurePlace.Face.raw_germ, commit 899cea72b540a4d3938cc583131743fdd06eca54, check passed

Lean: QS.PressurePlace.Rows.m_germ, commit 899cea72b540a4d3938cc583131743fdd06eca54, check passed

Lean: QS.PressurePlace.Motion.null_zero, commit 899cea72b540a4d3938cc583131743fdd06eca54, check passed

Lean: QS.PressurePlace.null_pole, commit 899cea72b540a4d3938cc583131743fdd06eca54, check passed

Lean: QS.PressurePlace.Orbit.zero_growth, commit 899cea72b540a4d3938cc583131743fdd06eca54, check passed

Lean: QS.PressurePlace.Fast.exclude, commit 899cea72b540a4d3938cc583131743fdd06eca54, check passed

Lean: QS.PressurePlace.Tilt.shape, commit 899cea72b540a4d3938cc583131743fdd06eca54, check passed

Lean: QS.PressurePlace.Spin.relations, commit 899cea72b540a4d3938cc583131743fdd06eca54, check passed

## Package status at this commit

All 88 entries are frozen. The check reports 44 proved and 44 with outstanding dependencies, counting witnesses separately. The second column uses the checker's names. A stub for `X.proof` appears as `X`.

| Declaration | Status or named `sorry` dependencies |
|---|---|
| `QS.ActiveClockField.proof` | `QS.ActiveClockField` |
| `QS.ActiveClockField_witness.proof` | `QS.ActiveClockField_witness` |
| `QS.AngularDefect.proof` | proved |
| `QS.AngularDefect_witness.proof` | proved |
| `QS.AngularRigidity.proof` | `QS.BinormalKernelRotation`, `QS.DefiniteCircle`, `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants`, `QS.ZeroHessianRotation`, `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.AngularRigidity_witness_resonant.proof` | proved |
| `QS.AngularRigidity_witness_varying.proof` | proved |
| `QS.AxialStrength.proof` | proved |
| `QS.AxialStrength_witness.proof` | proved |
| `QS.BinormalKernelRotation.proof` | `QS.BinormalKernelRotation` |
| `QS.BinormalKernelRotation_witness.proof` | proved |
| `QS.BinormalMixedRigidity.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row4_reduced` |
| `QS.BinormalMixedRigidity_witness.proof` | `QS.BinormalMixedRigidity_witness` |
| `QS.BinormalSliceRigidity.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.rows`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes` |
| `QS.BinormalSliceRigidity_witness.proof` | `QS.BinormalSliceRigidity_witness` |
| `QS.BinormalTraceRotation.proof` | proved |
| `QS.BinormalTraceRotation_witness.proof` | proved |
| `QS.CircleRotation.proof` | `QS.BinormalKernelRotation`, `QS.ZeroHessianRotation` |
| `QS.CircleRotation_witness.proof` | proved |
| `QS.ClockCurveExclusion.proof` | `QS.ClockCurveExclusion` |
| `QS.ClockCurveExclusion_witness.proof` | `QS.ClockCurveExclusion_witness` |
| `QS.ClosedFrenetCircle.proof` | proved |
| `QS.ClosedFrenetCircle_witness.proof` | proved |
| `QS.CoreActionExtension.proof` | proved |
| `QS.CoreActionExtension_witness.proof` | proved |
| `QS.CubicFirstExclusion.proof` | `QS.CubicFirstExclusion` |
| `QS.CubicFirstExclusion_witness.proof` | `QS.CubicFirstExclusion_witness` |
| `QS.DefiniteBoozerDisk.proof` | proved |
| `QS.DefiniteBoozerDisk_witness.proof` | `QS.DefiniteBoozerDisk_witness` |
| `QS.DefiniteCircle.proof` | `QS.DefiniteCircle` |
| `QS.DefiniteCircle_witness.proof` | `QS.DefiniteCircle_witness` |
| `QS.ForceFreeProfile.proof` | `QS.BinormalKernelRotation`, `QS.DefiniteCircle`, `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants`, `QS.ZeroHessianRotation`, `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.ForceFreeProfile_witness.proof` | proved |
| `QS.FormalRotation.proof` | proved |
| `QS.FormalRotation_witness.proof` | proved |
| `QS.IndependentClockDimension.proof` | `QS.IndependentClockDimension` |
| `QS.IndependentClockDimension_witness.proof` | `QS.IndependentClockDimension_witness` |
| `QS.IndependentClockExclusion.proof` | `QS.IndependentClockExclusion` |
| `QS.IndependentClockExclusion_witness.proof` | `QS.IndependentClockExclusion_witness` |
| `QS.JointBoozerAtlas.proof` | proved |
| `QS.JointBoozerAtlas_witness.proof` | proved |
| `QS.MagneticTimeAnalytic.proof` | proved |
| `QS.MagneticTimeAnalytic_witness.proof` | proved |
| `QS.NonzeroPairingJoin.proof` | proved |
| `QS.NonzeroPairingJoin_witness.proof` | proved |
| `QS.ParticularAlgebraicity.proof` | `QS.ParticularAlgebraicity` |
| `QS.ParticularAlgebraicity_witness.proof` | `QS.ParticularAlgebraicity_witness` |
| `QS.ParticularConics.proof` | `QS.ParticularConics` |
| `QS.ParticularConics_witness.proof` | `QS.ParticularConics_witness` |
| `QS.ParticularPlaces.proof` | `QS.PressurePlace.Orbit.double_test`, `QS.PressurePlace.Orbit.fast_coeff`, `QS.PressurePlace.Orbit.finite_mixture`, `QS.PressurePlace.Orbit.half_residual`, `QS.PressurePlace.Orbit.linear_coeff`, `QS.PressurePlace.Orbit.linear_test`, `QS.PressurePlace.Orbit.n_projection`, `QS.PressurePlace.Orbit.spin_fine`, `QS.PressurePlace.Orbit.spin_lift`, `QS.PressurePlace.Orbit.spin_test`, `QS.PressurePlace.Orbit.tilt_both`, `QS.PressurePlace.Orbit.zero_one_sided`, `QS.PressurePlace.Orbit.zero_slow` |
| `QS.ParticularPlaces_witness.proof` | `QS.ParticularPlaces_witness` |
| `QS.PeriodicMomentRigidity.proof` | proved |
| `QS.PeriodicMomentRigidity_witness.proof` | proved |
| `QS.PreferredHelicity.proof` | proved |
| `QS.PressureP6Rigidity.proof` | `QS.PressureP6Rigidity` |
| `QS.PressureP6Rigidity_witness.proof` | `QS.PressureP6Rigidity_witness` |
| `QS.PressureRigidity.proof` | `QS.BinormalKernelRotation`, `QS.DefiniteCircle`, `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants`, `QS.ZeroHessianRotation`, `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.PressureRows.proof` | `QS.PressureRows` |
| `QS.PressureRows_witness.proof` | `QS.PressureRows_witness` |
| `QS.PrimitiveRanks.proof` | proved |
| `QS.PrimitiveRanks_witness.proof` | proved |
| `QS.PropagateRotation.proof` | `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.PropagateRotation_witness.proof` | proved |
| `QS.QuarticRigidity.proof` | `QS.QuarticRigidity` |
| `QS.QuarticRigidity_witness.proof` | `QS.QuarticRigidity_witness` |
| `QS.RadialTransport.proof` | proved |
| `QS.RadialTransport_witness.proof` | `QS.RadialTransport_witness` |
| `QS.RankOneCircle.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants` |
| `QS.RankOneCircle_witness.proof` | `QS.RankOneCircle_witness` |
| `QS.RankOneDisk.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.rows` |
| `QS.RankOneDisk_witness.proof` | `QS.RankOneDisk_witness` |
| `QS.RegularAngularAction.proof` | proved |
| `QS.RegularAngularAction_witness.proof` | proved |
| `QS.ResonantAzimuthal.proof` | proved |
| `QS.ResonantAzimuthal_witness.proof` | proved |
| `QS.SingularDefectBounds.proof` | proved |
| `QS.SingularDefectBounds_witness.proof` | proved |
| `QS.TransverseKernelRigidity.proof` | `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants` |
| `QS.TransverseKernelRigidity_witness.proof` | `QS.TransverseKernelRigidity_witness` |
| `QS.ZeroHessianCircle.proof` | proved |
| `QS.ZeroHessianCircle_witness.proof` | proved |
| `QS.ZeroHessianMoments.proof` | proved |
| `QS.ZeroHessianMoments_witness.proof` | proved |
| `QS.ZeroHessianRotation.proof` | `QS.ZeroHessianRotation` |
| `QS.ZeroHessianRotation_witness.proof` | proved |
| `QS.ZeroHessianRotation_witness_quartic.proof` | proved |
| `QS.ZeroPairingJoin.proof` | `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.ZeroPairingJoin_witness.proof` | proved |
