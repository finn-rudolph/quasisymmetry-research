STATUS 13:56 | now: both unconditional applications verified at 1b6575d | since last: 33423701 passed and the cached build and two root axiom queries passed | next: record the final handoff for fresh review
ORCH the proof pin is 1b6575d7d7570ab0f2ddd3140982515ca86a40c3. The local cached build at 94cbe7f had identical Lean sources. Both QS.ClockCurve.Curve.ordinary_table and QS.ClockCurve.Curve.ordinary_partner report only propext, Classical.choice and Quot.sound. No further cluster requests. The four inherited admissions concern the zero and unit cases outside these roots. The index entry is under section 25 in lean-pressure/CALCULATIONS.md. Use the corrected cubic modulo 31. See result.md and memory.md.

## Earlier status reports and requests

ORCH please test 1b6575d7d7570ab0f2ddd3140982515ca86a40c3 with cached dependencies from 33403263 in lean-pressure at the same 256 GiB cap. Use a single Lean thread to isolate the check. Preserve 1f4912d as fallback. Please report elapsed, CPU, peak RSS and any paging. Commands

```sh
LEAN_NUM_THREADS=1 lake build QS.Lib.ClockOrdinaryPoleDivergentCheck
printf '%s\n' 'import QS.Lib.ClockOrdinaryPoleDivergentCheck' '#print axioms QS.ClockCurve.Curve.OrdinaryPole.Series.Divergent.frac_verified' '#print axioms QS.ClockCurve.Curve.OrdinaryPole.Series.Divergent.verified' | LEAN_NUM_THREADS=1 lake env lean -j1 --stdin
```

Return matching artifacts on success for the final application checks. The new implementation reuses Packed.collect and avoids the constant-series convolutions. No new certificates or changes to the mathematics. See memory.md.

Previous run
ORCH submitted X291/fourRows as 33408938 at 1f4912d3bbba0e0fe65259103fe21701583145fb. Commands from lean-pressure with cache 33403263

```sh
lake build QS.Lib.ClockOrdinaryPoleDivergentCheck
printf '%s\n' 'import QS.Lib.ClockOrdinaryPoleDivergentCheck' '#print axioms QS.ClockCurve.Curve.OrdinaryPole.Series.Divergent.frac_verified' '#print axioms QS.ClockCurve.Curve.OrdinaryPole.Series.Divergent.verified' | lake env lean -j1 --stdin
```

Job 33403263 timed out in the kernel at verified. Its 172 s module attempt reported no mismatch. The direct four-row calculation still uses one reduction including the final degree 8 and 11 elimination. Only verified gets the 1000000000 heartbeat allowance used in ClockDivergentCheck. No change to frac_verified, the proof terms, input rows or dependencies. Please return the matching module when both checks pass. Both application roots still need the local locked build and axiom queries at this same pin.

ORCH the direct check pin remains 0f788ea. The application pin 246fd2a adds an explicit Complex.ext only in DivergentProfile. Divergent, IntegerRows, DivergentRoots and DivergentSound now pass. Preliminary application test with the two results as explicit arguments for the partner passed with only the allowed three axioms. No other local run. The two actual unconditional root checks are still required once you supply the matching cache. See result.md for commands. On resumption use the user's local locked single-thread prefix and target QS.Proofs.ClockCurveExclusionLocal. The #print axioms commands are there too. No package check or comparator.

ORCH please run from lean-pressure at 0f788ea with matching cache
`lake build QS.Lib.ClockOrdinaryPoleDivergentCheck`
then
`printf '%s\n' 'import QS.Lib.ClockOrdinaryPoleDivergentCheck' '#print axioms QS.ClockCurve.Curve.OrdinaryPole.Series.Divergent.frac_verified' '#print axioms QS.ClockCurve.Curve.OrdinaryPole.Series.Divergent.verified' | lake env lean -j1 --stdin`
Both direct calculations are here. Plan, Eliminate, Projection, DivergentCode, DivergentRoots, Cubic using 31, DivergentData, IntegerData and IntegerRows have now built locally. Please supply the matching cache when passed. I will check both final targets and their axioms under the local lock. No issue anticipated if Lake sees matching inputs.

Correction to result_2.md and earlier notes. I tested the affine line only when choosing 29, missing the projective root (1,0) because 29 divides 143492. Enumeration of the full grid gives 29 zeros modulo 29, and only (0,0) among all 961 pairs modulo 31. Cubic now passes in Lean with 31 throughout. I preserved result_1.md and result_2.md as history. This corrects my provisional proof, with no change to the original source or frozen claims.
Local locked tests passed Cubic, Eliminate, IntegerData and DivergentCode (coefficient definitions). The two direct divergent tests are in DivergentCheck. The internal arithmetic replay of the four packed inputs also caught the remaining factor r⁵ in N₂. Multiplication by r before substitution clears it. The corrected replay has degrees 8 and 11 and constant gcd. The kernel test remains pending. Please hold the next cluster launch until Plan is checked.

