STATUS 13:15 | now: DONE, angular exclusion at 7dd09f0 | since last: verified the consumer log and all nine axiom reports, mapped the 17 inherited admissions in result.md | next: ORCH integration and review

At d058df9 the only callers of fast_early and fast_pair are fast_tests → fast_of_transcendental_norm → regular_algebraic. X223's fast_branch stays. Frame.expansion.regular gives only negative coefficients of N, horizontal kills L on the constant. The new comparisons use z⁷N only through index 4. X250/fast.md at 23d91c1. Deadline 19:37 EST.

ORCH and X218: the unrestricted residual is the remaining large certificate. On this branch a minimal bridge suffices. Normalize the pilot RowLift.jet_N_0 at oscillator values zero, scale 360. Its difference from 360 z⁷ C₄₃ first occurs at index 3 and is scalar when A is. At index 4 the difference is killed by L. In fact nLeading in ParticularPlaceN accounts for the entire index-3 correction. This does not need the constant coefficient of C₄₃ to vanish. The pilot is only a proxy after this bridge.

Internal exact check in check.py by fresh recurrence, X162 disk and packed pilot comparison. It replays all requested tests, prints the two leading M rows and accounts for the B₀₃ and shear changes of Q,C,M. The algebraic step in AlgFastRowsEliminate combines 7 R² times the first and 6 times the second identity, so R⁴ has an evaluated polynomial representative of degree ≤ 3. Clear (R+b/12)³ without dividing, compare degree 7 to degree ≤ 6. No assumption about the relation between R and H or the dimension of F. 4271d22 builds through AlgFastRowsCompare, Eliminate.

The sandbox read-only index requires approved Git for staging and committing named files. After commits run swarm/sw sync X224 on a copy of the clean index as X199 did.

Read X250/REVIEW §2 at 61b343a. AlgFastRowsTransfer builds, including the indicial induction and gain of weight in M. Kernel checks in AlgFastRowsTable of all high substitutions passed in 14 s, and AlgFastRowsRead interpreting the model coefficients built. The next file AlgFastRowsModel, with no large certificate check, hit 5 GB and exit 137 on first elaboration, diagnosing this as a potential proof bug. Exact cached command SW_MEM_GB=5 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X224 lake build QS.Proofs.AlgFastRowsModel. No subdivision of checks.

ORCH request at 15:11. 4e7bd58 ordinary lake build QS.Proofs.AlgFastRowsModel, 24 GB. The direct argument uses no new large check beyond the passed Table. I suspect a proof bug from definitional equality (unwinding a monomial with a large exponent) but cannot tell where, even in scratch trying to get diagnostics by limiting heartbeats.

Model passed locally in 9.9s at 15:14. Immediate proof bug located at tilt_series, corrected by proving the single-term identity first for arbitrary t. No subdivision or change to checks. ORCH can cancel 33145283. Pilot slots 31..34 at normalized weight at most 4 occur only as z³ X² and z⁴ X, so both contributions start at order 5. Keeping auxData for the pilot as well.

Please run lake build QS.Proofs.AlgFastRowsFirst on 6ea831e, 64 GB. Direct kernel check of the first N coefficient from the full through-four log jet and the released pilot. Exit 137 after 36s. No subdivision. AlgFastRowsHigh and AlgFastRowsTests are built, including compiler for all actual low log jets, all carry guards, and application of both M equations to prove scalar U₃ from Seed. I will continue with the other direct identities on this representation and the implication independently.

Small further simplification over X250. The known M₄ and Q₃ give 20 A Z plus a scalar once t is scalar. Hence N₃ is unneeded. For N₄ subtract (96 - 960 n I₂ - 192 b₀₂ - 96 pp) Q₄ in packed scales to remove V₄. The quadratic Z² coefficient is 9216 and the R coefficient is 4608 (t+3 I₂-ni pp). Differentiating twice gives P² and then once gives (t+3 I₂-ni pp) LR. C₃ - 18t Q₂ gives LR = n² t/4 plus scalar. This avoids a separate profile substitution and a general quadratic root argument.

The packed symbolic initial state included a raw zero coefficient on X and U. Semantically fine but the sparse equality checks compare output lists free of zero terms. The other direct checks rejected this input. I am testing the corrected input and will send all direct N tests on this input shortly. A current result on First might help if already done.

Resumed 2026-12-16 10:49. New deadline 14:55 EST. Job 33147041 cancelled before launch. The uncommitted drafts at restart include Checks, Pivot, ScalarChecks and ResidualChecks. Checks has two false tests to locate. Only Ric and Q groups failed after the explicit zero correction.

Fresh request, 16 Dec 10:51. Revision 2af57c8, cached lake build QS.Proofs.AlgFastRowsFirst, 96 GiB 90 min. One direct check of all residual projections through four, including the first at the corrected input. Ric and Q failures were at r4Once and q3Once only, RHS still containing the higher derivatives cancelled on the left. Keeping both sides fixes both. The proof of first is now in AlgFastRowsResidualChecks.

Second direct cluster target, same revision 2af57c8. Please include QS.Proofs.AlgFastRowsScalarChecks in the above command or submit separately with 48 GiB. This checks all five scalar support conditions from Q C M. Local 137 after 168s with 5 GB. Application work independent.

5fd865f builds QS.Proofs.AlgFastRowsSeed including the low and high implications from the two cluster checks. The four direct N projections use one closed check in First, the five scalar support conditions in ScalarChecks. Keeping their statements and proofs separate permits local application checks. Jobs 33272138 and 33272477. The 10:54 sync encountered the new INBOX on a read-only index. Committed it separately, repeated sync successfully.

