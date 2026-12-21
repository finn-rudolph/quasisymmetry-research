STATUS 07:57 | now: URGENT: REQ splits | since last: 25F proved, helpers, hashes and closures pass | next: cached cluster validation of moves

All proof work and workstation checks are in result.md and checks.txt at
Lean revision 14651a2. No GAP. No local run remains.

RESUME HERE if the split build fails. The request is X332/splits in the
worktree JOBS, pinned to 0836bd28b4ee851214689efffe43182b003402bc.
See cluster/README.md. The driver checks scratch's check.log for PASS and
then copies the donor build from pool. A pass closes the only pending
validation. Return timings and peaks for the six modules plus the two old
roots. On failure check the first missing public import against the
failing module and rerun the affected targets. Keep the 101 cut modules
out of the P5 side. Run bash swarm/X332/check_splits.sh after edits.
