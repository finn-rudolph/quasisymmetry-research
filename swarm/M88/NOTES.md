Last updated 2026-11-26 17:05 by M88 (Claude Opus 5.5)

# M88 notes

Status (2026-11-26 17:05): ENDED with result.md. T1 and T3 decided ([1] at both primes; the three-parameter run 14 h / 27.6 h,
161 GiB). T2 pending: full ET0 30476306/08 and main2A 30478081 running; e24, e32 (both primes) and main2B (65521) [1].
What each pending answer means: result.md Sec. 4. Started 08:15 on 11-25; reading done (LANE, COMMON, MISSION, PRIOR_ART, line_calibration, M60 result/NOTES/tools,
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
  variant at 65521, pricing). SUBMITTED 08:46: W11H3L 30464471 (65521) / 30464472 (65519); W11H3 30464473 /
  30464474 (afterok); W11H3U 30464475 (afterok 30464471). Outputs on the cluster ../out/M88/W11H3_<P>/.
- T2 tooling (no msolve run yet; waiting for the local master suite pass):
  - M70's cores rebuilt into scratch/m70 (qmodel.py 15 4: canonical sha256 88ab5152..., equal to M56's; h0_chart.py).
  - `et0.py p {ET0|control} OUT.ms [--line g0,s0,dg,ds] [--wsub ...] [--strip] [--wscale]`: M70's ET0 / control,
    plane or line; the plane output is byte-identical to M70's h0_rigid.py --write (ET0 13ec0f87..., control
    3475a514...). `run88.py` (runner: master via qslib default, F4 profile into runs/f4_<tag>.txt, results88.jsonl).
  - Structure (exact, from the composed N0): no grading makes ET0 quasi-homogeneous; e7_5 occurs only linearly, in
    the Pp entries of the stage-9 rows 7, 8, 9; the C' columns have s-power contents (1,1,0,2,2,3,3,4,4; Pp s^1);
    five C' entries are c g^a s^b (24 e3_3 - 1) or (32 e3_3 - 1) (rows 1, 3, 5, 8, 10 for o4_2, o5_3, o5_4, o6_3,
    o6_4): w3, w5, w6, w7, w8 can be eliminated in the chart (24 e3_3 - 1)(32 e3_3 - 1) != 0, leaving 7 rows in 4 w's;
    charts e3_3 = 1/24, 1/32 separate (smaller). Not built yet.
  - `wsearch88.py`: hill-climb weight search (M60's criterion). ET0 in DRL: 17 (line) / 19 (plane) of the unknowns
    in no top form. Covering vectors at the SAME max degree (plane 18, line 12): plane/generic line
    w=(3,3,2,5,4,7,6,9,8) e3=(2,2,1) e4=(4,4,3) e5=(6,5) e6=(8,7) e7_5=9 (about 2k-5 by level k); s = 2 line:
    see `scratch` command lines in the next run log. Inputs written in scratch/et0 (DRL and weighted, lines s = 2
    (0,2,1,0) and generic (5,2,3,7), controls).

- 09:06 W11H3L OUT (`rounds/R11/cluster_out/M88_W11H3L/`): input hashes OK at both primes (generator 187 s);
  line UNIT at 65521 in 92 s, 0.22 GB, and at 65519 in 147 s, 0.27 GB; master v3 build, 16 threads, AMD EPYC 7352
  (node1294, node1339). F4: 8147 / 8561 pairs reduced, max matrix 5693 x 10733; TIMINGS: update 90-93 % of the time
  (22 M GM-criterion checks), cpu/elapsed 13x. Against the workstation's 0.11.0 on 4 threads (15.8 s) that is 5.8x
  slower: CPU speed explains at most ~2x; the rest is master's pair update on 16 threads (or update in general:
  M60's local plane log p3_11_w21325 shows ~10 s rounds of 300 pairs at matrices ~17k x 45k, i.e. per-round cost
  far above the matrix size). Matters for the pending plane jobs (16 threads). To measure locally once master
  passes: the line with master at 1, 2, 4 threads.
