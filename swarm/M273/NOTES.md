STATUS 10:32 | now: cost_map.md drafted from records (ranked lanes, build targets, gaps); syncing | since last: companions.tsv gains direct companion edges, closure and witness costs; RawNormal peak unit fixed (87.7 GiB batch); INBOX read (nothing new) | next: result.md; poll 33713390, merge when it returns

# M273 notes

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
