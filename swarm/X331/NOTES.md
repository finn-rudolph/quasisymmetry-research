STATUS 07:57 | now: URGENT: REQ assembly pending, proof code finished | since last: all local checks passed | next: ORCH cached check at 376b374 when login returns
The REQ row is in this worktree's rounds/R25/JOBS.md. Use swarm/X331/cluster/build.sh with
376b3746c56842fb919b695f9e259c12ff7f949d. No other branch needed.
Lake --no-build reports stale or missing modules in 23K's closure, including QuarticRigidityJetQ2.
The local subset passed with only standard axioms (cluster/build.sh --small). The portion of
PressureP5Assembly before 23K also checked as scratch/X331Reduction.lean. Both assemblies avoid
the 101 cut modules (swarm/sw run X331 swarm/X331/check_imports.py).
29′ takes 26′ directly, whose own dependencies include 25C and 26C. The new 30 assembly and the
old live wrapper share the geometry. DefiniteCircle.proof continues to invoke PressureP6Rigidity.proof.
PressureSubarc is identical to X332 0836bd2's new N10 helper. The local Taylor passage in
PressureP5Early avoids importing the old 26 Taylor module with its heavy dependencies.

See result.md and local.txt. No open mathematical steps. The supplemental
check_local.sh takes the exact 23K type as an argument and also checks the
old 30 adapter with its inputs abstracted. On receipt of the actual job,
check all eight axiom lists and the final pass line, then update result.md.
If a build error arises, use the failing log, correct the source and rerun
the cached job with the next pinned revision. No cluster SUB yet as of 07:57.

The sandbox makes the worktree Git index read-only for swarm/sw sync.
Use the approved Git commands for the commits and run sync after committing.
