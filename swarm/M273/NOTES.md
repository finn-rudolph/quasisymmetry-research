STATUS 03:47 | now: DONE; final sync | since last: cost_map.md rewritten on the measurement, result.md written (giants: not needed), companions.tsv with own / kernel / typeclass columns; INBOX read | next: none (giants decision is the user's)

# M273 notes

## 03:40 · M273/main merged (scratch/M273/main/, analyze_main.py -> scratch/M273/analyze_main.txt)
- 4,289 ok, 4 timeout (MatchedLast, CubicExampleRows, FiveShape, ProfileSteps), 3 OOM error (FiveCompare,
  AlgStarDirect, ProfileIdentity; job total 403 GB vs 384 GiB, 7 others running). All 7 on node2433.
- Nodes: 74 modules on node2316 (EPYC 7543, restart 0), 630 on node2303 (EPYC 7763, restart 1), 3,592 on node2433
  (Xeon 8580, restart 2). Longest-first order put the recorded-heavy modules on the AMD nodes. One cross-node pair:
  TransverseEndSlowCubic CPU 401 s (EPYC 7763, main, 8 at once) vs 201 s (Xeon, calibration, 2 at once).
- Calibration (16 modules, Xeon): profile overhead median 1.04; main/calibration elapsed 2.9 but CPU 1.04: small
  modules' elapsed in main is storage wait (import-only: median 23 s elapsed, 1.35 s CPU; 91,942 s summed).
- Faithfulness: olean differs from the cache's for every module, also unprofiled ones (likely the main module name,
  which Lake passes and the plain lean call does not; unverified). Times: 36 of 46 modules with records >= 60 s
  within [0.67 x fastest, 1.5 x slowest record]; 9 faster than any record (versions changed or contended records:
  HalfLast 11 s vs 4,837 s), 1 slower (ClockDiskInputCompare on EPYC 7543).
- measure.py PROF_RE misses e-notation (`2.97e+03s`), i.e. every category >= 1000 s. Recovered from output_tail
  (600 chars of an ok run). build_table.py / analyze_main.py do this (full_profile / prof).
- Mechanism (own time of ok modules, 65,383 s): kernel 40,656 (62 %), typeclass inference 16,152 (25 %),
  interpretation 2,185, other 3,590, unattributed 2,801. 13's data families 0.83-0.93 typeclass; 21, 23, 25, 27,
  large tilt 0.95-1.00 kernel. RawTangent: typeclass 2,480 of 2,694 s, ring 28 s, kernel 15 s.
- whatif --measured: critical path 87,637 s (24.3 h) now with Mid 2,222 + RawTangent 2,737; split -> 73,868 s; 20's
  chain 74,741 -> 5,658 s (Mid > Corrections). Caveat stronger now: typeclass time may sit in the definitions.

## Done 20 Dec: steps 1-2 below completed (main merged; cost_map.md and result.md rewritten)
Only the user's giants decision is open. cost_map section 9 now recommends **no giants**: the measured run shows each
family's mechanism, and the open question (where 13's typeclass time sits) needs a Lean-editing lane's RawTangent
experiment, not a cumulative profile. If the user still wants giants, fix `PROF_RE` in cluster/measure.py to
`[\d.e+-]+` first, then step 4.

Old plan (paused 10:46 on 19 Dec), kept for the record:
1. Read INBOX.md and `swarm/sw jobs M273`. Strip any user names or home paths from logs before committing anything.
2. **main returned.**
   - Extract `../out/M273/main/M273_main.tgz` into `scratch/M273/main/`. Check the smoke results, the number of
     `ok` / `timeout` / `error` / `mismatch` rows and `olean_matches_cache`.
   - Run, all via `swarm/sw run M273`: `build_table.py --measured scratch/M273/main/modules`, `companions.py`,
     `whatif.py --measured`.
   - Calibration: compare `calib_prof` with `calib_plain`, and both with main, for profile overhead and contention.
     State the factor before comparing modules.
   - Update cost_map.md:
     - the status line;
     - §1 (shares, measured critical path);
     - §3 (add CPU, own peak, import-only time, kernel time; the top-15 table becomes measured where `ok`);
     - §4 (cheap companions get numbers);
     - §5 (family peaks);
     - §7 (re-rank the targets by measured time; check whether any module outside 13, 20–23, 25, 27 is slow).
   - Register-prose giants in main (`FiveShape`, `FiveCompare`, `MatchedLast`, `ProfileIdentity`,
     `CubicExampleRows`, maybe `AlgStarDirect`) will be timeout or error rows: keep their register records and say
     so.
   - Then update result.md: measured evidence level; unfinished runs.
3. **main failed** (smoke exit 3, or the cache checks): read the Slurm log tail and fix nothing in `cluster/` while a
   job may restart from it. Report the failure in result.md and propose a fix as a new request only after a local
   stand-in test.
4. **The user chose giants.**
   - Narrowed: trim `cluster/tasks_giants.txt` to its 4 chain lines (RawNormal, RawR43, RawArea, TransverseInvN).
     Update the giants section of `cluster/README.md` (16 cores, 256 GB, 20 h). Run `swarm/sw ask M273 giants "..."`.
   - Full: nothing to change.
   - On return: the same merge as main (`--measured scratch/M273/giants/modules`). Add the profile split for the
     chain to cost_map §7.1, which decides whether the definition/proof split shortens the critical path.
