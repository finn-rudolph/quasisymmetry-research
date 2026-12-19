STATUS 10:09 | now: registering cluster requests main + giants; then the records-based map | since last: measurement driver written and tested with a stand-in lean | next: cost_map.md from records, attribution by companion and family, ranked list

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
- Driver pitfall fixed: a child forked from Python counts the parent's pages in ru_maxrss until exec, so the
  driver streams sources (never holds a 49 MB file).
- Tests: stand-in lean in $TMPDIR (ok, timeout, sha mismatch, resume, whole job script on a simulated layout).
- `make_tasks.py`: 4,311 modules (QS.lean + QS/**); giants = recorded >= 2,000 s (15, 152,383 s recorded).

## Cluster requests
- main: smoke + 4,296 modules + calibration; 32 cores, 384 GB, 12 h. Expected 4-6 h.
- giants: 15 modules, 32 cores (4x8), 512 GB, 24 h, non-preemptible preferred. Lower priority.
