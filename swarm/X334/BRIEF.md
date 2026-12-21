# Lean proof lane X334 · merge 1 of the 25 side: `lvl` in `Curve` (NL2b step 3)

**Rules:** `rules/lean/PROOF_LANE.md`, with the paths of `lean-pressure/README.md`: write in `lean-pressure/` and
`swarm/X334/`.

**Task:** step 3 of M329's migration plan ([NL2b](../M329/NL2b.md) §5.2), merge 1:
- the field `lvl` (3 ≤ lvl ≤ 4) in `Curve` and `reduce_at` (§3.2);
- the 88 edits of [map.tsv](../M329/map.tsv);
- `h6 : u.lvl = 4` on the old route's lemmas (§2.2);
- `LocalSix`, `Proofs.ClockCurveExclusion` and the `Harmonic.Setup` module, as §5.2 lists them.

Keep the invariants of §5.3:
- the old proofs of 23, 25, 26 and 29 compile;
- the import closure of every new P5 module avoids the 101 cut modules;
- frozen files are unchanged;
- no new module imports Bounded, `LocalSix` or Filters.

**Start from X332's splits.** NL2b's step 1 (BoundedCore, LocalSix, FullExclude) is on branch X332, not yet on swarm:
its proof review accepted it, and its cluster check X332/splits (33932249) is pending. Merge branch X332 into
yours first. ORCH will tell you the check's result.

**Corrections from M329's [review](../M329/REVIEW.md)** (read it, and its probe `review/CurveLvlProbe.lean`, which
typechecks §3.2's structure and `reduce_at`):
- More kept code reads level five than NL2b says. FrameEnd's `four` reads it through numerals on the P5 `k_pole`
  path (`delta_mem` at n = 3 reads `u.rows.2 5`), and so does Unit's `not_unit`.
- `ZeroFrame.regular_modes` needs a split on the level, modelled on `recover_late`'s `by_cases`, not just a bound
  edit.
- The `delta_mem` bounds at FrameEnd lines 41, 48–49 and 71–72 are missing from map.tsv.

**Build in two stages:**
- **Stage A.** Build the edited modules and the cheap modules after them, so type errors show up within minutes.
- **Stage B.** The full rebuild:
  - 610 modules, confirmed by M329's job m4: Lake does not stop at unchanged interfaces;
  - about 3.6–4.7 h on the critical path;
  - an unconstrained peak of about 1.1–1.2 TB.
  - So ask for one 1.2–1.5 TB node, or for a staged build that keeps `MatchedLast` (540 GB) and
    `ClockProfileIdentity` (380 GB) apart, with a 12 h limit. Details are in the review's merge-1 section and
    `review/merge1_schedule.txt`.
- Build in **pool**: `out=$HOME/orcd/pool/orch/out/X334/...`. Scratch and pool each have a limit of 1,000,000 files
  (`rules/CLUSTER.md`), and one private build copy is about 74,000 of them.
- Start from the verified build of run 33884030. Its project is in pool; its `check.log` is in scratch:
  `$PWD/../out/ORCH/checkM282/run-33884030-0/check.log`. X328's `swarm/X328/cluster/build.sh` on its branch shows
  a working driver.
- Add each REQ row to your worktree's `rounds/R25/JOBS.md` and write `URGENT: REQ <name>` in your status line. No
  local clean build.

**Then, while stage B runs:** steps 4 and 5 add new files only:
- the P5 classification N2–N5 in new modules (NL2b §4 and §2.3);
- the proofs of 25E (`QS.EarlyPairConic`), 25C (`QS.CubicPairConic`) and 26′ (`QS.CubicFirstConic`), which are
  N6–N8.

Do as much as the time allows, and name what is left as lemmas. Notes from other lanes:
- 25E's conjunct `¬ActiveAt s 3 3` is unused by X331's assembly. It is probably free through
  `Full.Pole.third_missing`. If proving it costs real work, tell ORCH; the row stays frozen unless the user reopens
  it.
- 26′ may use 26C's statement (X328 proves it) and 25F (proved by X332).

**Frozen statements you may use:** every row of the [register](../../lean-pressure/STATEMENTS.md). No frozen
statement or Defs file imports Lib or Proofs, so the `Curve` edit leaves their meaning untouched.

**Decisions already taken** (the user, 21 Dec):
- `lvl` in `Curve` itself (NL2b §5.4), rather than a structure beside it. No D0.
- 25E and 25F are split as in NL2a, all four 25 statements frozen.
- 23, 25, 26 and 29 retire after the integrated check, so keep the old route compiling until then.
- Readability counts as a goal in its own right. Measure each heavy module (wall, peak).

**Setup:** cores 4-5, memory 4 GB, worktree `~/Code/mhd_wt/X334`, time limit 5 h from the start in
`rounds/R25/LANES.md`.