- 08:56 `et0.py --chart main|e24|e32` (the split by (24 e3_3 - 1)(32 e3_3 - 1)): main = 19 equations in 18
  unknowns (w0, w1, w2, w4 left), degrees up to 29, 144k terms, guard z g s (e3_3 - 1/24)(e3_3 - 1/32) - 1; e24, e32
  = 24 equations in 22 unknowns, degrees <= 16, 14.6k terms. The pivot factors are asserted in the code.

- 09:14 the workstation master passed M91's suite (qslib/msolve_passes.jsonl). T1 line locally with master:
  3.9 s (4 thr), 5.5 s (2), 6.3 s (1), update 0.5 s, same F4 counts as the cluster (`runs/f4_w11h3l_65521_t*.txt`).
- 09:22 W11H3T OUT (`rounds/R11/cluster_out/M88_W11H3T/`): v3 (EPYC 7352, node1339): 1-8 threads 3.6-9.4 s,
  16 threads 51.2 s (update 43 s, 84 %), 16 threads OMP_WAIT_POLICY=PASSIVE 4.3 s; spr (Xeon 8562Y+, node4504):
  2.2-5.2 s at every setting. All UNIT. LESSON (candidate K entry): master at 16 threads on v3 nodes with the
  default (spinning) OpenMP wait policy can lose 10-20x in the pair update; PASSIVE removes it. The orchestrator
  cancelled the pending plane jobs and resubmitted them with OMP_WAIT_POLICY=PASSIVE: W11H3 30468143 (65521),
  30468145 (65519); W11H3U 30468146 (pending on the per-user memory limit); asked M91 to make PASSIVE the default.
