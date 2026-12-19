# X290 ordinary units in 25

PAUSED pending verification. No mathematical gap found. No proposed change to a frozen statement.

## Statements

Both assigned bodies at 993657a in [ClockCurveExclusionLocal](../../lean-pressure/QS/Proofs/ClockCurveExclusionLocal.lean) are written. No new `sorry`. Both applications pass conditionally. Neither unconditional theorem can be marked proved until the closed kernel checks and root audit pass.

- `Curve.finite_unit` uses `UnitPlace.absent` and `Face.checks`.
- `Curve.first_unit` uses `UnitPlace.bounds`, `Face.checks` and `Lift.checks`. The bound holds even without `ha`. It includes regular p,Y at 26/3 and gives small G at a component pole.
- The other local comparisons are unchanged. The proof uses the reduced Q,C,M,N inputs of `Curve.four_rows` with Q scaled by 3. No new generated data or generator.

## Route

The [ordinary scale](../../lean-pressure/QS/Lib/ClockUnitPlaceOrder.lean) and [power rule](../../lean-pressure/QS/Lib/ClockUnitPlaceJets.lean) at 81bd74a work for arbitrary curvature and were shared in NOTES.md. A component pole witnesses a nontrivial restriction to the function field. At a unit of z take t=(ζ−z)/Dz where ζ is its residue. Then Dt tends to −1, θ=ord t is positive, and t Df/f tends to −ord(f)/θ. The scaled jet rule allows vanishing leading residues. No uniformizer of the ambient extension is required. The branch with all components regular covers a trivial restriction. Both oscillator pairs are kept throughout.

The leading argument is [Classify](../../lean-pressure/QS/Lib/ClockUnitPlaceClassify.lean), using Top, Slow, Pilot and Edge. The tied weight needs only C and N to give A²=−1 for A=lim tY, from −216A(A²+1) and −4320(A²+1)(3A²+32). This avoids the additional quartic and the polar solve in X151 C. Write q=p−jY with j²=−1. For 0<a<1 the intermediate exponent −1<b<a of q is impossible by the C factor (a−b)(a+b+1)(a+b+2). At q=O(t), Q and C yield 4(a±1)lim(q/t)+k₀²=0, impossible. These tests avoid dividing by G. At a possible pole with tx tending to 1 the four signed leading equations instead force

- q/t tending to zero, hence G small by factorization,
- d₀=3, k₀²=4(I₂²−3jB), and first cosine residue −4jn, hence the first oscillator is present.

For the exceptional branch take s=1/x, accounting for the linear term in Ds. [Variation](../../lean-pressure/QS/Lib/ClockUnitPlaceVariation.lean) and [LiftInput](../../lean-pressure/QS/Lib/ClockUnitPlaceLiftInput.lean) treat the corrections in k−k₀ and q/s simultaneously. At an order mθ strictly below θ take the dominant of the two as the scale and the two normalized residues U,V. Q and C force U=V=0 via (m−2)(m+3)(2m−7) except at m=1/2, where M−15C/2 gives 378V. Thus the two corrections divided by s are regular. At m=1 the combinations in [LiftCode](../../lean-pressure/QS/Lib/ClockUnitPlaceLiftCode.lean) eliminate both unknowns before taking imaginary parts. The N projection gives B=0 and the M projection then gives C₂₁=0.

## Checks and resumption

- The direct closed kernel checks are [Face.checks](../../lean-pressure/QS/Lib/ClockUnitPlaceChecks.lean) at 21ace4b and [Lift.checks](../../lean-pressure/QS/Lib/ClockUnitPlaceLiftChecks.lean) at 326bbdd. The respective cached pressure commands are `lake build QS.Lib.ClockUnitPlaceChecks` and `lake build QS.Lib.ClockUnitPlaceLiftChecks`. The first pair of cluster jobs failed during the scratch quota incident. ORCH resubmitted unchanged as 33370356 and 33370583. Await reports and matching artifacts. The initial local direct attempt hit the workstation allocation.
- At 993657a the cached build `SW_MEM_GB=5 swarm/sw lean-pressure X290 lake build QS.Lib.ClockUnitPlaceEnd` passed. This includes all application modules. The earlier interrupted exploratory smoke test produced no verdict.
- At the same revision `SW_MEM_GB=5 swarm/sw lean-pressure X290 lake lean scratch/Conditional.lean` passed. The probe imported only `QS.Lib.ClockUnitPlaceEnd`. It printed axioms for `QS.ClockCurve.Curve.UnitPlace.absent`, `QS.ClockCurve.Curve.UnitPlace.bounds` and copies of the two assigned statements with the check propositions added as hypotheses. All four reported only `propext`, `Classical.choice`, `Quot.sound`. To reproduce the two copies use `hc : UnitPlace.Face.Checks` in place of `UnitPlace.Face.checks` for both and `hl : UnitPlace.Lift.Checks` in place of `UnitPlace.Lift.checks` for the second. There are no inherited open lemmas in these applications. The unused `ha` warning in the second comparison reflects the stronger result.
- The pending obligations are precisely the 15 fields of [Face.Checks](../../lean-pressure/QS/Lib/ClockUnitPlaceFaces.lean) and the 5 fields of [Lift.Checks](../../lean-pressure/QS/Lib/ClockUnitPlaceLiftCode.lean). Each has a direct `decide +kernel` proof submitted for verification, with sources and dependencies unchanged from its job. No claim is made from the submission alone. ORCH reports that the cluster login expired during the workstation interruption and asked for a pause after the local work.
- After obtaining both artifacts, run `swarm/sw lean-pressure X290 lake build QS.Proofs.ClockCurveExclusionLocal` and `swarm/sw lean-pressure X290 lake lean scratch/Audit.lean`. The latter imports that proof module and prints axioms for `QS.ClockCurve.Curve.finite_unit` and `QS.ClockCurve.Curve.first_unit`. The two affected roots still need those checks.
