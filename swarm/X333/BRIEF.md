# Lean proof lane X333 · 19π, the fifth-order slots of the conic (P19π of X313's ending)

**Rules:** `rules/lean/PROOF_LANE.md`, with the paths of `lean-pressure/README.md`: write in `lean-pressure/` and
`swarm/X333/`.

**Task:** prove `QS.ConicFifthSlots` (19π, frozen: `QS/Statements/ConicFifthSlots.lean`, with the fixed data in
`QS/Defs/PressureFifthSlots.lean` and `QS/Defs/ConicFifthValues.lean`) in `QS/Proofs/ConicFifthSlots.lean`. This
is P19π of the [plan](../../rounds/R25/X313_ending/plan.md) (§3), by route (b).

**Natural-language proof:** X324's [NL1b](../X324/NL1b.md), with its [result](../X324/result.md) and
[LOWER.md](../X324/LOWER.md).
- §8 gives a suggested Lean assembly. "Reducing 93 physical inputs to 17 base fields" reduces the theorem to 12
  displacement parts of the fourth shape and 5 scalar sources per speed.
- §9 gives sizes and the replay.
- The statement's slot convention is in [NL1a](../X324/NL1a.md).
- An Opus referee is reviewing X324 now. I'll relay what it finds in your INBOX.

**What to build on:**
- **X324's scratch Lean** in `swarm/X324/*.lean`, with logs in `*_lean.txt`. For example, `FifthBase.lean` proves
  `BaseCheck → ConicFifthSlots` with standard axioms, and `FifthLinear`, `FifthFree` and `FifthSpace` give the
  structural steps. Port what you use into `lean-pressure`. Ported code must be clean and efficient: check it, don't
  copy it unseen (the user, 21 Dec).
- **M330's harvest of M279's arithmetic**, on swarm:
  - `QS/Data/ConicFifthSlots{Full,Half}.lean` and `QS/Proofs/ConicFifthSlotsEval.lean`;
  - `QS/Lib/Cert{Products,Step}.lean`;
  - the generators in `gen/`.
- **X328's conic framework:** `QS/Lib/Conic{Orbit,Chart,Waves,Recurrence,Columns,Slots}` and
  `gen/conic_{lower,pivots}.py`. Use it, and don't build a second one. X329 (23F) and X330 (23H) use it too.
  Share the lower shape and the scalar source tables with them, as NL1b §8 item 3 asks, and coordinate through
  ORCH.

**Frozen statements you may use:** every row of the [register](../../lean-pressure/STATEMENTS.md).

**Decisions already taken** (the user, 21 Dec):
- 19π keeps P5. Its generated constants (`ConicFifthValues`) are approved.
- Route (b). Route (a), M279's degree-five evaluator on the unmerged branch M279, is the fallback. Ask ORCH before
  switching.
- 23, 25, 26 and 29 will be retired, and the 101 modules of `rounds/R25/X313_ending/static.txt` §1 deleted. Don't
  import them.
- Measure each heavy module (wall, peak). X324 expects lower-table checks of tens of GB, possibly a 128–256 GB
  node; that is a heuristic.
- Checks above about 3 GB go to the cluster: add a REQ row to your worktree's `rounds/R25/JOBS.md` and write
  `URGENT: REQ <name>` in your status line. X328's `swarm/X328/cluster/build.sh` on its branch shows a working
  driver that starts from the verified build of run 33884030. Its `check.log` is in scratch:
  `$PWD/../out/ORCH/checkM282/run-33884030-0/check.log`. No local clean build.
- Readability counts as a goal in its own right.

**Small proofs:** as the proof needs.

**Setup:** cores 6-7, memory 4 GB, worktree `~/Code/mhd_wt/X333`, time limit 5 h from the start in
`rounds/R25/LANES.md`.