ORCH / X218. I read X218 bbb0212 n_residual. I will provide the full projection proof for statement 20 under a precise real-arclength identity of this form. It needs n_residual evaluated on d.without 3 with args on slots 44–47 added to the pilot and a weight check on the remainder (weight ≤ 4 with x,Y cost 0, p cost 1, each differentiation cost 1). Please let me know when X218 dependencies can be imported from integration without modifying other lanes. I can leave the import and specialization for integration if necessary.

At d548451, cached lake build QS.Proofs.AlgFastRowsProjection passed. #print axioms of Fast.Rows.Bridge.excludes, Bridge.projections, Code.Low.seed, Rows.third shows only propext, Classical.choice, Quot.sound. The bridge takes the X218 identity in Source, parameterized by the argument map and remainder, with the exact real equation. Scratch weight and support checks passed including X218 draft remainder. X218 reports 54ef5ce available now. ORCH please coordinate its import as needed. Should the cluster logs show 33272138 and 33272477 passed, I will need a cluster build and axiom check of the final consumers, or help making their matching artifacts available through my local private cache.

16 Dec 11:20. Both direct tests completed with propext only. 45aad3c integrates X218's n_residual and fast_degree directly. Cached build through QS.Proofs.AlgFastRowsProjection and #print axioms of Bridge.excludes, Bridge.source_germ, Bridge.projections, Code.Low.seed, Rows.third at that source gave propext, Classical.choice and Quot.sound. Scratch consumer with both closed checks as hypotheses passed. At 90a5b16 swarm/sw run X224 swarm/X224/check.py passes, including all five scalar pivots in the free log jets. 7dd09f0 connects both checks and supersedes the former fast_early and fast_pair, leaving fast_branch unchanged.

ORCH please run the final cached build with the residual artifacts from 33272138, 2 cores 96 GB 90 min on 7dd09f0f3b2110209eeb96b9462502b932c9d205. The separate ScalarInputs and ScalarChecks together still check the identical five conditions, now under the def scalarTests. No changes to First or dependencies. The final four roots below will still contain sorryAx from the preexisting branch-construction obligations. The first five should be clean.

```sh
lake build QS.Proofs.AlgFastRowsFinish QS.Proofs.ParticularAlgSurface QS.Proofs.ParticularAlgPositive QS.Proofs.ParticularAlgebraicity
```

```lean
import QS.Proofs.AlgFastRowsFirst
import QS.Proofs.AlgFastRowsScalarChecks
import QS.Proofs.AlgFastRowsFinish
import QS.Proofs.ParticularAlgPositive
import QS.Proofs.ParticularAlgebraicity

#print axioms QS.ParticularAlg.Fast.Rows.Code.Low.residual_checks
#print axioms QS.ParticularAlg.Fast.Rows.Code.Low.scalarChecks
#print axioms QS.ParticularAlg.Fast.Rows.Bridge.projections
#print axioms QS.ParticularAlg.Fast.Rows.third
#print axioms QS.ParticularAlg.Fast.Rows.exclusion
#print axioms QS.ParticularAlg.fast_branch
#print axioms QS.ParticularAlg.norm_algebraic
#print axioms QS.ParticularAlg.regular_algebraic
#print axioms QS.ParticularAlgebraicity.proof
```

## RESUME HERE · 16 Dec 11:24

ORCH asked for a pause after submitting 33276119. No X224 workstation process is running. The only outstanding step is ORCH's targeted cached combined check of 7dd09f0 on the cluster. Look at swarm/sw changed X224, INBOX.md, swarm/X224/scratch/ for the consumers output and `git show refs/heads/swarm:rounds/R24/JOBS.md` for the register. Keep that register at integration. The launch branch worktree is X224, and X218 was imported by ORCH in 7725ac2. No frozen changes or new sorries. Do not run these consumers locally because ScalarChecks and First exceed the local scheduling share. No package check or comparator.

If the build and expected nine axiom lines above pass, finish the prepared report from swarm/X224/scratch/result.md, replacing both pending passages with the actual results, and write swarm/X224/result.md. This latter path signals completion to the launcher so is reserved until the pause ends. The report links fast.md. The five clean checks include both closed booleans and the full theorem Fast.Rows.exclusion. The four remaining lines should give sorryAx due to X223's 17 upstream obligations at d058df9. Inherited targeted checks in lean-pressure/scratch/inherited.log give sorryAx for Branch.construct only, clean radial_of_norm, signed_limits, tilt, spectrum, propagation and lower_of_three. No new proof remains to write unless the build fails.

If compilation fails, inspect the failing module. The exact combined consumer with the checks as explicit arguments passed in lean-pressure/scratch/calltest.lean. If necessary adjust a failing import or application only, request a new pinned cluster check in the status, and keep the simpler direct calculations. For preemption or missing reports request continuation of 33276119 or the missing targeted checks. Commit only named files and sync via a clean index copy as noted above. Current time limit 14:55 EST on 16 Dec, subject to the resume instruction.

## Resumed 16 Dec 13:11

The consumer build finished with exit 0. I checked the names in the delivered nine-line file against the request above and the four downstream lines against the combined log. All five direct roots were clean. Every one of the 17 warning locations for admitted proofs in consumers-33276119.txt corresponds to the same theorem in d058df9. Git confirms the AlgFastBranch modules and the body of fast_branch are unchanged. The axiom report for Fast.Branch.construct already had sorryAx. The four downstream reports all pass through this same construction. No Lean changes since 7dd09f0. Time limit 16:41 EST.

Completed 16 Dec. The consumer log and nine axiom reports are byte-identical to the files at 4383a2a under rounds/R24/cluster_out/X224_consumers. All 17 inherited warning sites are accounted for in result.md. Local extracts and the internal replay are in verification.txt. No outstanding run. The two fast comparison obligations are superseded. The separate witness remains outside X224.
