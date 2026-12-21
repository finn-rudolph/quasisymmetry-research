# Lean proof lane X337 · the top theorems on X313's ending

**Rules:** `rules/lean/PROOF_LANE.md`, with the paths of `lean-pressure/README.md`.

**Task.** Every companion of X313's shorter ending is proved on `swarm` (19π, 23F, 23H, 26C, 25E, 25F, 25C, 26′; X334
merged at 87849a7). Two proof files still go the old way:
1. `QS/Proofs/PressureP5Rigidity.lean`: `QS.PressureP5Rigidity.proof` (29′) is `sorry`. Prove it with
   `PressureP5Rigidity.of_companions` (`QS/Proofs/PressureP5Assembly.lean`) and the companions' proofs.
2. `QS/Proofs/DefiniteCircle.lean`: the proof of 30 uses 29 (`PressureP6Rigidity.proof`). Use 29′ instead: P6 gives
   P5 (`h6.1`) and Π (`QS.Pressure.P6.pi`, `QS/Proofs/PressureP6Pi.lean`). Drop the imports of 29.

Then `QS.Proofs.PressureRigidity` and `QS.Proofs.Rigidity` no longer import the proofs of 23, 25, 26 or 29. A static
estimate (ORCH, on the import headers) gives closures of 3,981 and 4,343 modules, with none of the 101 modules of
`rounds/R25/X313_ending/static.py` inside. Check this on your tree and report the closures and what leaves them.

**Check.** One cached integrated check on the cluster of the targets of the pressure guide's top-only build
(`lean-pressure/README.md`, "To check only"), with `#print axioms` of both top theorems, 29′, 30 and the four
witnesses there. Expected: only `propext`, `Classical.choice`, `Quot.sound`. Request it with `URGENT: REQ <name>` in
your status line and a REQ row in your worktree's `rounds/R25/JOBS.md`. Cache: X334's project
`~/orcd/pool/orch/out/X334/merge1/project`. Its `lean-pressure` equals `swarm`'s at 87849a7, fully built. X334 has
ended, so use it in place; no copy. Pool only, never scratch. The orchestrator's `swarm/ORCH/cluster/cached_check.sh`
may serve as the driver. No local clean build.

**Out of scope.** Deleting modules, retiring 23, 25, 26 and 29 (frozen rows), and the witnesses: the user decides the
retirement after X336 (29′'s Lean witness). Don't change frozen files. Don't edit the old proofs.

**Setup:** Astra xhigh, cores 4-5, memory 4 GB, worktree `~/Code/mhd_wt/X337`, time limit 3 h from the start in
`rounds/R25/LANES.md`. Running beside you: X336 (29′'s witness, helper modules), M332 (cleanup of the conic proofs),
X335 (a research lane). Don't edit their files.
