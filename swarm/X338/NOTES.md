STATUS 17:32 | now: replaying generators before cutoff | since last: merged int-RX, retirement 71184db, static audit and light builds pass | next: finish replay, apply Jacobian patch and refresh eight headers, alert ORCH

Base 431c975d402e (merge of 0d466eb on X338, JOBS unchanged). 4,646 QS.* modules,
4,332 in the two guide targets. Removed the 14 specified statement modules. Kept
ProfileForceFree.of_charts unchanged, dropped its angular specializations. No GAP.
See audit.py for the import, hash, closure and forbidden checks. The M205, M213
and M220 generators exposed stale X327 digests in 11 tables, repaired at 71184db
(header hashes only). Two clock row headers now refer to the current uses.
The replay driver in this directory starts with an empty Data directory.

Local logs are in lean-pressure/scratch/X338. Build and build2 passed.
The latest replay3.log is the clean attempt after moving the projected
conversion before the pivots that read it. The cluster handoff will include
rebuild.txt (module, retirement flag, cutoff flag including each source).
The cutoff is still pending. No cluster check requested yet.
