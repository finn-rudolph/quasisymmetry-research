# X290 ordinary units in 25

**Both assigned statements are proved.** ORCH verified the unconditional proofs at `2af08d3`. Both depend only on `propext`, `Classical.choice` and `Quot.sound`. No new or inherited proof obligations remain for either statement.

The common argument in [ClockUnitPlaceEnd](../../lean-pressure/QS/Lib/ClockUnitPlaceEnd.lean) covers arbitrary ramification and allows the second oscillator pair. The two assigned proofs are in [ClockCurveExclusionLocal](../../lean-pressure/QS/Proofs/ClockCurveExclusionLocal.lean). No mathematical gap found. No changes proposed to frozen statements.

- **`Curve.finite_unit` proved.** It uses `UnitPlace.absent` and `Face.checks`.
- **`Curve.first_unit` proved.** It uses `UnitPlace.bounds`, `Face.checks` and `Lift.checks`. Its hypothesis `ha` is unnecessary. The conclusion includes regular p,Y at 26/3 and the proof gives small G at a component pole.
- The other comparisons are unchanged. The proof uses the reduced Q,C,M,N inputs of `Curve.four_rows` with Q scaled by 3. No new generated files or tables. The direct checks use existing RowLift inputs.

## Route

The [ordinary scale](../../lean-pressure/QS/Lib/ClockUnitPlaceOrder.lean) and [power rule](../../lean-pressure/QS/Lib/ClockUnitPlaceJets.lean) at 81bd74a work for arbitrary curvature and were shared in NOTES.md. A component pole witnesses a nontrivial restriction to the function field. At a unit of z take t=(ζ−z)/Dz where ζ is its residue. Then Dt tends to −1, θ=ord t is positive, and t Df/f tends to −ord(f)/θ. The scaled jet rule allows vanishing leading residues. No uniformizer of the ambient extension is required. The branch with all components regular covers a trivial restriction. Both oscillator pairs are kept throughout.

The leading argument is [Classify](../../lean-pressure/QS/Lib/ClockUnitPlaceClassify.lean), using Top, Slow, Pilot and Edge. The tied weight needs only C and N to give A²=−1 for A=lim tY, from −216A(A²+1) and −4320(A²+1)(3A²+32). This avoids the additional quartic and the polar solve in X151 C. Write q=p−jY with j²=−1. For 0<a=−ord(p)/θ<1 the intermediate exponent −1<b=−ord(q)/θ<a of q is impossible by the C factor (a−b)(a+b+1)(a+b+2). At q=O(t), Q and C yield 4(a±1)lim(q/t)+k₀²=0, impossible. These tests avoid dividing by G. At a possible pole with tx tending to 1 the four signed leading equations instead force

- q/t tending to zero, hence G small by factorization,
- d₀=3, k₀²=4(I₂²−3jB), and first cosine residue −4jn, hence the first oscillator is present.

For the exceptional branch take s=1/x, accounting for the linear term in Ds. [Variation](../../lean-pressure/QS/Lib/ClockUnitPlaceVariation.lean) and [LiftInput](../../lean-pressure/QS/Lib/ClockUnitPlaceLiftInput.lean) treat the corrections in k−k₀ and q/s simultaneously. At an order mθ strictly below θ take the dominant of the two as the scale and the two normalized residues U,V. Q and C force U=V=0 via (m−2)(m+3)(2m−7) except at m=1/2, where M−15C/2 gives 378V. Thus the two corrections divided by s are regular. At m=1 the combinations in [LiftCode](../../lean-pressure/QS/Lib/ClockUnitPlaceLiftCode.lean) eliminate both unknowns before taking imaginary parts. The N projection gives B=0 and the M projection then gives C₂₁=0.

## The two lift mismatches

At 326bbdd job 33370583 reported kernel mismatches on `projectM` and `projectN`. Both came from the implementation of the profile substitution. The determinants and elimination coefficients were correct.

Put K=k₀², h=k₀⁻¹, H=I₂²−3jB. Treat h as its own variable, as the checker does. Expanding the signed first corrections in the order Q, −jC, KM, N, the coefficients of h² after cancelling k₀h are

    j n H (−4, −112, −316, 24892).

These terms arise from the correction to Ds. The rules cancel k₀h before replacing K by 4H. The remaining 4Hh² therefore does not reduce to 1. Subtracting the old projected right sides from the two combinations gives

    12n (5 KM + 197 Q − 44 (−jC)) + j K detM =   7680 j n² (4Hh²−1)
     3n (N + 5023 Q + 360 (−jC)) + j K detN = −26640 j n² (4Hh²−1).

The equalities here describe the formal residuals after rewriting, calculated in exact arithmetic from the packed inputs. At a2e27d4 both sides are multiplied by K before applying the same rules. This clears h², and [Tuned.project](../../lean-pressure/QS/Lib/ClockUnitPlaceInteger.lean) cancels the extra unit using `w.kn`. The repaired identities are checked directly by the Lean kernel.

## Verification

- Job 33370356 at 21ace4b passed `lake build QS.Lib.ClockUnitPlaceChecks` and the axiom check for `QS.ClockCurve.Curve.UnitPlace.Face.checks`. Its 15 leading checks are unchanged.
- Job 33392957 at a2e27d4 passed `lake build QS.Lib.ClockUnitPlaceLiftChecks` and the axiom check for `QS.ClockCurve.Curve.UnitPlace.Lift.checks`. This includes the three fractional tests and both corrected projections. The cached build took 127.36 s wall, 76.36 s user, 4.72 s system and 9398136 KiB largest process RSS. Both cluster roots reported only `propext`, `Classical.choice`, `Quot.sound`.
- ORCH ran the targeted incremental build at `2af08d3` in the warm worktree. The Lean sources match `a2e27d4`. The [recorded result on swarm](../../rounds/R24/cluster_out/X290_unit/local_2af08d3.txt) shows that `lake build QS.Proofs.ClockCurveExclusionLocal` passed (8207 jobs) and `lake lean scratch/ORCH_X2902af08d3.lean` reported only the three permitted axioms for each unconditional theorem below. ORCH stopped duplicate cluster job 33395462 after this success.
- The remaining pole admissions belong to X291. Neither occurs in the dependency closure of these two proofs.

```lean
import QS.Proofs.ClockCurveExclusionLocal
#print axioms QS.ClockCurve.Curve.finite_unit
#print axioms QS.ClockCurve.Curve.first_unit
```
