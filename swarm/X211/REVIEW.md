# X211 proof review · Curvature algebraic over the clock (25)

**ACCEPTED for the reduction. [Statement 25](../../lean-pressure/QS/Statements/ClockCurveExclusion.lean) remains open in Lean.** Its [proof](../../lean-pressure/QS/Proofs/ClockCurveExclusion.lean) reaches exactly the 24 named lemmas reviewed below. Both `QS.ActiveClockField.proof` (24) and `QS.PressureRows.proof` (19) are proved. Only the increment clause of 19 is used at the entry point. The separate [P5 witness](../../lean-pressure/QS/Proofs/ClockCurveExclusion_witness.lean) is an unchanged stub outside X211 and contributes no dependency to 25.

## Check at the requested commit

I ran `swarm/sw lean-pressure X211 check.sh` at `ed4c951b15dbd4d6cf1d5071984408747ce24ab7` in the clean X211 worktree, on cores 8–11 in the 5120 MiB scope. **PASS, exit 0.** No comparator was requested or run.

| Check | Result |
|---|---|
| Register and hashes | 174 entries, 136 frozen, 1,771 project files. All frozen hashes matched. |
| Forbidden constructs | 0 hits |
| Incremental build including tests | 10,914 jobs. Across the package 75 declarations directly use `sorry`. |
| Axiom audit | 36,353 declarations outside tests. The checker allows `Classical.choice`, `Quot.sound` and `propext`, plus `sorryAx` in `QS/Lib` and `QS/Proofs` during development. |
| [Statement status](#package-status) | 48 proved and 40 with open dependencies, including witnesses. All 88 entries are frozen. |

Relative to launch `661f942`, X211 changed 128 library modules and eight proof modules under `lean-pressure/QS`. The last commit after `c91114c` changed only lane files. Of 2,920 declarations audited in the 136 changed modules, 2,865 are free of `sorryAx`, including all 2,851 in the new libraries. The other 55 consist of the 24 open lemmas and 31 declarations that depend on them.

## What the check establishes for X211

The axiom audit clears [the curvature pole at every end](../../lean-pressure/QS/Proofs/ClockCurveExclusionLocal.lean#L50) under the increment hypothesis. It also clears the [first coefficients of all four scaled rows](../../lean-pressure/QS/Lib/ClockCurveExclusionLift.lean#L260) given an expansion and the leading profile, and the [bounded remainder for the scaled $G+K$](../../lean-pressure/QS/Lib/ClockCurveExclusionSecondHalf.lean#L142) in the fractional case. In the slow case the [orbit construction](../../lean-pressure/QS/Lib/ClockCurveExclusionSpinEnd.lean#L82) and [final obstruction](../../lean-pressure/QS/Lib/ClockCurveExclusionSlowEnd.lean#L17) are proved under their respective hypotheses.

For P, [`TwoLines.radical`](../../lean-pressure/QS/Lib/ClockCurveExclusionTwoLines.lean#L135) and [`Ramification.branch`](../../lean-pressure/QS/Lib/ClockCurveExclusionRamification.lean#L269) are proved. Their application [`Full.no_double`](../../lean-pressure/QS/Proofs/ClockCurveExclusionBranch.lean#L77) assumes the two-value bound and still reaches five open lemmas. The bound itself requires `Full.resonant_poly`. This distinction matters for graph evidence.

I also ran the checker's `qsCheckSorries` on selected names with `swarm/sw lean-pressure X211 lake env lean --stdin`, importing `QS.Proofs.ClockCurveExclusion`. The numbers refer to the individual verdicts below. These are transitive dependencies of the current proofs. A shared lemma can introduce dependencies from both sides of a case split, as `finite_bounds` does for the two bounded filters.

| Result in `QS.ClockCurve.Curve` | Open lemmas |
|---|---|
| `EndPlace.k_pole` | proved |
| `EndPlace.local_type`, `FullAt.expand`, `Common.sum_top` | 1–3 |
| `Full.regular` | 1–13 |
| `Full.no_double` | 1–3, 6–7 |
| `Full.shared` | 1–14 |
| `FullAt.half_test` | 1–3, 15 |
| `Common.clean` | 1–13, 15–18 |
| `NoEarly.refine_all` | 1–3, 19 |
| `Full.filter` | 1–5, 15, 19, 24 |
| `Slow.filter` | 4–5, 20 |
| `Half.exclude` | 4–8, 21 |
| `Matched.exclude` | 4–8, 22 |
| `Chart.nonreal_filter` | 23 |
| `Chart.real_filter` | 24 |
| `Full.exclude` | 1–19, 23–24 |
| `exclude` and `QS.ClockCurveExclusion.proof` | 1–24 |

## Review of the 24 open lemmas

I accept each as an exact, plausible, smaller obligation. All 24 use a whole-body `sorry`. I checked the hypotheses against the calls and the conclusions against [X179 §25](../X179/result.md#25-the-curve-exclusion-and-proof-obligations), [X152's review of H–R](../X152/REVIEW.md#the-algebraic-exclusion-r) and the sources below. The verdict concerns the statements. The source eliminations still need Lean proofs.

Except for the last two, names below are relative to `QS.ClockCurve.Curve`. The shared [`Curve`](../../lean-pressure/QS/Lib/ClockCurveExclusionCurve.lean) contains the real data, compatibility, Riccati and all ten Taylor rows, activity, motion and finite clock state. [`reduce`](../../lean-pressure/QS/Lib/ClockCurveExclusionCurve.lean#L38) gets these at the **same** center from 24 and the assumed algebraicity. The signed phase satisfies $Dz=i n z$. An end has $\operatorname{ord}z<0$, and an ordinary place has $\operatorname{ord}z=0$. The orders allow ramification. An order trivial on the curve gives the ordinary unit bounds immediately. Here $K=k^2$, $A=Kx/n$, $F=f/2$ in X152 notation, $G=p^2+Y^2$, and the Lean parameter $g=-(\Delta+1/2+iB)/3$ equals $t^2$ on the divergent full-speed branch.

### [Local](../../lean-pressure/QS/Proofs/ClockCurveExclusionLocal.lean) · 9

1. `EndPlace.bounded_parameters` takes a curvature pole, regular $T$ and the two possible tilt limits supplied by Riccati. [B1](../X152/fourier.md) and [I §4](../X152/poles.md#4-bounded-spin-level-six) select $x\to-in$ and index $1/2$ or $1$. The [support and profiles](../../lean-pressure/QS/Lib/ClockCurveExclusionCases.lean#L23) agree, including the required $(4,2)$ at half speed. Excluding $3/4$ needs the level-six rows.
2. `EndPlace.divergent_rates` starts with a pole and singular $T$. [C](../X152/spin.md) and [I §§1–3](../X152/poles.md) give the slow profile or equal orders of $k,z$, the signed limit and $Y/k\to t\ne0$. It leaves the first corrections to the subsequent argument. The discarded $3/4$ balance with spin of order $k^{2/3}$ differs from the retained speed $2/3$.
3. `EndPlace.three_fifths` excludes just the lower fractional resonance. The caller supplies $g=-1$, the profile, a term of order $3/5$, $b\ne0$ and $5ia+6nbt=0$. In [X151 J](../X151/spin.md#local-restrictions) the two variations are $ia/n,b/t$, in ratio $6:5$ since $t^2=-1$. The conclusion $(224:\mathbb C)=0$ encodes a contradiction. The order-$6/5$ computation itself remains open, including the [forced transfer](../X152/global.md#2-a-local-identity-for-all-oscillators-at-full-speed) that excludes interaction with a $1/5$ term.
4. `finite_zero` takes an ordinary zero with the first pair absent. [D](../X151/zero_places.md) and [J §1](../X152/global.md#1-transfer-at-ordinary-places) give a local sign $j$, bounded $x-jn/K,Kp$ and either $(p-jY)/K$ bounded or $p,Y,G/K$ bounded. The [disjunction](../../lean-pressure/QS/Lib/ClockCurveExclusionOrdinary.lean) keeps the weak case needed for derivative control.
5. `finite_unit` takes the corresponding ordinary unit. The finite-pole and polar tests in [J §1](../X152/global.md#1-transfer-at-ordinary-places) bound all of $x,p,Y$ with the second pair still allowed. Both this and `finite_zero` feed `finite_ord`.
6. `first_zero` assumes the first pair is present at the Taylor center and treats an ordinary curvature zero. [M part 1](../X152/firstplaces.md) bounds $Kp,A,G$ and permits a pole of $F$ only at $d_0=33/16$, $I_2=B=0$. The separate $Kp$ bound is needed for $DK$ in `free_rates`.
7. `first_unit` uses [M part 2](../X152/firstplaces.md#finite-nonzero-curvature) at a unit. It retains regular $G$ and restricts a pole of $F$ to $d_0=3$, $B=c_{21}=0$. Since a component pole there requires $d_0=3$, the additional $p,Y$ bounds at $26/3$ used for P are justified.
8. `ordinary_table` takes a pole with no first pair and $B=c_{21}=0$. Its callers obtain the two zeros from a small profile or the absent second pair at full speed. The [table](../../lean-pressure/QS/Lib/ClockCurveExclusionProfiles.lean) agrees with J §1 and [X151 J](../X151/spin.md#why-every-infinity-now-has-the-same-type), including the fast formula and all three linear rows with $d_0=-8/9,8+400/583,177/4$.
9. `ordinary_partner` uses `Full` and at least one of the two early pairs at a pole. [L §§1–2](../X152/mixed.md) and [M part 3](../X152/firstplaces.md#ordinary-curvature-poles-of-slope-at-most-one) give $B=c_{21}=0$ and a fast or linear partner. The requested regular combinations are $G+K/2-F$ and $G-20K/583$. The half factor in $F$ matters. Both leading orders must cancel.

### [Mixed](../../lean-pressure/QS/Proofs/ClockCurveExclusionMixed.lean) · 4

[`Full.regular`](../../lean-pressure/QS/Proofs/ClockCurveExclusionMixed.lean#L69) assumes an ordinary pole for contradiction and derives a common $(r,L)$, the nonzero second pair, the corresponding quadratic in $g$ and the Laurent identity for the regular combination. It then splits on the first pair. These are four restricted contradictions. The higher jets are still part of each obligation. The simultaneous $(2,2),(3,3)$ case survives to this test when $(1,1)$ is absent.

10. `fast_mixed` uses [L §3](../X152/mixed.md#3-final-lifts) without the first pair. The two ordinary $C$ equations and the logarithmic lift through five leave the $M_4,M_5,H_4,H_5$ test over $1228g^2-172g-3=0$.
11. `linear_mixed` uses the same source through four over $8497225g^2+14984849g+5666416=0$. Both signs of the second sine in the shifted $I_4$ equation must yield the $M_3,M_4,H_4$ contradiction.
12. `fast_first` adds the first pair. [N](../X152/ordinaryfirst.md) also needs rationality and the reflected $K(Y-Y_0)$ identities. The two final quadratics include the norm of the possibly zero $M_3$ pivot, so its vanishing cannot simply be divided out.
13. `linear_first` is N's linear case. The nonzero first amplitude justifies the $Q_3$ pivot. The [residue calculation](../X152/ordinaryfirst.md#extra-information-for-linear-poles) must keep both counts of poles, one and two, and the projection must also exclude the conjugate root.

### [Branch](../../lean-pressure/QS/Proofs/ClockCurveExclusionBranch.lean) · 5

14. `Full.resonant_poly` takes $g=-1$, first pair present and second absent. [P](../X152/branch.md#degree-at-most-two) and [the coefficient output](../X152/hfree.txt) give $62L^2+(44W-164)L+b=0$ after multiplying by 15. The single $b$ quantified **before** the places is essential for `Full.two_values`. The lemma asks only for this quadratic.
15. `Expansion.half_rows` takes the $g=-1/4$ expansion, coefficient equations and a nonzero order-$3/2$ variation with its linear cancellation. [Q](../X152/exception.md#L15) and [the lift](../X152/hfree.txt) support both order-$5/2$ rows $12W+10L-7d_0-2=0$ and $108W+6L+33d_0+80=0$. Only the last coefficient equation assumes Laurent $G+K$. This lets the unforced case use the first two rows alone. With the extra equation the first row gives $37d_0=119$, excluding both exceptional values.
16. `Common.rational_A` takes common end data, an actual ordinary pole of $F$ at $d_0=3$ and Laurent $K,G$. The target is $A\in\mathbb C(z)$. [Q's two $X_2$ pivots](../X152/exception.md#from-common-principal-parts-to-rationality) can vanish together only at $9/5$. The original uniqueness argument is available even if the alternative argument in `result.md` is set aside.
17. `Common.multiple` adds Laurent $A$ on the $33/16$ branch. [Q](../X152/exception.md#L107) counts a conjugate pair of multiple zeros of $K$ and uses the local shifted Riccati equation. `Common.clean` supplies the Laurent conclusion after bounding $A$ at all ordinary places.
18. `Common.residue` instead takes rational $A$ at $3$. [Q](../X152/exception.md#L132) uses the expansion through order two at $K=4I_2^2$. Both the divisibility argument for one pair and the conflicting constant and linear coefficients for two pairs are needed.

**A dependency to retain in future proofs.** The statements of `first_zero` and `first_unit` give bounds and profile restrictions. For 17 and 18, the exceptional first cosine values $-23jn/8,-4jn$, the bound on $(p-jY)/K$ at an exceptional zero and the limit $K=4I_2^2$ at a unit still need to come from [M](../X152/firstplaces.md). The full `Curve` and the exceptional place are available in each case. There is no hidden requirement for a caller to supply those residues.

### [Spin](../../lean-pressure/QS/Proofs/ClockCurveExclusionSpin.lean) · 2

19. `NoEarly.order_two` assumes the three specified absences, both affine identities and the integral principal parts at all ends with common $L$. [X151 J1](../X151/spin.md#global-pole-comparison-fixes-even-the-resonant-jet) compares second jets with $P=2-L$. The factors $4P-9$ and $54Pg+5P-88g-7$ cannot vanish together on the permitted profiles. The target asks for the same **real** constant in $n^2F-2grz$ for every choice of end and compatible $r$. Conjugation is needed. The stronger error bound is handled separately in [Order](../../lean-pressure/QS/Lib/ClockCurveExclusionOrder.lean).
20. `Slow.estimates` starts with the slow signature and mode absences plus a curvature pole at every end. `Slow` itself does not assert the local rate. Recover speed $2/3$ from [I](../X152/poles.md) and the incompatible profiles before applying [X151 J](../X151/spin.md). X151 uses $r=-2/3$ and $t_0^2=-1$ here. Its $g=t_0^2$ differs from Lean's `u.g`, which is $-2/3$ for this profile. J2 and J3 give $a=-n^2/9$ and $v=V_1-1/2=(28W-91d_0+620)/252$, matching the requested `SpinTop`. The $b_{20}$ equation also matches. The final cubic is separate.

### [Filters](../../lean-pressure/QS/Proofs/ClockCurveExclusionFilters.lean) · 2

The calls have the exact conic, real mean $a>1$ and nonzero $U$ with $U\bar U=a^2-1$. The two exponents of $V$ give the two different [A §§4–5](../X152/axis.md#4-the-forced-harmonic-filters) projections.

21. `Half.filter` takes $V=Uz$. It keeps both phases of $(3,1)$ and the required $(4,2)$. Including $C_{52}[4,0]$ gives the source gcd $a^2+9/4$ from the two degree-30 eliminants.
22. `Matched.filter` takes $V=Uz^2$ and allows the second pair. One must first remove the antiperiodic cubic contribution and prove $I_2\ne0$ before cancelling it. The two $Q_5$ tests give the source gcd $a^2+1$ from degrees 144 and 236. The P5 witness does not supply these rows.

### [Elimination](../../lean-pressure/QS/Proofs/ClockCurveExclusionElimination.lean) · 2

These two names are relative to `QS.ClockCurve.Rational`. Both are purely rational-function obstructions. I checked the [inputs and three rows](../../lean-pressure/QS/Lib/ClockCurveExclusionPull.lean), [jet reconstruction](../../lean-pressure/QS/Lib/ClockCurveExclusionParam.lean) and [callers](../../lean-pressure/QS/Proofs/ClockCurveExclusionAngular.lean) against [O](../X152/regular.md). The parameters are complex, so only the stated equations and guards may be used.

23. `complex_elimination` takes the two profile equations at $g,t$ and the sum and difference relations. $H\ne0$ and $g\ne t$ justify separating opposite powers and dividing their difference. The $X^2$ and $X^{-2}$ coefficients of $n^2 K$ are $g$ and $tH^2$, so $K$ is nonzero. O's [fourteen-equation projection](../X152/angular.txt) needs only $Q,C$.
24. `real_elimination` includes $a^2=m^2v(v-1)$ and the nonzero factors $n,g,a,m,v,v-1,24v-7,4m+1$. The [phase](../../lean-pressure/QS/Lib/ClockCurveExclusionCircle.lean) is nonconstant and $K$ has nonzero quadratic term. The [projection](../X152/real.txt) treats $4vm+v-m=0$ separately before using the minors and gcd $m^{59}(4m+1)^{61}$. It does not divide by the first amplitude, which is important for the unforced use.

## GAPs and frozen statements

No mathematical GAP was reported in [the notes](NOTES.md) or [the report](result.md), and I found none in these statements or their use. No frozen change was proposed. The new quadratic radical argument for P still needs its order-two input and ordinary regularity. The suggested alternative for Q at $d_0=3$ is explicitly unformalized. Neither is a reason to mark 25 proved.

## Graph evidence

For [aaa773f7](../../knowledge/graph/aaa773f7.md), these lines cover only the indicated lemmas with their own hypotheses. The audit found only the three standard axioms for each. There is no proof evidence here for the whole of 25.

Lean: QS.ClockCurve.Curve.EndPlace.k_pole, commit ed4c951b15dbd4d6cf1d5071984408747ce24ab7, check passed

Lean: QS.ClockCurve.Curve.Expansion.coeff, commit ed4c951b15dbd4d6cf1d5071984408747ce24ab7, check passed

Lean: QS.ClockCurve.Curve.Expansion.sum_bound, commit ed4c951b15dbd4d6cf1d5071984408747ce24ab7, check passed

Lean: QS.ClockCurve.Curve.Ramification.branch, commit ed4c951b15dbd4d6cf1d5071984408747ce24ab7, check passed

Lean: QS.ClockCurve.Curve.SpinTop.orbit, commit ed4c951b15dbd4d6cf1d5071984408747ce24ab7, check passed

Lean: QS.ClockCurve.Low.Model.excluded, commit ed4c951b15dbd4d6cf1d5071984408747ce24ab7, check passed

## Package status

The following table reproduces all frozen `X.proof` rows in the check. For each open statement the right column names every declaration in its dependency closure that directly uses `sorry`. For a stub the checker drops the final `.proof`.

| Statement | Proved or open dependencies |
|---|---|
| `QS.ActiveClockField.proof` | proved |
| `QS.ActiveClockField_witness.proof` | `QS.ActiveClockField_witness` |
| `QS.AngularDefect.proof` | proved |
| `QS.AngularDefect_witness.proof` | proved |
| `QS.AngularRigidity.proof` | `QS.CoreZero.Background.critical_gain`, `QS.CoreZero.Background.pressure_elimination`, `QS.DefiniteCircle`, `QS.RankMixed.formal_moving_arc`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants`, `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.AngularRigidity_witness_resonant.proof` | proved |
| `QS.AngularRigidity_witness_varying.proof` | proved |
| `QS.AxialStrength.proof` | proved |
| `QS.AxialStrength_witness.proof` | proved |
| `QS.BinormalKernelRotation.proof` | proved |
| `QS.BinormalKernelRotation_witness.proof` | proved |
| `QS.BinormalMixedRigidity.proof` | `QS.RankMixed.formal_moving_arc` |
| `QS.BinormalMixedRigidity_witness.proof` | `QS.BinormalMixedRigidity_witness` |
| `QS.BinormalSliceRigidity.proof` | `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.slice_vanishes` |
| `QS.BinormalSliceRigidity_witness.proof` | `QS.BinormalSliceRigidity_witness` |
| `QS.BinormalTraceRotation.proof` | proved |
| `QS.BinormalTraceRotation_witness.proof` | proved |
| `QS.CircleRotation.proof` | `QS.CoreZero.Background.critical_gain`, `QS.CoreZero.Background.pressure_elimination` |
| `QS.CircleRotation_witness.proof` | proved |
| `QS.ClockCurveExclusion.proof` | `QS.ClockCurve.Curve.Common.multiple`, `QS.ClockCurve.Curve.Common.rational_A`, `QS.ClockCurve.Curve.Common.residue`, `QS.ClockCurve.Curve.EndPlace.bounded_parameters`, `QS.ClockCurve.Curve.EndPlace.divergent_rates`, `QS.ClockCurve.Curve.EndPlace.three_fifths`, `QS.ClockCurve.Curve.Expansion.half_rows`, `QS.ClockCurve.Curve.Full.resonant_poly`, `QS.ClockCurve.Curve.Half.filter`, `QS.ClockCurve.Curve.Matched.filter`, `QS.ClockCurve.Curve.NoEarly.order_two`, `QS.ClockCurve.Curve.Slow.estimates`, `QS.ClockCurve.Curve.fast_first`, `QS.ClockCurve.Curve.fast_mixed`, `QS.ClockCurve.Curve.finite_unit`, `QS.ClockCurve.Curve.finite_zero`, `QS.ClockCurve.Curve.first_unit`, `QS.ClockCurve.Curve.first_zero`, `QS.ClockCurve.Curve.linear_first`, `QS.ClockCurve.Curve.linear_mixed`, `QS.ClockCurve.Curve.ordinary_partner`, `QS.ClockCurve.Curve.ordinary_table`, `QS.ClockCurve.Rational.complex_elimination`, `QS.ClockCurve.Rational.real_elimination` |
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
| `QS.ForceFreeProfile.proof` | `QS.CoreZero.Background.critical_gain`, `QS.CoreZero.Background.pressure_elimination`, `QS.DefiniteCircle`, `QS.RankMixed.formal_moving_arc`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants`, `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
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
| `QS.ParticularAlgebraicity.proof` | `QS.ParticularAlg.fast_branch`, `QS.ParticularAlg.fast_early`, `QS.ParticularAlg.fast_pair`, `QS.ParticularAlg.signed_limits` |
| `QS.ParticularAlgebraicity_witness.proof` | `QS.ParticularAlgebraicity_witness` |
| `QS.ParticularConics.proof` | `QS.ParticularAlg.fast_branch`, `QS.ParticularAlg.fast_early`, `QS.ParticularAlg.fast_pair`, `QS.ParticularAlg.signed_limits`, `QS.PressurePlace.Orbit.double_test`, `QS.PressurePlace.Orbit.fast_coeff`, `QS.PressurePlace.Orbit.finite_mixture`, `QS.PressurePlace.Orbit.half_residual`, `QS.PressurePlace.Orbit.linear_coeff`, `QS.PressurePlace.Orbit.linear_test`, `QS.PressurePlace.Orbit.n_projection`, `QS.PressurePlace.Orbit.spin_fine`, `QS.PressurePlace.Orbit.spin_lift`, `QS.PressurePlace.Orbit.spin_test`, `QS.PressurePlace.Orbit.tilt_both`, `QS.PressurePlace.Orbit.zero_one_sided`, `QS.PressurePlace.Orbit.zero_slow` |
| `QS.ParticularConics_witness.proof` | `QS.ParticularConics_witness` |
| `QS.ParticularPlaces.proof` | `QS.PressurePlace.Orbit.double_test`, `QS.PressurePlace.Orbit.fast_coeff`, `QS.PressurePlace.Orbit.finite_mixture`, `QS.PressurePlace.Orbit.half_residual`, `QS.PressurePlace.Orbit.linear_coeff`, `QS.PressurePlace.Orbit.linear_test`, `QS.PressurePlace.Orbit.n_projection`, `QS.PressurePlace.Orbit.spin_fine`, `QS.PressurePlace.Orbit.spin_lift`, `QS.PressurePlace.Orbit.spin_test`, `QS.PressurePlace.Orbit.tilt_both`, `QS.PressurePlace.Orbit.zero_one_sided`, `QS.PressurePlace.Orbit.zero_slow` |
| `QS.ParticularPlaces_witness.proof` | `QS.ParticularPlaces_witness` |
| `QS.PeriodicMomentRigidity.proof` | proved |
| `QS.PeriodicMomentRigidity_witness.proof` | proved |
| `QS.PreferredHelicity.proof` | proved |
| `QS.PressureP6Rigidity.proof` | `QS.PressureP6Rigidity` |
| `QS.PressureP6Rigidity_witness.proof` | `QS.PressureP6Rigidity_witness` |
| `QS.PressureRigidity.proof` | `QS.CoreZero.Background.critical_gain`, `QS.CoreZero.Background.pressure_elimination`, `QS.DefiniteCircle`, `QS.RankMixed.formal_moving_arc`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants`, `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.PressureRows.proof` | proved |
| `QS.PressureRows_witness.proof` | `QS.PressureRows_witness` |
| `QS.PrimitiveRanks.proof` | proved |
| `QS.PrimitiveRanks_witness.proof` | proved |
| `QS.PropagateRotation.proof` | `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.PropagateRotation_witness.proof` | proved |
| `QS.QuarticRigidity.proof` | `QS.QuarticRigidity` |
| `QS.QuarticRigidity_witness.proof` | `QS.QuarticRigidity_witness` |
| `QS.RadialTransport.proof` | proved |
| `QS.RadialTransport_witness.proof` | `QS.RadialTransport_witness` |
| `QS.RankOneCircle.proof` | `QS.RankMixed.formal_moving_arc`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants` |
| `QS.RankOneCircle_witness.proof` | `QS.RankOneCircle_witness` |
| `QS.RankOneDisk.proof` | proved |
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
| `QS.ZeroHessianRotation.proof` | `QS.CoreZero.Background.critical_gain`, `QS.CoreZero.Background.pressure_elimination` |
| `QS.ZeroHessianRotation_witness.proof` | proved |
| `QS.ZeroHessianRotation_witness_quartic.proof` | proved |
| `QS.ZeroPairingJoin.proof` | `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.ZeroPairingJoin_witness.proof` | proved |