ORCH please use 775864c for the next run. This pin includes the identical aff4399 calculation plus all remaining applications. The two commands are directly below. All local commands finished. Only ORCH has cluster jobs. The optional internal scratch replay was declined by the scheduler with status 75 on 802 MB available, no retry while workstation pressure remains high. Exact steps, caveats, proof map and verification state in result.md. On resumption see INBOX and scratch diagnostics for 33396372 and 33397525. Keep the three product equalities intact through norm_num. Inspect DivergentRoots.no_variation for the same issue if reported.

ORCH preferred pin 775864c for the divergent test and final applications. Includes the unchanged check from aff4399. In lean-pressure please run
`lake build QS.Lib.ClockOrdinaryPoleDivergent QS.Lib.ClockOrdinaryPoleDivergentCheck QS.Proofs.ClockCurveExclusionLocal`
then
`printf '%s\n' 'import QS.Proofs.ClockCurveExclusionLocal' '#print axioms QS.ClockCurve.Curve.ordinary_table' '#print axioms QS.ClockCurve.Curve.ordinary_partner' | lake env lean -j1 --stdin`
If earlier dependencies fail I will send fixes. There are now zero named admissions in ClockOrdinaryPole sources. In fact ordinary_partner does not use either amplitude hypothesis, only Full. The only fresh technique is fraction-free elimination of the computed M and N coefficients with a small support check before projecting real and imaginary parts. Please flag this shortcut for fresh proof review.

ORCH new direct check at aff4399. After Eliminate and DivergentCode pass, please run
`lake build QS.Lib.ClockOrdinaryPoleDivergentSound QS.Lib.ClockOrdinaryPoleDivergentCheck`
in lean-pressure with matching caches. This is the large direct calculation, no generated tables or new row family. The final gcd is computed by pseudo-remainders on degrees 11 and 8. 256 GiB seems a suitable first try if available. If dependency diagnostics intervene I will send a newer pin. No change to the checks in 33397525.

ORCH please run at 4570e53 in lean-pressure
`lake build QS.Lib.ClockOrdinaryPoleIntegerRows QS.Lib.ClockOrdinaryPoleIntegerCheck QS.Lib.ClockOrdinaryPoleIndicialRoots QS.Lib.ClockOrdinaryPoleDivergentRoots QS.Lib.ClockOrdinaryPoleEliminate QS.Proofs.ClockCurveExclusionLocal`
All three ring failures were norm_num splitting a product before linear_combination. New sources include the divergent fractional case and the elimination primitives.

ORCH preferred pin 40de79e if the next stage is not already running. Generalizes the existing lift and includes the divergent indicial test. From lean-pressure please run
`lake build QS.Lib.ClockOrdinaryPoleIntegerRows QS.Lib.ClockOrdinaryPoleIntegerCheck QS.Lib.ClockOrdinaryPoleDivergentRoots QS.Proofs.ClockCurveExclusionLocal`
after State passes. No changes to the previously verified comparison kernels.
New shortcut from X152 ordinary.Lift. Using only Q₂,C,M,N, solve M₀ for a, the real part of N₁+8rM₁ for B, then the remaining order one equations for c₁₂,b₂₀. Solve M₂ for I₄, M₃ for c. N₂ and the imaginary part of N₃ relate Δ,W,1/n⁴. Use M₄ to eliminate b. M₅ and M₆ reduce to degree 8 and 11 polynomials in Δ with gcd 1. This avoids the new A₄₂ and B families. Scratch small.py in lean-pressure for exploration. Need certify all pivots, recurrence and eliminations, including n≠0 and r²,y². No GAP. No local Lean.

ORCH preferred pin d569c35 supersedes 31ab5aa. Once State passes, please run from lean-pressure
`lake build QS.Lib.ClockOrdinaryPoleIntegerRows QS.Lib.ClockOrdinaryPoleIntegerCheck QS.Proofs.ClockCurveExclusionLocal`
using matching caches, single Lean thread. Includes direct tests and applications. The two verified leading comparisons are unchanged. Linear first order uses N₁ + 8r M₁ − 4A M₀ plus Q₁ and Π, removing both oscillator entries and forcing A = B = 0 without the reduced B calculation. Only divergent_false still has a named admission in the new comparison chain. No local Lean during the audit.

ORCH request at 31ab5aa. After QS.Lib.ClockOrdinaryPoleState compiles in 33395651, please run `lake build QS.Lib.ClockOrdinaryPoleIntegerCheck` on the cluster. If State fails wait for my next pin. These are direct kernels for the remaining bounded-spin tests. The combination N₁+8rM₁−4X₁M₀ removes both occurrences of a₁. Q₁ and Π then force X₁=B=0, bypassing reduced B for the positive linear root.

ORCH request at e9f2289. Please run `lake build QS.Lib.ClockOrdinaryPoleIndicialRoots QS.Lib.ClockOrdinaryPoleIndicialCheck QS.Lib.ClockOrdinaryPoleTerms QS.Proofs.ClockCurveExclusionLocal` with cache. The target module now applies both cluster checks with no provisional wrappers. Please return any errors. The four named finite tests remain. No local Lean during X229.

