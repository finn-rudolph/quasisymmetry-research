# Lean proof lane X332 · 25F and the splits of 25 (NL2b steps 1–2)

**Rules:** `rules/lean/PROOF_LANE.md`, with the paths of `lean-pressure/README.md`: write in `lean-pressure/` and
`swarm/X332/`.

**Task:** steps 1 and 2 of M329's migration plan ([NL2b](../M329/NL2b.md) §5.2):
1. **The three splits** (§3.1, moves only): `QS.Lib.ClockEndBalanceBoundedCore` out of Bounded, the old-route
   `QS.Proofs.ClockCurveExclusionLocalSix` out of Local, and `Full.exclude` out of Filters. Afterwards the P5 chain
   from Local to Spin no longer has X313's cut in its import closure. Run the closure check of §6.2
   (`swarm/M329/scan/split_check.py`).
2. **Prove 25F** (`QS.ConicCubicFrequency`, frozen) in `QS/Proofs/ConicCubicFrequency.lean`. This is NL2b's N9
   (500–900 lines), from [NL2a](../M329/NL2a.md) §5 and X313's [cubic choice](../X313/route.md#the-cubic-choice).
   Add the helpers N10 (§4) and `curvature_algebraic` in r (§5.2 step 2).

These steps are independent of `Curve`. Do **not** edit `Curve` or the heavy modules upstream of it. That is merge 1
(step 3), which waits for the measurement m4 and a separate lane.

**Frozen statements you may use:** every row of the [register](../../lean-pressure/STATEMENTS.md).

**Decisions already taken** (the user, 21 Dec):
- X313's shorter ending is formalized. 23, 25, 26 and 29 will be retired, and the 101 modules of
  `rounds/R25/X313_ending/static.txt` §1 deleted. New P5 modules must not import them (NL2b §5.3). The splits may
  edit 25's files; that is their purpose.
- 25E and 25F are split as in NL2a (decision 1, A). `CompatibleOn` is not assumed where the frozen statement omits
  it.
- Measure each changed and new heavy module (wall, peak). Checks above about 3 GB go to the cluster: add the REQ row
  to your worktree's `rounds/R25/JOBS.md` and write `URGENT: REQ <name>` in your status line. X328's
  `swarm/X328/cluster/build.sh` on its branch shows a working driver. Read 33884030's `check.log` in scratch:
  `$PWD/../out/ORCH/checkM282/run-33884030-0/check.log`. No local clean build.
- Readability counts as a goal in its own right.

**Small proofs:** as the proof needs.

**Setup:** cores 2-3, memory 4 GB, worktree `~/Code/mhd_wt/X332`, time limit 5 h from the start in
`rounds/R25/LANES.md`.