- 09:17 T2 gate, ET0 on the line s = 2 (g, s) = (t, 2), 65521, master 4 thr: weighted (WL, gate_inputs.sh) `[1]`
  in 93.7 s, 1.0 GB, max weighted degree 13, max pair list 75.8k, largest matrix 55006 x 77078
  (`runs/f4_et0_s2_w_65521.txt`). DRL: OOM-killed at the 3 GB cap after 164 s (journal: oom-kill), F4 at degree 8
  with 47k pairs (twice). Unfinished, not a result. (msolve's log is block-buffered: a killed run leaves 8 KB.)
- 09:31 ET0 on the generic line (5 + 3t, 2 + 7t), weighted WP: OOM at 3 GB after 6 min 40 s, at weighted degree
  17-18 with 88.7k pairs, matrices ~130k x 170k. Unfinished locally -> cluster (rule: lines that do not close in a
  few GB go to the cluster).
- 09:33-09:38 THE SPLIT (et0.py --chart, sound for a `[1]`: ET0 = chart e24 (e3_3 = 1/24) u chart e32 (e3_3 = 1/32)
  u chart main ((24 e3_3 - 1)(32 e3_3 - 1) != 0, five kernel coordinates eliminated; every pivot's factors asserted
  in {g, s, e3_3 - 1/24, e3_3 - 1/32}); g s != 0 throughout):
  - generic line: e24 `[1]` 3.1 s / 0.15 GB; e32 `[1]` 9.6 s / 0.26 GB (weights WE);
  - THE PLANE h = 0: **e24 `[1]` 94.4 s / 0.93 GB; e32 `[1]` 186.8 s / 1.56 GB** (65521, master ws, 4 thr, WE;
    CLAIM, one prime; `runs/f4_et0e24_plane_w_65521.txt`, `runs/f4_et0e32_plane_w_65521.txt`).
  - main chart on the generic line (weights WM): OOM at 3 GB after about 6 min of computing (the laptop was
    suspended 09:39-10:20 in between), weighted degree 15-19, 88k pairs, matrices to 100k x 158k. Unfinished
    locally -> cluster.
- Gate inputs: `gate_inputs.sh P OUT` (all line/plane/chart/control inputs; hashes in `runs/gate_inputs_65521.txt`).

- 10:28-10:33 the charts at 65519: e24 `[1]` 87.3 s / 0.93 GB, e32 `[1]` 197.7 s / 1.56 GB, F4 counts identical to
  65521's (`runs/f4_et0e2{4,32}_plane_w_65519.txt`). So e24 and e32 on the whole plane h = 0: CLAIM, two primes,
  one engine (master ws, suite-passed), one writer (et0.py on M70's chart).
- 10:35-10:47 positive controls locally, all unfinished at 3 GB (OOM; not results): even core alone on s = 2
  weighted, -l 2 (3.4 min); even core with e3_3 = 1/24 on the plane, -l 2 (300 s timeout, 2.2 GB, degree 23,
  matrix 717k x 722k); with e3_3 = 1/32 (OOM). -> cluster (ET0L controls).
- `cluster/gen_et0.sh P OUT` (Q-model sha check, h0 chart, gate_inputs.sh, 13 hash checks; pipeline tests
  `runs/gen_et0_test_{65521,65519}.txt` rc 0). README sections ET0GEN, ET0P, ET0L written.

- 10:56 ET0GEN 30476302/03, ET0P 30476305-08 (main chart and full ET0, both primes), ET0L 30476309-14 submitted
  (orchestrator; checkout 155cf9d).
- 11:00-11:10 `et0.py --chart main2|main2A|main2B`: main with the pivot factors divided out of the rows (98.9k terms,
  degrees <= 27); row 0's w0 coefficient is c s P0, P0 = g s + 4 s^2 + 4 e3_3 (const): main2A (P0 != 0, w0
  eliminated, 18 eq / 17 unknowns), main2B (e3_3 = -(g s + 4 s^2)/4, 19 / 17). Local: main2B generic line `[1]` 0.5 s;
  main2B plane OOM 3 GB at 4.4 min (degree 21-23, 71k pairs); main2A generic line OOM at about 2.7 min. Requested as
  ET0P2 (65521; new OUT ET0b_65521). gate_inputs.sh writes them; gen_et0.sh checks 15 hashes (tests rc 0).

- 11:38 **T1 ANSWERED: the plane h0 = 3 at stage 11 is UNIT at both primes** (OUT rows 11-25 11:38;
  `rounds/R11/cluster_out/M88_W11H3/`, `M88_W11H3U/`):
  - W11H3 65521 (30468143): master-spr (sha 12803454...; suite-passed build), Xeon Platinum 8562Y+, 16 threads,
    PASSIVE, -m 300: 334 s wall (5:34), peak 4.79 GB; input 83fe8365 (the checked one); answer `[1]:`.
  - W11H3 65519 (30468145): master-v3 (sha 2cdbb960...) on a Xeon Gold 6338, 16 threads, PASSIVE, -m 300: 190 s,
    4.88 GB; input f85dbd2e. Counts once M91's v3 suite run passes.
  - W11H3U 65521 (30468146): no pair cap, master-spr, Xeon Platinum 8580: 157 s, 17.3 GB.
  - F4 logs on the cluster (`../out/M88/W11H3_<P>/w11h3m.log`, `w11h3u.log`): f4prof.py outputs requested.
- Price (heuristic where said):
  - line-to-plane factor of (i), same CPU model (8562Y+, 16 thr, PASSIVE): line 3.8 s (W11H3T) -> plane 334 s:
    ~90x in time; memory 0.22-0.27 GB (W11H3L) -> 4.8 GB: ~20x. Locally the line is 3.9 s / 0.21 GB (4 thr).
  - (ii-a)'s chart-AN plane, master, spr, 16 thr: line 38 s / 2.6 GB -> plane 6.2-7.4 h / 183-185 GB: 580-700x,
    ~70x; 0.11.0: 290-470x, 58x. So (i)'s plane h0 = 3 is ~80x cheaper in time and ~38x in memory than (ii-a)'s.
  - pair cap: -m 0 is 2.1x faster for 3.6x the memory (K60's direction, smaller gap than (ii-a)'s 0.11.0 3.6x).
  - Route D (all three parameters), heuristic: third parameter like the second (x90, x20): ~8 h, ~100 GB (-m 300,
    16 thr); like (ii-a)'s second (x600-700, x70): 55-65 h, ~340 GB. Order of magnitude: 10-60 h, 100-400 GB.
    STRATEGY_i's earlier guess (200 days, 600 GB) was from DRL/0.11.0 profiles. Caveat: the 3-parameter core has
    max degree 34 / sum 1163 against the plane's 27 / 909 (M60), and its DRL top forms contain no unknown.
  - 11:4x the user said go: brief section "Scope added 25 Nov" (T3: step 1 plane s0 = 2, step 2 all three
    parameters, both primes, master + DMTCP + PASSIVE, calibration beside it).
- 11:40-11:58 T3 generator `cluster/gen3.sh P OUT` (raw all-symbolic export 72 s, 3-parameter core 52 polys max
  degree 34, spec60 plane (3, a, b) and line (3, 2a - 7, 2 + 11a), weights W3 = (3,2,4,3,5); step 1 plane (t, u, 2)
  and line (3 + 5t, 2t - 7, 2) by core60, weights (2,1,3,2,4); lint; 5 hashes per prime checked, fail-closed).
  Pipeline test from an empty directory `runs/gen3_test_65521.txt` rc 0; 65519 hashes from a reused directory.
  Local lines (master, 4 thr): w11alll 1.8 s / 0.09 GB at both primes (x2 weights 3.6 s, plane vector 2.2 s: W3
  stays); w11s2l 4.4 s / 0.27 GB. w11all is 1.23 M terms (36.8 MB). Requests W11GEN3, W11S2, W11ALL (README).

## Ended 26 Nov (was: RESUME HERE 11:58; superseded by result.md Sec. 4 and 9)

Pending cluster requests (`swarm/sw jobs M88`):
- W11H3 30468143 (65521), 30468145 (65519); W11H3U 30468146 (uncapped, 65521): T1, the plane h0 = 3. On the answer:
  read the driver output (segments, Elapsed, Maximum resident), the F4 profile (f4prof.py), the answer head; then the
  price in result.md: plane time and memory against the line (local master 3.9 s / 0.21 GB on 4 threads; cluster
  4.3 s with PASSIVE at 16 threads v3, 2.2-3.8 s spr) = the line-to-plane factor of (i); compare with (ii-a)'s
  (master: line 38 s / 2.6 GB on 16 threads spr, plane 6-7 h / 183-185 GB); Route D extrapolation (heuristic).
- ET0GEN 30476302/03 (e24, e32 planes on the cluster builds), ET0P 30476305-08 (main chart et0m_plane_w and full ET0
  et0_plane_w, both primes), ET0L 30476309-14 (generic line x3 formulations, controls ctl_s2_w, ctle24, ctle32 with
  -l 2), ET0P2 (main2A, main2B planes at 65521; requested 11:11).
  - Main chart (or main2A + main2B) `[1]` at both primes + e24, e32 `[1]` (local, both primes) => ET0 empty mod p =>
    (AX)(i) on h0 = 0 at stage 10 mod p (CLAIM, 344bb284). Full ET0 `[1]` gives the same in one run.
  - Controls: non-unit expected; a `[1]` of ctle24/ctle32 means that chart was trivially empty (still valid).
- T3 (requested 11:58): W11GEN3 (per prime: gen3.sh + the two calibration lines), W11S2 (plane s0 = 2, both
  primes), W11ALL (the three-parameter run w11all at both primes, 32 cores 380 GB, up to three segments; and the
  calibration plane w11allp). On answers: price table (T1 plane, s0 = 2 plane, allp, all), what a fourth
  direction / stage 12 would cost; a non-unit -> -l 2, then elimination to the parameters.
- Then: result.md (T1 price, T2 answer, T3, structure, next steps), sync, final message.

- 11-25/26 cluster answers (JOBS.md rows M88/...; details result.md Sec. 2-4): w11allp `[1]` 124 s / 98 s; W11S2
  65519 `[1]` 271 s (65521 job 30482555: no OUT row); W11ALL `[1]` at 65521 (14 h 08, 161 GiB, znver4) and 65519
  (27 h 33, 160.6 GiB, spr): T3 decided. T2: ET0GEN e24, e32 `[1]` on the cluster at both primes; main2B `[1]` at
  65521 (1763 s, 15.9 GB); ET0L: full ET0 generic line `[1]` 340 s, main-chart line 58 min / 23.6 GB, DRL line OOM at
  190 GB after 10 h 52; controls non-unit (2033, 1859, 2004 elements); ET0P main chart cancelled by the orchestrator;
  full ET0 30476306/08 and main2A 30478081 running at the end.
- 26 Nov 17:05 result.md written; lane ended with T2 pending (decided with the orchestrator's leave: T3 should not wait
  for its referee). M104's twins declined (result.md Sec. 5).

## Dead ends

## Next steps
