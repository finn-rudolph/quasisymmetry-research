Last updated 2026-11-25 08:42 by M88 (Claude Opus 5.5)

# M88 notes

Status: started 08:15; reading done (LANE, COMMON, MISSION, PRIOR_ART, line_calibration, M60 result/NOTES/tools,
M61 cluster README/gen.sh, M84 REVIEW addenda, M70 cluster README and Sec. 4, rules/CLUSTER.md, K entries, facts
97c10cc1 344bb284 841e645a dd5bb762 fc3ae9bc, R11 I39 I75 U32, bulletin). Cores 4-7.

## Plan

1. T1 generator `cluster/gen.sh P OUT` (exp60 over Q, core60 plane and in-plane line mod P, ms60 --wsub
   (2,1,3,2,5) --write-only, lint, sha256). Reproduce the line locally at 65521 (local master build
   ~/opt/msolve-master-ws, not yet suite-passed by M91: calibration only). Then requests M88/GEN, W11H3L, W11H3.
2. T2 gate: ET0 (M70's h = 0 chart) on lines of h = 0, DRL vs weighted, even core alone as control.

## Done

- 08:40 T1 generator `cluster/gen.sh P OUT` written and tested (pipeline from an empty directory at 65521,
  `runs/gen_test_65521.txt`; 65519 too). Hashes in `cluster/README.md` (W11H3L); gen.sh checks them (fail-closed).
  The 65521 line input is byte-identical to the prior-art check's tested input (b46b6227..., 0.11.0 `[1]` 15.8 s).
  The 65519 line is another elimination (53 polys: core60's greedy tie-break by term counts differs by prime); the
  plane cores too differ in pivot rows by prime (a5v/ni5 rows), both 50 polys; all pivots g0^a s0^b. Plane guard
  zg0 t^2 u^2 - 1.
- A local master run of the line is refused by the tooling (M91's working-tree qslib: the workstation master build
  ~/opt/msolve-master-ws has no suite pass yet). I do not bypass it and do not run 0.11.0 (brief). To do when
  `qslib/msolve_passes.jsonl` lists that binary: run the line with master locally (calibration).
- `cluster/f4prof.py`: compresses an msolve -v 2 log (DMTCP segments included) into a small F4 profile (tested on
  M60's hl11 log).
- Requests written: W11H3L (gen + line, both primes), W11H3 (plane, both primes, master, DMTCP), W11H3U (uncapped
  variant at 65521, pricing).

## Dead ends

## Next steps
