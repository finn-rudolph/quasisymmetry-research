STATUS 07:49 | now: URGENT: REQ assembly | since last: 376b374 ready, local subset and cut passed | next: cached cluster build with 23K and old 30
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
