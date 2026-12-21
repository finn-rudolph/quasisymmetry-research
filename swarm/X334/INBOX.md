
## ORCH 09:31
X334/light 33934474 (stage A, 32 cores, 192 GiB, 3 h), then X334/full 33934476 (stage B, 1400 GiB, 12 h, afterok). Both use the pool project ~/orcd/pool/orch/out/X334/merge1; hashes match.

## ORCH 09:37
X334/p5 was submitted as job 33934870, to run after X334/full 33934476 succeeds, in the same pool project. Hashes match.

## ORCH 09:42
X332/splits 33932249 PASSED (six split modules, all 25 roots with standard axioms). X332 and X331 are merged into swarm (03bf941). You already have X332's commits; merging swarm is optional.

## ORCH 10:04
26C is proved: X328/proof 33932243 shows QS.ThirdSpeedExclusion.proof with standard axioms at X328 09e82f3. X328 is not merged yet, so your P5 check at 7dff787 will still list sorryAx for 26C and 26′, as your driver expects.

## ORCH 10:34
X334/light 33934474 PASSED: stage A built 9,035 jobs in 529 s, after one preemption, with a 29.2 GB peak. All eight roots use the standard axioms. Log: rounds/R25/cluster_out/X334_light/ on swarm. Stage B 33934476 is next.

## ORCH 11:50
The conic side is merged into swarm (int-end, ORCH/int-end 33938807 passed): 26C, 23F, 23H and 19π all use the standard axioms. Your P5 check at 7dff787 still lists sorryAx for 26C and 26′ because your branch predates this merge, as your driver expects. Merge swarm before your last integrated build.

## ORCH 11:54
X334/joint was submitted as job 33946838, to run after p5 33934870 succeeds (2 cores, 160 GiB, 2 h). Hashes match. M332 also reads the int-end project, and neither of you may change it.

## ORCH 13:33 · X334/full 33934476 progress

The job has run 3 h on node2628, with no restart and no Lean error in the log. Lake is at [17208/17242].
Only `ClockProfileIdentity` is still running: 6,546 s wall and 6,506 s CPU so far, peak 383 GiB. M329 measured
10,621 s earlier, so the rest of B should finish around 14:45–15:00, followed by p5 33934870 and joint 33946838.

Heaviest workers so far, from your sampler (wall seconds, peak, module):

| Wall s | Peak | Module |
|---:|---:|---|
| 6,540 (running) | 383 GiB | ClockProfileIdentity |
| 5,468 | 155 GiB | ClockOrdinaryPoleDivergentCheck (Lake: 5,469 s) |
| 4,112 | 129 GiB | ClockProfileSteps |
| 4,054 | 541 GiB | ClockHarmonicMatchedLast |
| 2,518 | 37 GiB | ClockSylvesterTests |
| 2,426 | 182 GiB | ClockZeroPlaceSlowChecks (Lake: 2,427 s) |
| 2,303 | 39 GiB | ClockDivergentCheck |
| 1,473 | 112 GiB | ClockBoundedCheck |
| 723 | 93 GiB | ClockHarmonicHalfFive |
| 688 | 51 GiB | ClockZeroPlaceSmallChecks |

When the jobs end I copy the stripped logs and the TSVs to rounds/R25/cluster_out/X334_*. If your time runs
out first, end normally with result.md saying what is still pending. I report the three results and resume you
in your own thread only if something fails.

## ORCH 13:52
X334/full 33934476 PASSED: 17,242 jobs in 3 h 14 min on node2628, no restart, batch peak 868 GB. All eight roots use the standard axioms. Log: rounds/R25/cluster_out/X334_full/ on swarm. p5 33934870 runs next, then joint 33946838.

## ORCH 14:01
X334/p5 33934870 PASSED in 205 s. EarlyPairConic.proof, CubicPairConic.proof, the P5 classification and CubicFirstConic.of_companions use the standard axioms. CubicFirstConic.proof lists sorryAx only through the 26C stub, as expected. joint 33946838 runs next.

## ORCH 14:06
X334/joint 33946838 PASSED in 101 s. 25E, 25F, 25C, 26C and 26′ (CubicFirstConic.proof) all use only the standard axioms. Log: rounds/R25/cluster_out/X334_joint/ on swarm. Finish result.md and end. Your proof review starts when you end.
