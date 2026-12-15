# X213 proof review · Dimension with an independent clock (27)

**ACCEPTED for the reduction. Companion 27 remains open in Lean.** The [proof](../../lean-pressure/QS/Proofs/IndependentClockDimension.lean#L9) has exactly three unfinished dependencies. They concern the classification of moving projective directions and two calculations on the isotropic branch H1. The [witness](../../lean-pressure/QS/Proofs/IndependentClockDimension_witness.lean#L5) is an unchanged, separate placeholder outside the assignment.

## Independent pressure check

I ran the following at `9c4218690543bf5fb1aeacc1a2a2a1314b19e9a0` from the clean worktree root, on cores 14–15 in the 5120 MiB scope. The run took 18 min 7.49 s including the shared queue. No comparator was requested or run.

```sh
SW_MEM_GB=5 SW_TIMEOUT=3600 swarm/sw lean-pressure X213 check.sh
```

**PASS, exit 0.**

| Check | Result |
|---|---|
| Register and hashes | 174 rows, all 136 frozen hashes matched, 1,750 project files |
| Forbidden constructs | 0 hits |
| Build including tests | 10,872 jobs, exit 0. Across the package 54 declarations use `sorry` directly. |
| Axiom audit | 35,660 declarations outside tests. The allowed axioms were `Classical.choice`, `Quot.sound` and `propext`, with `sorryAx` permitted in `QS/Proofs` and `QS/Lib` during development. |

Relative to launch `23b6626`, X213 added 97 library and 17 proof modules and replaced the proof stub for 27. The remaining changes are the lane notes and report. I filtered the fresh axiom audit to those 115 Lean modules. Of 2,227 declarations, **2,217 are free of `sorryAx`**. The following table accounts for all ten exceptions. Names inside `QS.IndependentClock` are abbreviated.

| Declarations | Named open dependencies |
|---|---|
| `Shell.ten_jets`, `Shell.quartic_curves`, `Slice.families` | `Shell.ten_jets` |
| `Horizon.h1_velocities`, `Horizon.h1_chart` | `Horizon.h1_velocities` |
| `Horizon.h1_section` | `Horizon.h1_section` |
| `Horizon.exclude`, `isotropic_excluded` | `Horizon.h1_velocities`, `Horizon.h1_section` |
| `norm_bound`, `QS.IndependentClockDimension.proof` | All three |

In particular `Chart.norm_pole`, `Vertical.exclude`, `Slice.Angular.exclude`, `Section.cancel` and `QS.IndependentClockDimension.of_comparisons` are proved under their stated hypotheses. The package status table below shows that no other frozen proof reaches the three X213 obligations.

## What the reduction establishes

The [frozen target](../../lean-pressure/QS/Statements/IndependentClockDimension.lean) concerns a **real Taylor germ** satisfying P4 with a degree-one or degree-two transported pair active. Write $B_0=\mathbb C(k,\xi)$, $T=B_0(x)$ and $G_c=p^2+Y^2$ in the Taylor field. Here $p$ is the shifted logarithmic derivative. For independent $k,\xi$, the target gives either $r=2$ with $E$ finite over $B_0$, or $r=3$ with $k,\xi,x$ independent and $E$ finite over $T$. Here $r$ is the ordinary transcendence degree of the differential field $E$ over $\mathbb C$.

* [Clock](../../lean-pressure/QS/Proofs/IndependentClockDimensionClock.lean#L69) derives the common power with $h=1$ or $2$ and the equivalence of the two independence tests. Compatibility and early activity suffice.
* [Zero](../../lean-pressure/QS/Proofs/IndependentClockDimensionZero.lean#L83) establishes the [X180 shortcut](../X180/REVIEW.md#L21). If $G_c$ is the zero series, then $k^2\in\mathbb C(\xi^2)$. Thus independence rules this case out, proving the guarded zero-norm clause.
* [ThirdBound](../../lean-pressure/QS/Proofs/IndependentClockDimensionThirdBound.lean#L76) gives $p$ algebraic over $T$ when $x$ is algebraic over $B_0$, without a transcendental-norm assumption. Together with [finite_base](../../lean-pressure/QS/Proofs/IndependentClockDimensionReduction.lean#L81) and the base degree calculation, this gives $r=2$ in that case. Consequently the **separate independence assertion** for $r=3$ is supported without the open lemmas.
* For transcendental $x$ over $B_0$, [conic_bound](../../lean-pressure/QS/Proofs/IndependentClockDimensionConic.lean#L80) handles algebraic $G_c$. The open case is transcendental $G_c$. [NormBound](../../lean-pressure/QS/Proofs/IndependentClockDimensionReduction.lean#L23) requires $x,p$ algebraic over $B_0(G_c)$. Exchange then puts $G_c$ algebraic over $T$, and [Assembly](../../lean-pressure/QS/Proofs/IndependentClockDimensionAssembly.lean#L15) finishes the finite-extension and degree conclusions.

## The three new named obligations

All three are whole proofs marked `sorry` in `QS.IndependentClock`. I accept each as an exact, plausible and strictly smaller obligation. Each caller supplies its hypotheses.

### 1. [`Shell.ten_jets`](../../lean-pressure/QS/Lib/IndependentClockDimensionCurves.lean#L23)

In a characteristic-zero field, suppose one of $X,u,v,a,b$ equals one. Vanishing of the quartic and its first nine homogeneous derivatives must imply that all six coordinates, including the weight-two slot $s$, are algebraic over $\mathbb Q$, or that the point lies on [V, A or I](../../lean-pressure/QS/Lib/IndependentClockDimensionProjective.lean#L37). This permits isolated algebraic exceptions. [`Slice.families`](../../lean-pressure/QS/Lib/IndependentClockDimensionFamilies.lean#L97) supplies the normalized moving point from `Site.project`. [`Lie.zero`](../../lean-pressure/QS/Lib/IndependentClockDimensionLie.lean#L122) and `Lie.map` supply the ten equations without assuming a derivation on the residue field. Algebraicity over $\mathbb Q$ would imply algebraicity over the ground field, contradicting motion.

The [polynomial vector field with integer coefficients](../../lean-pressure/QS/Lib/IndependentClockDimensionLie.lean#L24) is twice the [X153 principal field](../X153/directions.md#compact-chart). The factor does not affect vanishing. In the [degree test](../X153/directions.md#which-projective-directions-occur) the square substitution $s=q^2$ follows differentiation. Both [modular calculations](../X153/verify_directions.txt) give a cumulative Hilbert numerator of 16 through degree 16 after the linear cut. I get $\binom{20}{4}=4845$ columns and $\sum_{i=3}^{12}\binom{i+4}{4}=6167$ multiples, agreeing with the proposed rank lower bound 4829. A verified minor and the geometric passage back from the cut are still required for the [proposed route](result.md#a-finite-approach-to-ten_jets). The isotropic sign descends by $-v/u$ or, if $u=0$ and $a\ne0$, by $b/a$. With $u=a=0$ on I only the normalized $X$ can remain.

### 2. [`Horizon.h1_velocities`](../../lean-pressure/QS/Lib/IndependentClockDimensionFiniteRing.lean#L99)

Given a [polar orbit](../../lean-pressure/QS/Lib/ActiveClockFieldPolarSound.lean#L35) in characteristic zero, $x,u,1+4u\ne0$, and a subring containing the constants and [15 compact coordinates](../../lean-pressure/QS/Lib/IndependentClockDimensionPatch.lean#L33), prove closure on those generators under $\delta=cD$, membership of $\delta^2u$ and membership of each of the seven normal velocities in the normal ideal. Here $c=1/x$, $u=p/x$, $v=Y/x$, $y=k^2/G_c$, $w=k^2cy$ and $N=(A,B,S,G,y,c,w)$ with $G=u^2+v^2$. The orbit guards give $k,n,G_c\ne0$. [`h1_chart`](../../lean-pressure/QS/Lib/IndependentClockDimensionFiniteRing.lean#L105) uses `one_units` and a bounded, finitely generated algebra over the constants with $(\delta u)^{-1}$ adjoined. The second derivative controls this last generator. Stability is a conclusion here.

The [compact substitution](../X153/horizon.md#chart-and-boundary) uses $c^2=k^{-2}yG$. X213's $w$ gives the source variable by multiplication by $\Pi/n$, so no division by a possibly zero $\Pi$ is needed. Modulo $N$, the [normal equations](../../lean-pressure/QS/Lib/IndependentClockDimensionTangent.lean#L20) give $j=-v/u$, $j^2=-1$, $a=-u/(1+4u)$, $b=j(a+2u)$ and the H1 value of $s$. In particular $\delta u=-u(1+2u)$ there. The forcing terms in [X165 §1](../X165/norm.md#i-and-the-phase-zero) preserve this locus. Lean still needs the regular polar velocity identities and the ideal reductions, including removal of negative powers of inverse curvature.

### 3. [`Horizon.h1_section`](../../lean-pressure/QS/Lib/IndependentClockDimensionLocus.lean#L42)

The [isotropic caller](../../lean-pressure/QS/Proofs/IndependentClockDimensionIsotropic.lean#L37) obtains `Locus` and `Direction` by refining the place. [`Horizon.exclude`](../../lean-pressure/QS/Lib/IndependentClockDimensionLocus.lean#L61) gets `Patch` from `h1_chart`. Set $t=u-1$ and $J=(N+(t,k^{-1},a_1))N+(c,w)$, with $a_1$ the first cosine. [`OnSection`](../../lean-pressure/QS/Lib/IndependentClockDimensionNormalIdeal.lean#L73) requires each of $A,B,S,G$ to agree modulo $(t)$ with an element of $J+(y)$, and $P(d)y^2,Q(d)y^2$ with elements of $JN$. Both sides must already belong to $N$ or $N^2$, respectively. The proved [`Section.cancel`](../../lean-pressure/QS/Lib/IndependentClockDimensionSection.lean#L68) applies to those stable ideals in the constructed Noetherian ring, so the scale comparison requires no rate for $t$ relative to the normals.

I checked the coordinate change against [X153 H1](../X153/lifts.md#family-h1). At $u=1$ consider the Jacobian from the source deviations $(A',B',S',V')$ to $(A,B,S,G)$. Expansion along its first row gives $5$ times a triangular minor with diagonal $(j,2j,-2)$. The Jacobian determinant is therefore $20$ for either sign. Even without a chosen square root of $-1$, in the section modulo $N^3$ one may take $j=-v(1+G/2+3G^2/8)$ since $v^2=G-1$.

The [X153 pivot determinant](../X153/verify_lifts.txt#L3) is $178905307269312/390625$. [X165](../X165/norm.txt) checks the additional column against the same five pivots. The extra linear $y$ column lies in the old span with zero coefficient on the old $w$ column. Projection must kill the linear terms for variable phase and inverse curvature **before** using the limiting phase in the quadratic terms. The two stated polynomials are the [first two projected numerators](../X153/verify_lifts.txt#L7) up to nonzero rational factors. [`incompatible`](../../lean-pressure/QS/Lib/IndependentClockDimensionLocus.lean#L28) already excludes a common root. The six fixed-section memberships from the frozen residual and its first seven scaled derivatives remain to be certified.

## GAPs and frozen statements

X213 reported no mathematical GAP and proposed no frozen change. I found none. The three unfinished calculations concern the Lean proof of [c85d154f](../../knowledge/graph/c85d154f.md), which already has [reviewed mathematical evidence](../X165/REVIEW_1.md#1-p4-and-the-norm). The proposed finite rank argument is a continuation plan.

## Graph evidence

These lines cover the proved subresults and the conditional assembly for [c85d154f](../../knowledge/graph/c85d154f.md). The full `QS.IndependentClockDimension.proof` still depends on `sorryAx`.

Lean: QS.IndependentClock.zero_square, commit 9c4218690543bf5fb1aeacc1a2a2a1314b19e9a0, check passed

Lean: QS.IndependentClock.conic_bound, commit 9c4218690543bf5fb1aeacc1a2a2a1314b19e9a0, check passed

Lean: QS.IndependentClock.no_free_p, commit 9c4218690543bf5fb1aeacc1a2a2a1314b19e9a0, check passed

Lean: QS.IndependentClockDimension.of_comparisons, commit 9c4218690543bf5fb1aeacc1a2a2a1314b19e9a0, check passed

## Full pressure status table

Of 88 frozen entries, **48 are proved** (23 statements and 25 witnesses) and **40 are open**. Each open row lists every reachable named `sorry` as printed by the checker.

| Frozen proof | Status or named dependencies |
|---|---|
| `QS.ActiveClockField.proof` | Proved |
| `QS.ActiveClockField_witness.proof` | `QS.ActiveClockField_witness` |
| `QS.AngularDefect.proof` | Proved |
| `QS.AngularDefect_witness.proof` | Proved |
| `QS.AngularRigidity.proof` | `QS.CoreZero.Background.critical_gain`, `QS.CoreZero.Background.pressure_elimination`, `QS.DefiniteCircle`, `QS.RankMixed.formal_moving_arc`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants`, `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.AngularRigidity_witness_resonant.proof` | Proved |
| `QS.AngularRigidity_witness_varying.proof` | Proved |
| `QS.AxialStrength.proof` | Proved |
| `QS.AxialStrength_witness.proof` | Proved |
| `QS.BinormalKernelRotation.proof` | Proved |
| `QS.BinormalKernelRotation_witness.proof` | Proved |
| `QS.BinormalMixedRigidity.proof` | `QS.RankMixed.formal_moving_arc` |
| `QS.BinormalMixedRigidity_witness.proof` | `QS.BinormalMixedRigidity_witness` |
| `QS.BinormalSliceRigidity.proof` | `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.slice_vanishes` |
| `QS.BinormalSliceRigidity_witness.proof` | `QS.BinormalSliceRigidity_witness` |
| `QS.BinormalTraceRotation.proof` | Proved |
| `QS.BinormalTraceRotation_witness.proof` | Proved |
| `QS.CircleRotation.proof` | `QS.CoreZero.Background.critical_gain`, `QS.CoreZero.Background.pressure_elimination` |
| `QS.CircleRotation_witness.proof` | Proved |
| `QS.ClockCurveExclusion.proof` | `QS.ClockCurveExclusion` |
| `QS.ClockCurveExclusion_witness.proof` | `QS.ClockCurveExclusion_witness` |
| `QS.ClosedFrenetCircle.proof` | Proved |
| `QS.ClosedFrenetCircle_witness.proof` | Proved |
| `QS.CoreActionExtension.proof` | Proved |
| `QS.CoreActionExtension_witness.proof` | Proved |
| `QS.CubicFirstExclusion.proof` | `QS.CubicFirstExclusion` |
| `QS.CubicFirstExclusion_witness.proof` | `QS.CubicFirstExclusion_witness` |
| `QS.DefiniteBoozerDisk.proof` | Proved |
| `QS.DefiniteBoozerDisk_witness.proof` | `QS.DefiniteBoozerDisk_witness` |
| `QS.DefiniteCircle.proof` | `QS.DefiniteCircle` |
| `QS.DefiniteCircle_witness.proof` | `QS.DefiniteCircle_witness` |
| `QS.ForceFreeProfile.proof` | `QS.CoreZero.Background.critical_gain`, `QS.CoreZero.Background.pressure_elimination`, `QS.DefiniteCircle`, `QS.RankMixed.formal_moving_arc`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants`, `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.ForceFreeProfile_witness.proof` | Proved |
| `QS.FormalRotation.proof` | Proved |
| `QS.FormalRotation_witness.proof` | Proved |
| `QS.IndependentClockDimension.proof` | `QS.IndependentClock.Horizon.h1_section`, `QS.IndependentClock.Horizon.h1_velocities`, `QS.IndependentClock.Shell.ten_jets` |
| `QS.IndependentClockDimension_witness.proof` | `QS.IndependentClockDimension_witness` |
| `QS.IndependentClockExclusion.proof` | `QS.IndependentClockExclusion` |
| `QS.IndependentClockExclusion_witness.proof` | `QS.IndependentClockExclusion_witness` |
| `QS.JointBoozerAtlas.proof` | Proved |
| `QS.JointBoozerAtlas_witness.proof` | Proved |
| `QS.MagneticTimeAnalytic.proof` | Proved |
| `QS.MagneticTimeAnalytic_witness.proof` | Proved |
| `QS.NonzeroPairingJoin.proof` | Proved |
| `QS.NonzeroPairingJoin_witness.proof` | Proved |
| `QS.ParticularAlgebraicity.proof` | `QS.ParticularAlg.fast_branch`, `QS.ParticularAlg.fast_early`, `QS.ParticularAlg.fast_pair`, `QS.ParticularAlg.signed_limits` |
| `QS.ParticularAlgebraicity_witness.proof` | `QS.ParticularAlgebraicity_witness` |
| `QS.ParticularConics.proof` | `QS.ParticularAlg.fast_branch`, `QS.ParticularAlg.fast_early`, `QS.ParticularAlg.fast_pair`, `QS.ParticularAlg.signed_limits`, `QS.PressurePlace.Orbit.double_test`, `QS.PressurePlace.Orbit.fast_coeff`, `QS.PressurePlace.Orbit.finite_mixture`, `QS.PressurePlace.Orbit.half_residual`, `QS.PressurePlace.Orbit.linear_coeff`, `QS.PressurePlace.Orbit.linear_test`, `QS.PressurePlace.Orbit.n_projection`, `QS.PressurePlace.Orbit.spin_fine`, `QS.PressurePlace.Orbit.spin_lift`, `QS.PressurePlace.Orbit.spin_test`, `QS.PressurePlace.Orbit.tilt_both`, `QS.PressurePlace.Orbit.zero_one_sided`, `QS.PressurePlace.Orbit.zero_slow` |
| `QS.ParticularConics_witness.proof` | `QS.ParticularConics_witness` |
| `QS.ParticularPlaces.proof` | `QS.PressurePlace.Orbit.double_test`, `QS.PressurePlace.Orbit.fast_coeff`, `QS.PressurePlace.Orbit.finite_mixture`, `QS.PressurePlace.Orbit.half_residual`, `QS.PressurePlace.Orbit.linear_coeff`, `QS.PressurePlace.Orbit.linear_test`, `QS.PressurePlace.Orbit.n_projection`, `QS.PressurePlace.Orbit.spin_fine`, `QS.PressurePlace.Orbit.spin_lift`, `QS.PressurePlace.Orbit.spin_test`, `QS.PressurePlace.Orbit.tilt_both`, `QS.PressurePlace.Orbit.zero_one_sided`, `QS.PressurePlace.Orbit.zero_slow` |
| `QS.ParticularPlaces_witness.proof` | `QS.ParticularPlaces_witness` |
| `QS.PeriodicMomentRigidity.proof` | Proved |
| `QS.PeriodicMomentRigidity_witness.proof` | Proved |
| `QS.PreferredHelicity.proof` | Proved |
| `QS.PressureP6Rigidity.proof` | `QS.PressureP6Rigidity` |
| `QS.PressureP6Rigidity_witness.proof` | `QS.PressureP6Rigidity_witness` |
| `QS.PressureRigidity.proof` | `QS.CoreZero.Background.critical_gain`, `QS.CoreZero.Background.pressure_elimination`, `QS.DefiniteCircle`, `QS.RankMixed.formal_moving_arc`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants`, `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.PressureRows.proof` | Proved |
| `QS.PressureRows_witness.proof` | `QS.PressureRows_witness` |
| `QS.PrimitiveRanks.proof` | Proved |
| `QS.PrimitiveRanks_witness.proof` | Proved |
| `QS.PropagateRotation.proof` | `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.PropagateRotation_witness.proof` | Proved |
| `QS.QuarticRigidity.proof` | `QS.QuarticRigidity` |
| `QS.QuarticRigidity_witness.proof` | `QS.QuarticRigidity_witness` |
| `QS.RadialTransport.proof` | Proved |
| `QS.RadialTransport_witness.proof` | `QS.RadialTransport_witness` |
| `QS.RankOneCircle.proof` | `QS.RankMixed.formal_moving_arc`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants` |
| `QS.RankOneCircle_witness.proof` | `QS.RankOneCircle_witness` |
| `QS.RankOneDisk.proof` | Proved |
| `QS.RankOneDisk_witness.proof` | `QS.RankOneDisk_witness` |
| `QS.RegularAngularAction.proof` | Proved |
| `QS.RegularAngularAction_witness.proof` | Proved |
| `QS.ResonantAzimuthal.proof` | Proved |
| `QS.ResonantAzimuthal_witness.proof` | Proved |
| `QS.SingularDefectBounds.proof` | Proved |
| `QS.SingularDefectBounds_witness.proof` | Proved |
| `QS.TransverseKernelRigidity.proof` | `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants` |
| `QS.TransverseKernelRigidity_witness.proof` | `QS.TransverseKernelRigidity_witness` |
| `QS.ZeroHessianCircle.proof` | Proved |
| `QS.ZeroHessianCircle_witness.proof` | Proved |
| `QS.ZeroHessianMoments.proof` | Proved |
| `QS.ZeroHessianMoments_witness.proof` | Proved |
| `QS.ZeroHessianRotation.proof` | `QS.CoreZero.Background.critical_gain`, `QS.CoreZero.Background.pressure_elimination` |
| `QS.ZeroHessianRotation_witness.proof` | Proved |
| `QS.ZeroHessianRotation_witness_quartic.proof` | Proved |
| `QS.ZeroPairingJoin.proof` | `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.ZeroPairingJoin_witness.proof` | Proved |
