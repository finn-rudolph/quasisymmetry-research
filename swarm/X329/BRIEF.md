# Lean proof lane X329 · 23F, the full-speed test (T2 of X313's ending)

**Rules:** `rules/lean/PROOF_LANE.md`, with the paths of `lean-pressure/README.md`: write in `lean-pressure/` and
`swarm/X329/`.

**Statement:** prove `QS.FullSpeedTest` (23F) in `QS/Proofs/FullSpeedTest.lean`. It is frozen, with D1–D4 and the
generated values (`QS/Defs/PressureConic.lean`, `PressureFifthSlots.lean`, `ConicFifthValues.lean`). English:
[statements/FullSpeedTest.md](../../lean-pressure/statements/FullSpeedTest.md). Every type 1 triple fails at least
one of the tests H ≠ 0, L ≠ 0.

**Natural-language proof and sources:**
- X313's 23F ([DefiniteReduction](../X313/statements/DefiniteReduction.md), §23F and 23H;
  [certificates](../X313/certificates.md)); X324's [NL1a](../X324/NL1a.md) §4 and "Arithmetic handoff" (with
  `chain_check.py` and `chain_check.txt`); NL1b beside it as it appears.
- The [plan](../../rounds/R25/X313_ending/plan.md), row T2 of §3, §5 and M1 of §6. The work: the type 1 lower jets
  with the (2,2) wave, the 15 lower pivots, U = 0, both V branches, the pole step (H = 0 first), then L.
- **Take 19π (`QS.ConicFifthSlots`, frozen) as a proof argument**, and use uniqueness against the supplied triple
  (NL1a §4). Its own proof is another lane's.
- **The framework:** X328's conic-with-wave library is on `swarm`: `QS/Lib/Conic{Orbit,Chart,Waves,Recurrence,
  Columns,Slots}.lean`, `gen/conic_lower.py` and `gen/conic_pivots.py`. Its interface is in
  [x328_interface.md](x328_interface.md). Lane X328, proving 26C with it now, is the worked example. Use it, and
  don't build a second framework. If it lacks something, add it to these modules in a general form and say so in
  `result.md`.
- **M279's arithmetic:** lane M330 harvested it: `Data.FullSpeedTestCert`, `FullSpeedTestConvert`,
  `FullSpeedTestPole` and `Proofs.FullSpeedTestChain`. It is under review and not yet on `swarm`. Work on the jets
  and pivots first. When you need these modules, write `WAIT M330` in your status line, and the orchestrator merges
  them into your branch.

**Frozen statements you may use:** every row of the [register](../../lean-pressure/STATEMENTS.md).

**Decisions already taken** (the user, 21 Dec):
- X313's shorter ending is formalized. 23, 25, 26 and 29 will be retired, and the 101 modules of
  `rounds/R25/X313_ending/static.txt` §1 deleted. Do not import those modules. Their generators may serve as a
  start.
- `CompatibleOn` (b₀₃ = 0) is a hypothesis of 23F.
- Calculations go in `QS/Data/`, each with a generator in `gen/`, a replay command, hashes and its `CALCULATIONS.md`
  entry; no `native_decide`. Applications go in `QS/Proofs/`.
- Measure every generated table and heavy module (wall, peak). Without a wave, 23's `FullLowerJets` took 249 s and
  21.5 GB. Checks above about 3 GB go to the cluster. Add the REQ row to `rounds/R25/JOBS.md` in your worktree, and
  write `URGENT: REQ <name>` in your status line, because the watcher reads only the main checkout. X328's
  `swarm/X328/cluster/build.sh` (on its branch) shows a driver that works. No local clean build.
- Readability counts as a goal in its own right: name the steps, and don't duplicate what QS/Lib, the framework or
  M330's harvest provides.

**Small proofs:** as the proof needs.

**Setup:** cores 8-9, memory 4 GB, worktree `~/Code/mhd_wt/X329`, time limit 5 h from the start in
`rounds/R25/LANES.md`.
