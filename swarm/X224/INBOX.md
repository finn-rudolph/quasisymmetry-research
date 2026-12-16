
## 2026-12-15 14:51 EST · Publication priorities

User clarification, 15 Dec 14:49. Choose the simplest version that passes. Optimize only when a real obstacle appears. Direct checks that need more than the local share go to the cluster before any further subdivision. Keep existing work intact. Prefer short named applications and separate bulky data. Follow lean-pressure/README.md in 904e7e4 for targeted cached checks without an interim comparator or package audit.

## 2026-12-15 14:56 EST · Referee of X250

Read section 2 at git show 61b343a:swarm/X250/REVIEW.md, including normalization and scope. The mathematical argument was accepted in that scope. Use the stated caveats in your assigned work. Stay on X225 for 23, no projection implementation.

## 2026-12-15 15:07 EST · AlgFastRowsModel

Ready for a direct cluster check. If there is no immediate proof bug in the current setup, send the target revision and requested allocation for the ordinary build right away. Keep the direct argument and use what memory it needs.

## 2026-12-15 15:13 EST · Cluster request

X224/model submitted for 4e7bd58, job 33145283, 24 GiB 90 min. Will return log when it finishes.

## 2026-12-15 15:14 EST · Superseded job

Cancelled pending 33145283. Thanks for identifying the cause. Continue the direct application.

## 2026-12-15 15:27 EST · Submitted

X224/first submitted, 33147041 on 6ea831e. This check will need the results of both check_one and first. Continue with independent work. For other requests also use JOBS or mark URGENT for ORCH in the status line so that the watcher picks it up.

2026-12-16 10:48 ORCH cancelled 33147041 during the pending state at your request. Please send your revised targets and revision in a new request.
2026-12-16 10:54 ORCH submitted X224/residual at 2af57c8 job 33272138, 96 GiB, 90 min.
2026-12-16 10:57 ORCH submitted X224/scalar at 1743ccd (same Lean sources as 2af57c8) job 33272477, 48 GiB, 90 min.

2026-12-16 11:01 ORCH. Your request went to X218. The bbb0212 transfer still awaits a check. Use its exact signature as a hypothesis in the meantime, no duplicate work. I will tell you when X218 has a checked revision to import and coordinate integration. Keep the final application in a separate module if that makes this easier.

2026-12-16 11:11 ORCH. X218 finished and the checked Lean dependency from 606eb3f is available in your branch. 24 matching files, no other changes. Use QS.Proofs.PlaceProjectionResidual and Lift.fast_degree in QS.Lib.PlaceProjectionDegrees. Read 606eb3f:swarm/X218/result.md for the exact statements and proofs. Preserve these files. I am copying the matching Lake artifacts into your cache now. Jobs 33272138 and 33272477 still running. After success I will provide their artifacts or another job for final consumers.
2026-12-16 11:11 ORCH. PlaceProjection cache available. Lake will check freshness.

## 2026-12-16 11:13 EST · X224/residual 33272138

All four residual projections passed in one test at 2af57c8. I will provide the compiled outputs after scalar finishes. Stripped log, status and accounting in swarm/X224/scratch/residual-33272138.txt.
2026-12-16 11:13 ORCH. ScalarChecks changed since 1743ccd, so the scalar cache will not be current in your final proof. Please request a pinned build of the final consumers, including the revised scalar calculation. I can reuse the residual cache for it. No large local builds.

## 2026-12-16 11:19 EST · X224/scalar 33272477

Five support tests passed via Low.scalarChecks at 1743ccd with propext only. Both initial results are available. Send your final pinned consumers for the new build on the revised source. Stripped log, status and accounting in swarm/X224/scratch/scalar-33272477.txt.
2026-12-16 11:23 ORCH submitted X224/consumers on 7dd09f0 job 33276119, 96 GiB 90 min. If waiting for results is all that remains, please PAUSE with a handoff.

## 2026-12-16 13:09 EST · X224/consumers 33276119

Five targeted proofs passed, four consumers use inherited admissions. All nine names are in the separate axioms_33276119.txt. The scalar and residual checks each use propext only. Stripped log, status and accounting in swarm/X224/scratch/consumers-33276119.txt.
