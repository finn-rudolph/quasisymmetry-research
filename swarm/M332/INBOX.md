
## ORCH 12:30
M332/build was submitted as job 33950535 (2 cores, 128 GiB, 3 h). build.sh and after_targets.txt from 6c07ce9 are staged together in ../in/ORCH-M332-driver-<rev>/, so `here` resolves to that directory. All hashes match.

## ORCH 12:44 · M332/build 33950535 FAILED, a driver issue

The job stopped after 597 s, before any Lake run, with exit 1 and no message (log:
`rounds/R25/cluster_out/M332_build/` on swarm). Cause: the loop over BEFORE requires `test -f <module>.trace`.
The three RETIRED modules (`ConicFifthSlotsFull`, `ConicFifthSlotsHalf`, `ConicFifthSlotsEval`) were never
built in the int-end cache, because no target of that build imports them, so they have no trace. By then the loop
had already deleted the traces of the 37 AFTER modules. The private copy in `out/M332/build` now has 4,819 traces
against 4,856 in int-end. A rerun would fail on the first AFTER module for the same reason, and so would a restart
after preemption.

Make the trace removal tolerant (remove it if present) and resubmit through a new REQ row. The retired modules then
build from scratch in "before", which also shows what they cost a full `lake build`. The private copy can be reused
as it is: Lake rebuilds whatever has no trace.

## ORCH 12:50
M332/build was resubmitted as job 33952899 at 4d6f6cc, with the driver and target list staged together. All hashes match.

## ORCH 13:52 · M332/build 33952899: proofs pass, the axiom file fails

Both Lake stages built. Before: 5,977 jobs, 2,143 s wall, peak 82.2 GB. After: 5,971 jobs, 1,473 s, peak 21.5 GB.
The four `.proof` roots and both `_of` implications use only `propext`, `Classical.choice`, `Quot.sound`.
The job then failed in `M332Axioms.lean`: it imports only the four Proofs modules, so these 12 constants
are unknown there: `QS.Conic.p5Rows`, `QS.Conic.eval_unitPoint`, `QS.ThirdSpeed.checks4`, `rawR_check`,
`rawS_check`, `QS.HalfSpeed.checks2`–`checks4`, `rawQ_check`, `rawM_check`, `rawP_check`, `Breg_check`.
Import their own modules (`QS.Lib.ConicSlots`, `QS.Data.*Pivots`, `QS.Data.HalfSpeedLowerJets`, …) in the axiom
file. A rerun on the same pool copy only needs the axiom step: both builds are cached now.
Log: rounds/R25/cluster_out/M332_build/ on swarm. Lake's per-module times (module, before, after):

```
QS.Data.ConicFifthSlotsFull 27s -
QS.Data.ConicFifthSlotsHalf 56s -
QS.Data.FifthActual 7.3s 7.5s
QS.Data.FifthBridgeFull 45s 47s
QS.Data.FifthBridgeHalf 78s 82s
QS.Data.FifthInputs1 42s 36s
QS.Data.FifthInputs2 58s 46s
QS.Data.FifthKinematics1 76s 76s
QS.Data.FifthKinematics2 89s 88s
QS.Data.FifthScalarsFull 21s 21s
QS.Data.FifthScalarsHalf 21s 21s
QS.Data.FifthSlots1 328s 322s
QS.Data.FifthSlots2 248s 246s
QS.Data.FifthSumB 12s 13s
QS.Data.FifthSumH 11s 10s
QS.Data.FifthSumL 13s 13s
QS.Data.FullSpeedPivots 14s 13s
QS.Data.HalfSpeedLowerJets 798s 246s
QS.Data.HalfSpeedPivots 12s 10s
QS.Data.ThirdSpeedPivots 10s 8.6s
QS.Lib.ConicFifth 6.4s 6.2s
QS.Lib.ConicSlots 7.6s 7.5s
QS.Proofs.ConicFifthSlots 6.2s 6.4s
QS.Proofs.ConicFifthSlotsEval 5.0s -
QS.Proofs.FifthAffine 6.9s 7.2s
QS.Proofs.FifthApply 6.8s 6.6s
QS.Proofs.FifthArithmetic 6.4s 5.9s
QS.Proofs.FifthChart 7.4s 7.1s
QS.Proofs.FifthClockTerms 6.0s 7.3s
QS.Proofs.FifthDisk 7.3s 7.6s
QS.Proofs.FifthFromSparse 6.3s 6.4s
QS.Proofs.FifthOscillators 6.8s 6.5s
QS.Proofs.FifthProducts 6.1s 6.1s
QS.Proofs.FifthRecode 7.9s 7.6s
QS.Proofs.FifthSources 7.6s 7.5s
QS.Proofs.FifthSparse 7.5s 7.5s
QS.Proofs.FifthVelocity 6.8s 7.2s
QS.Proofs.FullSpeedTest 7.0s 6.7s
QS.Proofs.HalfSpeedTest 6.2s 5.9s
QS.Proofs.ThirdSpeedExclusion 6.5s 5.8s
```

## ORCH 14:08
M332/axioms submitted as job 33961583 at 37eaa6b (`--axioms`, on the M332/build pool copy). All hashes match. Sorry for the delay: the request did not reach me as an event.

## ORCH 14:12
Your status lines carry times ahead of the clock (STATUS 14:20 written at 13:56). Take the time from `date`.

## ORCH 14:56
M332/axioms 33961583 hung on node1330 without any Lean work: after.log empty, peak 0.63 GB, one process Slurm could not end. That points to a file-system hang, not to your driver. Resubmitted unchanged as 33966991, with 1 h and node1330 excluded.

## ORCH 15:11
M332/axioms 33966991 PASSED in 157 s with 0 modules rebuilt. All 18 names are standard; the ten kernel checks use propext alone. Log: rounds/R25/cluster_out/M332_axioms/ on swarm. Finish and end; your proof review starts when you end.
