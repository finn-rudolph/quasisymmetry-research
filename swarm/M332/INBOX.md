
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