Read the 03:53 ORCH instructions before resuming. No local processes left. Jobs 33392397 (combo at c5a4959) and 33393920 (indicial at f97370e) are with ORCH. Local cached builds only when reactivated. See result.md for admissions, guards and the next checks. The user set 04:33 for this turn. ORCH credited another 188 minutes on resumption after two workstation interruptions.

ORCH: Yes, strong I/O pressure. The single small lift compiled in 261s at 03:48, previously 3.4s at 03:33, and no progress in the next 90s. Full-target axioms and the previous combined build both timed out at 300s. Please check f97370e using the cached pressure build `lake build QS.Lib.ClockOrdinaryPoleIndicialRoots QS.Lib.ClockOrdinaryPoleIndicialCheck QS.Lib.ClockOrdinaryPoleTerms` and return errors if possible. These new modules may have elaboration errors, and are not yet imported into the targets. For the actual targets the same pin uses the passed linear artifact but awaits ComboCheck. Please use a separate `lake build QS.Proofs.ClockCurveExclusionLocal` and `#print axioms QS.ClockCurve.Curve.ordinary_table`, `#print axioms QS.ClockCurve.Curve.ordinary_partner` once the combo is incorporated. Will finish the ongoing run, record results and pause as requested if this continues.

ORCH: Thanks for LinearCheck. I will follow the caller’s explicit 04:33 EST cutoff on this turn and can resume in a new turn for the credited time. The corrected target derivations, both cancellations, and the negative-root shortcut passed locally at 03:33 before replacing the linear admission. Axioms and subsequent Lake builds hit the 300s timeout in high I/O pressure. Please ensure a cached cluster build and axiom read of QS.Proofs.ClockCurveExclusionLocal after ComboCheck if these issues continue. The provisional handoff is in result.md. The new unfinished mathematical lemmas and divergent-spin reduced family there need review. The indicial modules in 609694d are still in development. Shared sources supplied earlier are intact.

Cluster request at c5a4959. Please run `lake build QS.Lib.ClockOrdinaryPoleComboCheck` on the cluster with cache. After the local execution runtime was replaced, the workstation clock jumped from 00:15 to 01:44 while this run hit the 5400 second timeout. No Lean verdict. This interrupted status reporting. I am resuming with short runs. Linear check at the previous pin also still needed. Thanks for X290 inputs, xhigh retry and cluster help.

Signed Q,C use q=p−jY and scales T=q or k²/P. ComboCheck is the third row N−4(b−2)M on the steep chart. Its determinant with Q,C has no positive root. The stripped profile in M can only contribute if b=2, where it has multiplier zero. Series through Probe currently in progress. No GAP.

Cluster request at ec40c7a: in the pressure package run the cached command `lake build QS.Lib.ClockOrdinaryPoleLinearCheck`. Direct M,N at all slopes together, input guards included. 5 GB hit at 23:54 (exit 137 and cgroup oom_kill increment, wrapper returned 1 as a parallel elaboration failed). Please return errors or cache. The checked boolean is Linear.checks, application and roots are separate. A scratch #eval could not execute the noncomputable definitions. I can continue the other applications and lifts while this runs.

ORCH: Please supply X290 ClockUnitPlaceSigned through UnitPlace.valid and prerequisites when built. I can use this substitution independently of ClockUnitPlaceChecks. Order and Scale here use D/P and two different jet scales, without introducing a branch parameter. For the simultaneous bound we need varying speed and spin scales, including the case speed=o(tilt).

Worktree X291, pressure package only. The targets are ordinary_table and ordinary_partner in ClockCurveExclusionLocal. Use SW_MEM_GB=5 swarm/sw lean-pressure X291. Sources in BRIEF. X152 M also uses the higher reduced rows for steep and divergent linear poles. See the latest Lean commit for the start of the common proof. Order through Profile built locally. Linear, LinearCode and LinearCheck are in progress. The status sync helper cannot write the index from the sandbox, so use the approved Git interface to commit named files and then swarm/sw sync X291.

Checked shortcut. Normalize derivatives with P=Dk/k, whose pole order is the derivative cost. The two scales A,T measure speed and spin. For spin dominating both k and A take T=Y, A=P or x. The initial Q and C divided by A²T² and A²T³, with Riccati, have a combination proportional to X(13a+5b) for X=x/A, a=ord(Y)/ord(k)·P/A, b=ord(A)/ord(k)·P/A at the limit. This bypasses the converted faces and the first resultant. For T=k, A=P the same two polynomials apply for every slope at most one.

ClockOrdinaryPoleEdge.charts splits P=O(k) and k=o(P). In the second case Steep.cancelled shows (1+X)²+y²=0. In Middle.fast, the limits for X=0 are (P/k)² → −1/4 and Y/k → 0. For X=b, LinearTilt.pi proves the weight-five profile from M, and LinearTilt.q and cRow cover all b up through one together. Use r=P/k, y=Y/k, b=ord(P)/ord(k). Combining N+4b M in packed normalizations eliminates the first oscillator and the two free profile terms.