5. Sync and return "DONE", or "PAUSED: waiting for ..." if giants is still running.

Start 2026-12-19 09:56 EST; 4 h budget (cluster pauses do not count).

## Measurement design (swarm/M273/cluster/)
- No Lean in the workstation sandbox (`lean` not on PATH; ~/.elan unreadable) and the brief forbids builds here.
  Network fetch of Lean sources was denied by the user; do not retry.
- Method: one `lean` process per module from the verified cache run-33707756-0 (read only), with Lake's step
  `lean <src> -o -i -c` + lakefile leanOptions (Lake passes them via `--setup`, which we do not reuse: its paths
  point into donor builds). `--profile -Dprofiler.threshold=2000` as Mathlib's bench wrapper does
  (`lean/.lake/packages/mathlib/scripts/bench/build/fake-root/bin/lean`): cumulative profile categories, the
  format `\t<name> <x>(m?s)` after `cumulative profiling times:`.
- Records: wait4 rusage (wall, user, sys, maxrss), sampled RssAnon, profile, import-only header process,
  olean identical to cache's (faithfulness), source sha256 vs task list (provenance).
- Workers pinned to distinct physical cores (allocations contain hyperthread pairs: PIN WARNING in 33707756).
- Driver pitfall fixed: a child forked from Python counts the parent's pages in ru_maxrss until exec, so the
  driver streams sources (never holds a 49 MB file).
- Tests: stand-in lean in $TMPDIR (ok, timeout, sha mismatch, resume, whole job script on a simulated layout).
- `make_tasks.py`: 4,311 modules (QS.lean + QS/**); giants = recorded >= 2,000 s (15, 152,383 s recorded).
- The job runs the checkout of its (re)start time: keep swarm/M273/cluster/* working.

## Cluster requests
- main: 33713390 submitted 10:10 at 5a74eef (32 whole cores, 384 GiB, 12 h, preemptible). Expect 4-6 h.
- giants: held by ORCH for the user (512 GB, 24 h, ~500 core-h). Map is built without it.

## Constant-level use: DENIED tool path, do not retry
- Writing a Lean checker (EDGE/REACH via getUsedConstantsAsSet) was denied twice: as a .lean file and as Lean
  embedded in a Python generator. Not retried. It stays a named measurement for a lane allowed to write Lean.
- Text evidence instead (paths.py, whatif.py, $TMPDIR scans):
  - No module of 20's closure outside the raw-row chain names any of the 14 chain theorems (val_W40..W04,
    val_N31..N04, val_L22..L04, val_R43, identity_N). None of the four callers of Flow.correct
    (TransverseAlgComponents, TransverseAlgEmbedding, TransverseInvConstant, TransverseInvPath) is in 20's closure.
    20 meets the chain only through `structure Correct` (TransverseInvCorrect) as a hypothesis type
    (TransverseCenterMap.Map.along, TransverseAlgForced) and the defs Jet.N, Jet.Q/C/M.
  - SignedForms, Weights, ForceN, SlowQuartic, ScaledRows name no chain theorem either: def-only consumers.
  - Theorem DAG in the chain: W40/W31/W22 -> N31 -> L22 -> R43; N22 -> L13 -> R43; N13 -> L04 -> R43;
    R43 uses N04, N13 directly. Proof shape: `simp only [defs, earlier val_*, derivation rules]` then
    `linear_combination (norm := (simp only [Jet.coX]; ring1)) z.coX * h.unit`. Value defs: vN31 125k chars,
    vL22 108k, vR43 102k, vN22 68k, vL13 52k, vN13 47k, vW40 45k.
- whatif.py (records, unrecorded = 0 s): critical path 82,195 s (22.8 h) as imports stand; 68,232 s (19.0 h)
  after a definition/proof split of the chain; 20, 22, 23, 26, 29, 30 then no longer contain the chain proofs.

## Other records found
- 23's final split route (X225, 33144386): three checks passed on 2 cores, 32 GB, 4 h 04 including
  dependencies, peak 21.7 GB. Earlier 23 routes: 395 GB (X240/stack), OOM at 320 GB (X254/half).
- Join job 33701935 timed FullFifth and HalfLast one-thread, but both were cache hits (user 2 s): no measurement.

## 10:32 · cost_map.md (records only)
- companions.py now also writes closure_seconds, direct companion imports/consumers (transitive reduction of
  proof-module imports) and witness costs. Only 20's and 26's witnesses are costly (CubicExampleRows).
- build_table.py: RawNormal's REGP peak is the X261/normal batch peak 91,986,872 KiB = 87.7 GiB (was written 92).
- Caveat found in X261/result_3.md: the chain's definitions (vN31, coN31, coN22, ...) exhausted 30M heartbeats in
  pending-mvar synthesis and carry 350M budgets. whatif.py takes the definitions module as free, so its split gain
  (22.8 h -> 19.0 h) is an upper bound until RawNormal's declaration profile is measured.
- X257/fiveClean 33314448: TIMEOUT at 5 h with batch peak 797 GB of 800 GiB (not "1 TiB exhausted").
- TransverseInvPole does not import ScaledRows (imports TransverseInvParams only).
- X186 route: 41's statement on the inner solid + df0ad718 + cb833b77 (collar). Needs all costly branches.
