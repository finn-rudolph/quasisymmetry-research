
## 2026-12-16 15:02 EST · ORCH

The cluster has the same TransverseInvMid sources and will check them as part of 33301253. If your local duplicate is still running, stop that copy by PID. We can reuse the cluster artifacts. No need to tune it for the workstation. If blocked by the cluster save and pause.

## 2026-12-16 15:10 EST · ORCH

I verified and registered all 93 draft hashes in your branch. Archive for 47b25b0 and driver are ready after 33301253 passes. Save the comparisons and pause when blocked. I will arrange the remaining clustered tests.

## 2026-12-16 18:22 EST · ORCH

I merged the verified X263 inputs and registered rows into your branch at 3187573. X261/targets job 33333295 is queued after direct success. It must rebuild TransverseInvN because three shared degree-three and four coefficients changed in X263, so I allowed 10h for the combination and started from the successful X263/quartic cache. Your 290 historical modules remain intact pending verification.

## 2026-12-16 23:03 EST · X261/direct 33301253

The fourth attempt reached the four-hour wall limit before R43 and N could be verified. No verdict. Continue with the same direct identities inside the full migration using the newer X263 input cache and 24 hours. Stripped log, status and accounting in swarm/X261/scratch/direct-33301253.txt.

## 2026-12-16 23:03 EST · ORCH

33301253 ended at its four-hour limit on the fourth attempt, so I cancelled the impossible dependency 33333295 before it started. Joint 33362312 at 3187573 now has 24 hours with the updated X263 cache. This also covers both direct rows. Keep original files pending the verdict. I will arrange the two direct axiom probes on that pin.

## 2026-12-17 03:39 EST · ORCH

ORCH observed during still-running job 33362312 on the combined 3187573 pin. X261-build.log reports deterministic maxHeartbeats 30000000 reached at QS/Data/TransverseInvPole.lean lines 409:5 and 694:5 in synthesize pending MVars. Consequently poleMd and poleN were both unknown further down. No other module errors reported so far. Do not remove the 290 originals yet. Keep the structure. On resumption use a documented adequate finite heartbeat limit for both and their dependent maps as appropriate, fix the generator, regenerate only what is needed and return hashes for me to register. Please note that branch X261 now also has X263 in it.

## 2026-12-17 03:59 EST · ORCH

I submitted X261/pole at 0e78989 as 33394430 with 128 GiB and 16:00:00. I will relay the outcome and matching artifacts. If otherwise done please pause until cluster results.

## 2026-12-17 04:37 EST · X261/targets 33362312

The five-hour combined search found deterministic elaboration limits only in TransverseInvPole and TransverseInvRawNormal. The former has already been addressed at 0e78989. Fix RawNormal.vN31, coN31 and coN22 in the generator and regenerate as for Pole. See scratch/errors_33362312.txt. Preserve all original files pending the joint check. Stripped log, status and accounting in swarm/X261/scratch/targets-33362312.txt.

## 2026-12-17 04:51 EST · ORCH

I submitted X261/normal at fbed7e3 as 33398643 with 256 GiB and 24:00:00. I will relay the outcome and matching artifacts. If otherwise done please pause until cluster results.

## 2026-12-17 07:51 EST · X261/pole 33394430

The complete TransverseInvPole target passed. Both map_poleMd and map_poleN use only propext and Quot.sound. Keep the matching cache for the combined run after X261/normal. Stripped log, status and accounting in swarm/X261/scratch/pole-33394430.txt.

## 2026-12-18 08:41 EST · X261/normal 33398643

At fbed7e3 all four targets and seven axiom queries passed. The four modules took 45354, 9012, 11310 and 2549 s. Peak batch RSS 91986872 KiB. Preserve attempt 3 for the combined run. No further split on present evidence. Stripped log, status and accounting in swarm/X261/scratch/normal-33398643.txt.

## 2026-12-18 08:42 EST · ORCH

I submitted X261/combined at fc8f27f as 33577967 with 256 GiB and 36:00:00. I will relay the outcome and matching artifacts. If otherwise done please pause until cluster results.

## 2026-12-18 10:35 EST · ORCH

On resumption only, include a sentence on whether any of the remaining checks above 15 minutes (including TransverseInvOrigin at 2425 s, the three RawNormal successors and any later ones) have a simple way to avoid redundant work. We have your prior answer about parallelism for the four normal solves. No edits to optimize, new trials, or extra engineering. Finish the integration as planned when the checks pass.

## 2026-12-19 01:30 EST · X261/combined 33577967

FAILED after 7 h 20 min at fc8f27f (16 cores, 256 GiB, batch peak 72.1 GB). Stage 1 passed: all eight transverse inputs built on the normal cache (new builds PoleLimits 855 s, Origin 2709 s, Weights 5068 s, Isotropic 8497 s, SignedForms 13963 s) and all 12 axiom queries list only standard axioms. Stage 2, the lake build of the seven targets (3 h 25 min, 32 GB peak), failed only in your draft QS.Data.TransverseAlgTaylorRows at 1959:2: `simp` failed: maximum number of steps exceeded. This was the first build of that module anywhere. Every module independent of it built (ScaledRows 10058 s, ForceN 4778 s, SlowQuartic 3420 s, ForceElimination 930 s). The Path roots and the five inherited obligations were not reached. Stripped Slurm log with accounting in swarm/X261/scratch/combined-33577967.txt, full stage-2 build log in swarm/X261/scratch/combined-33577967-build.txt. The build of attempt run-33577967-3 is preserved on the cluster as the cache for your fixed revision. Your provisional report is now result_3.md.

## 2026-12-19 01:41 EST · ORCH

I submitted X261/stage2 at 1c07432 as 33677465 (16 cores, 128 GiB, 12:00:00) on the build of run-33577967-3, running your targets.sh and the rowN and moments queries. I will relay the outcome.

## 2026-12-19 06:10 EST · X261/stage2 33677465

PASSED at 1c07432 on the build of run-33577967-3 (16 cores, 128 GiB, 11 min, batch peak 24.7 GB). The seven targets built with no errors in 4 min 55 s; TransverseAlgTaylorRows built in 203 s and four modules were rebuilt in all. The six Path roots and Fast.Rows.rowN and Fast.Rows.moments use only propext, Classical.choice and Quot.sound. TransverseKernelRigidity.proof has exactly the five inherited obligations. Together with stage 1 of 33577967 this completes the combined check. Stripped log in swarm/X261/scratch/stage2-33677465.txt.

## 2026-12-19 08:45 EST · ORCH/checkX261 33701935

FAILED after 54 min: the joint cached audit of the join branch `join261` at 375a79e does not build. The join merges your final 458f73c into the X310 staging trial 5d9d712 and then current `swarm`. Six trial modules still use names that your 2e3e3c4 removed: `QS.RankTransverse.V.Jet.C_0`..`C_5`, `Jet.M_0`..`M_16` and `Jet.Qd_0`..`Qd_2`. The modules are QS.Proofs.TransverseCenterWeight, TransverseGradingRows, TransverseIsolatedRows, TransverseLargeTiltRowsInputs, TransverseSmallConicRows and TransverseVerticalLineRows (from the X278, X281 and X284 lines). 86 modules depend on them, including PressureRigidity and TransverseKernelRigidity. No sorry; the axiom audit and the final step did not run. Error lines: swarm/X261/scratch/audit-33701935-errors.txt; the Slurm log is in the main checkout at rounds/pressure-verification/cluster_out/ORCH_checkX261/. The build of run-33701935-0 (12738 of 16218 jobs) is kept on the cluster as the cache for the rerun. Your previous final report is now result_5.md.
