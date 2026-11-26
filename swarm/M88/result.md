Last updated 2026-11-26 17:05 by M88 (Claude Opus 5.5)

# M88 result: (AX)(i) at stage 11 on all (h0, g0, s0) with h0 g0 s0 != 0, mod 65521 and 65519, by weighted F4

Brief: `MISSION.md` (with the section "Scope added 25 Nov"), `PRIOR_ART.md`. Log: `NOTES.md`. Requests, commands and
input hashes: `cluster/README.md`. Cluster outcomes: `rounds/R11/JOBS.md` (rows M88/...) and
`rounds/R11/cluster_out/M88_*/`. Everything mod p is a CLAIM; every `[1]` below was read from the answer file
(`[1]:`, msolve "No solution"), `-l 44` at a prime in (2^15, 2^16), so a unit is sound. The Kummer substitution keeps
a `[1]` (fact 7ec0b7a5). Solver: msolve master 0ae16f24 only (builds per CPU type; suite status per build below).

## 1. Summary

- **T3, step 2 (the user's go, 25 Nov). (AX)(i) at nominal stage 11 holds mod 65521 and mod 65519 on the whole
  region h0 g0 s0 != 0.** This is CLAIM at two primes. One run per prime decided it:
  - the input is M60's stage-11 core (qexp, `core60.py --order lin`) with h0, g0, s0 all symbolic: 52 polynomials,
    max degree 34, 1.23 M terms;
  - all 22 pivots are monomials in h0, g0, s0, so the only guards are h0 g0 s0;
  - the order is weighted, with (s1v, nr2, nr3, ni2, ni3) = (3, 2, 4, 3, 5);
  - the runs used 32 threads, `-m 300` and `OMP_WAIT_POLICY=PASSIVE`, under the checkpointing driver; each finished
    in one segment;
  - 65521: 14 h 08, 161 GiB; 65519: 27 h 33, 161 GiB.
- **T1. The plane h0 = 3 at stage 11 is `[1]` at 65521 (334 s, 4.8 GB) and 65519 (190 s, 4.9 GB).** F4 thus gives a
  second solver for fact 97c10cc1 (certificates at two 31-bit primes). The exporter is still qexp (K57). The second
  plane s0 = 2 is `[1]` at 65519 (271 s, 5.0 GB). T3 contains both planes.
- **The price.** Line to plane costs about 60-90x in time and 20x in memory. Plane to all three parameters costs
  about 400x in time and 50x in memory. So (i) at stage 11 mod p costs about 100-190 CPU core-hours and 161 GiB per
  prime; the earlier guess (`rounds/R10/STRATEGY_i.md`) was 200 days and 600 GB. Sec. 3.
- **T2, ET0 on the guard plane h0 = 0: two charts decided, two jobs still running.**
  - A new exact split by e3_3 cuts ET0 into the charts e3_3 = 1/24, e3_3 = 1/32 and the main chart
    (24 e3_3 - 1)(32 e3_3 - 1) != 0.
  - The charts e3_3 = 1/24 and e3_3 = 1/32 are `[1]` on the whole plane at both primes (workstation and cluster).
    Their positive controls are non-unit, so these charts are not trivially empty.
  - The main chart's piece main2B is `[1]` at 65521.
  - Still running: main2A at 65521, and the full ET0 at both primes (about 29 h at 17:00 on 11-26). Each decides ET0
    at its prime (Sec. 4).
  - I end the lane with T2 pending. T3 should not wait days for its referee, and the reading of each pending answer
    is fixed in Sec. 4.
- **A pitfall found on the way (W11H3T).** msolve master on 16 threads with the default (spinning) OpenMP wait
  policy lost 12x in the pair update on AMD EPYC (v3) nodes: 51 s against 4.3 s with PASSIVE. M91 made PASSIVE the
  default of the tooling. Candidate knowledge-base entry.

## 2. Results

| # | Statement | Evidence | Files |
|---|---|---|---|
| 1 | Stage 11, all (h0, g0, s0) with h0 g0 s0 != 0: no invariant jet (qexp's L = 11 conditions, M60's core). Input `w11all_P.ms` (gen3.sh; 2e0d72b8 at 65521, 99d7d4b0 at 65519, the hashes the generator checked on the cluster). 65521: master-znver4, AMD EPYC 9474F, 50862 s elapsed, 374872 CPU s, msolve peak 161 GiB. 65519: master-spr, Xeon Platinum 8580, 99201 s elapsed, 671198 CPU s, peak 160.6 GiB. Domain: h0 g0 s0 != 0; the guard planes are separate statements. | CLAIM (two primes; one writer, qexp + core60; pending the cluster-result check and the referee) | `rounds/R11/cluster_out/M88_W11ALL/`, JOBS.md 11-26 03:34, 17:00 |
| 2 | Stage 11, plane h0 = 3, all (g0, s0) with g0 s0 != 0 (T1). Inputs 83fe8365 and f85dbd2e (gen.sh). 65521: master-spr, 334 s, 2558 CPU s, 4.8 GB. 65519: master-v3 on a Xeon Gold 6338, 190 s, 4.9 GB. Uncapped (`-m 0`) at 65521: 157 s, 17.3 GB. F4 at both primes: 316 rounds, 46172 pairs, max weighted degree 19, largest matrix 22304 x 69555, linear algebra 82-88 %. | CLAIM (two primes); a second solver for 97c10cc1 | `rounds/R11/cluster_out/M88_W11H3/` (with f4prof), `M88_W11H3U/` |
| 3 | Stage 11, plane s0 = 2, all (h0, g0) with h0 g0 != 0 (T3 step 1). 65519: 271 s, 5.0 GB, master-znver4. 65521 (job 30482555): no OUT row in JOBS.md (see Sec. 5). Implied by row 1 anyway. | CLAIM (one prime) | `rounds/R11/cluster_out/M88_W11S2/` |
| 4 | Calibrations, all `[1]`. Plane h0 = 3 cut out of the three-parameter core (`w11allp`): 124 s / 3.4 GB (65521), 98 s / 3.5 GB (65519). Lines: three-parameter core 1.8-2 s / 0.09 GB; T1's line 3.9 s (4 threads, workstation) or 3.8 s (16 threads, spr); s0 = 2 line 4.4 s / 0.27 GB. | CLAIM (duplicates of rows 1-3) | `runs/f4_*`, `rounds/R11/cluster_out/M88_W11GEN3/`, `M88_W11ALL/` |
| 5 | ET0 split (exact; `et0.py --chart`; Sec. 4). ET0 = e24 u e32 u main2A u main2B as solution sets on g s != 0. Every pivot's factors are asserted in code to lie in {g, s, e3_3 - 1/24, e3_3 - 1/32, P0}. | exact (construction; internally checked by the assertions; unrefereed) | `et0.py` |
| 6 | ET0 chart e3_3 = 1/24 on the whole plane h0 = 0: `[1]`. Workstation 87-94 s / 0.93 GB; cluster 47-73 s / 1.0 GB; both primes, identical F4 counts. | CLAIM (two primes, one writer) | `runs/f4_et0e24_plane_w_*.txt`, `rounds/R11/cluster_out/M88_ET0GEN/` |
| 7 | ET0 chart e3_3 = 1/32 on the whole plane h0 = 0: `[1]`. Workstation 187-198 s / 1.56 GB; cluster 96-144 s / 1.6 GB; both primes. | CLAIM (two primes, one writer) | `runs/f4_et0e32_plane_w_*.txt`, `M88_ET0GEN/` |
| 8 | ET0 chart main2B (P0 = g s + 4 s^2 + 4 e3_3 = 0) on the plane h0 = 0: `[1]` at 65521, 1763 s / 15.9 GB. | CLAIM (one prime) | `rounds/R11/cluster_out/M88_ET0P2/` |
| 9 | Positive controls (K64), `-l 2`, exact non-unit bases. The even core alone on the line s = 2 (2033 elements, 965 s, 8.0 GB). The even core with e3_3 = 1/24 on the plane (1859 elements, 751 s, 5.4 GB). The even core with e3_3 = 1/32 (2004 elements, 552 s, 7.0 GB). So the formulation sees points, and C0 meets e3_3 = 1/24 and 1/32: rows 6-7 are not trivial. | CLAIM (65521) | `rounds/R11/cluster_out/M88_ET0L/` |
| 10 | ET0 on lines of h0 = 0, weighted. Line s = 2: `[1]` in 94 s / 1.0 GB on the workstation (DRL: killed at 3 GB). Generic line (5 + 3t, 2 + 7t): full ET0 `[1]` 340 s / 3.4 GB, main chart `[1]` 58 min / 23.6 GB. | CLAIM (65521) | `runs/f4_et0_s2_w_65521.txt`, `M88_ET0L/` |
| 11 | The same generic line in DRL: no answer, OOM-killed at 190 GB after 10 h 52 (degree 10, 107k pairs, matrices 775k x 1.5 M). Weighted against DRL is at least 115x in time on one line. Unfinished, not a result. | measured | `M88_ET0L/ET0_65521_30476311.txt` |
| 12 | Thread scaling on T1's line. v3 (AMD EPYC 7352): 1-8 threads 3.6-9.4 s; 16 threads 51.2 s, with the update at 84 %; 16 threads PASSIVE 4.3 s. spr (Xeon 8562Y+): 2.2-5.2 s at every setting. The F4 computation was the same (8147 pairs, 22.1 M GM checks). | measured | `rounds/R11/cluster_out/M88_W11H3T/`, `runs/f4_w11h3l_65521_t*.txt` |

Build status:
- spr, znver4 and the workstation's build passed M91's suite.
- The 65519 runs of rows 2 and 4 ran master-v3. They count once M91's v3 suite run passes (`rules/CLUSTER.md`); the
  orchestrator tracks this.

## 3. The price (T1, T3; heuristic where said)

| Run (formulation) | Unknowns + parameters | Wall | CPU | Peak memory |
|---|---|---|---|---|
| line in the plane h0 = 3 (T1's core) | 5 + 1 | 3.8 s (spr, 16 thr) | | 0.22 GB |
| plane h0 = 3 (T1's core), `-m 300` | 5 + 2 | 334 s (spr) / 190 s (Gold 6338) | 2558 / 1304 s | 4.8-4.9 GB |
| the same, `-m 0` | 5 + 2 | 157 s (spr) | | 17.3 GB |
| the same, M104's x2 g4 (guard weight 4) | 5 + 2 | 139 s | 788-806 s | 2.7 GB |
| line from the three-parameter core | 5 + 1 | 2 s | | 0.09 GB |
| plane h0 = 3 from the three-parameter core | 5 + 2 | 98-124 s | | 3.4-3.5 GB |
| plane s0 = 2 (core60 on the plane) | 5 + 2 | 271 s (znver4) | | 5.0 GB |
| all three parameters, `-m 300`, 32 threads | 5 + 3 | 14.1 h (EPYC 9474F) / 27.6 h (Xeon 8580) | 104 / 186 core-h | 161 GiB |

- **Line to plane:** about 60x (three-parameter formulation) to 90x (T1's) in time and 20-40x in memory. (ii-a)'s
  chart-AN plane, with the same master and spr nodes: 580-700x and about 70x. So (i)'s plane h0 = 3 is about 80x
  cheaper in time and 38x in memory than (ii-a)'s. The plane cost holds in a second direction (s0 = 2: 271 s, 5.0 GB).
- **Plane to all three parameters (third direction):** about 410x in wall time (65521; 124 s to 50862 s, same
  build, 16 against 32 threads) and about 50x in memory (3.4 GB to 173 GB). The third parameter cost about what
  (ii-a)'s second one did, and 5x more than (i)'s second. My heuristic before the run, 8-65 h and 100-340 GB, bracketed
  the outcome (14-28 h, 173 GB).
- **The pair cap:** on the plane `-m 0` is 2.1x faster for 3.6x the memory. At 161 GiB with the cap, an uncapped
  three-parameter run would need about 600 GB (heuristic): the cap was right for 380 GB nodes.
- **The guard weight (M104, after these runs):** on the plane h0 = 3, x2 g4 took 806 CPU s / 2.7 GB against
  1611 / 4.4 for x1 g1 on one node. On the three-parameter core's line g4 was about 2x faster (M104). A rerun of row
  1 at W3 g4 would therefore likely cost less. It decides nothing new (Sec. 7).
- **A fourth parameter direction** (e.g. (AX_p): h^, g0, c0, p0, four parameters). (i) has no fourth parameter. If a
  fourth costs like the third (400x time, 50x memory), a direct run is about 230-460 days and about 9 TB:
  infeasible. Only formulation gains could change this: M104's guard weight (2-20x on planes), splits by
  linear-in-one-coordinate pivots (Sec. 4), or slicing one parameter into a few exceptional values plus a generic
  run. Heuristic. M100's count expects (AX_p) to be settled at stage 11, so stage 12 is not the issue there.
- **Stage 12 of (i):** not needed, since stage 11 decides. If ever needed:
  - on the h-line the stage-12 rows entered F4 at degree >= 15 and left its profile unchanged (M60);
  - the price is then dominated by the all-symbolic stage-12 export, which died at 3 GB on the workstation (M60) and
    is a cluster job of unknown size;
  - the F4 run would cost about what row 1 cost (heuristic, from the h-line).

## 4. T2: ET0 on h0 = 0 (fact 344bb284), state at the end of the lane

ET0 is M70's E_T at h = 0: the even core, N0 [w; v] = 0, and the guard z g s - 1, i.e. 24 equations in 23 unknowns.
`et0.py` rebuilds M70's inputs byte for byte (ET0 13ec0f87…, control 3475a514…).

**The split (row 5).** In the odd core composed with the h = 0 substitution:
- five of the nine kernel coordinates (columns o4_2, o5_3, o5_4, o6_3, o6_4 in rows 1, 3, 5, 8, 10) have pivots
  c g^a s^b (24 e3_3 - 1) or c g^a s^b (32 e3_3 - 1);
- e7_5 enters only linearly, in the Pp entries of the stage-9 rows 7-9;
- the C' columns have contents s^(1,1,0,2,2,3,3,4,4).

The charts:
- e24 and e32 substitute e3_3;
- main eliminates those five coordinates;
- main2 also divides the rows by the pivot factors;
- row 0 is untouched, and its w0 coefficient is c s P0, with P0 = g s + 4 s^2 + 4 e3_3. So main2 splits into main2A
  (P0 != 0: w0 eliminated, guard times P0) and main2B (P0 = 0: e3_3 = -(g s + 4 s^2)/4).

ET0 is empty iff e24, e32, main2A and main2B are all empty.

| Piece | 65521 | 65519 |
|---|---|---|
| e24 | `[1]` | `[1]` |
| e32 | `[1]` | `[1]` |
| main2B | `[1]` (1763 s, 15.9 GB) | not run |
| main2A | RUNNING: job 30478081, out/M88/ET0b_65521, tag et0m2A_plane_w; started 11-25 about 12:00 | not run |
| full ET0, weighted WP (another formulation of the same question) | RUNNING: 30476306, out/M88/ET0_65521, tag et0_plane_w | RUNNING: 30476308, out/M88/ET0_65519 |
| main chart (unsplit) | cancelled after 1 h 43 by the orchestrator (slowest on the line: 58 min / 24 GB) | cancelled |

How to read the pending answers (checkpointing driver; `python -m qslib.msolve answer <tag>.answer --mode g2`):
- **Full ET0 `[1]` at P.** No invariant stage-9 jet over (0, g, s) with g s != 0 has v in Pi, mod P. By
  dd5bb762 / 841e645a this is (AX)(i) at stage 10 on h0 = 0 mod P (CLAIM). At both primes it is the decisive claim
  for 344bb284. That claim needs the cluster-result check and a second engine: the writer is mine (et0.py on M70's
  chart), the jets are M40's engine.
- **main2A `[1]` at 65521.** With e24, e32, main2B: ET0 empty mod 65521 by the split; agreeing with the full ET0 there
  cross-checks the split's code.
- **If the full ET0 at 65519 does not close in three segments:** run main2B and main2A at 65519 (gen_et0.sh writes
  them; README ET0P2 with P = 65519).
- **A non-unit:** rerun with `-l 2`; a true non-unit = E_T points over h = 0 → M40's pointwise stage-10 test.

Meaning, with M95's reading (fact 36dd3176; `swarm/M95/PRIOR_ART.md` Sec. 2):
- the sheets of the stage-9 cover over C0 escape as h0 -> 0, and the jets on C0 are their limits;
- an empty ET0 says that none of these limit jets has v in Pi, so stage 10 excludes h0 = 0 without a closure argument;
- (i) at stage 11 on h0 g0 s0 != 0 (row 1) together with ET0 leaves only g0 = 0 open, and s0 = 0 is outside (i).

## 5. What failed, unfinished runs, open bookkeeping

- Unfinished at the workstation's 3 GB cap (not results), all moved to the cluster:
  - DRL on ET0's line s = 2;
  - the full ET0, the main chart and main2A on the generic line;
  - main2B on the plane;
  - the three controls (rows 9-10 have their cluster answers).
- Unfinished on the cluster: the DRL generic line of ET0 (row 11). Not resubmitted: its purpose (DRL against
  weighted) is served.
- Running: the T2 jobs of Sec. 4.
- **W11S2 at 65521 (job 30482555, submitted 11-25 11:58) has no OUT row.** Implied by row 1, so only a price entry
  is missing; the orchestrator should log its state.
- Not done:
  - the profile of the three-parameter runs: f4prof.py on `../out/M88/T3_<P>/w11all.log`, for the record; please
    copy it into `rounds/R11/cluster_out/M88_W11ALL/`;
  - M104's proposals, a W11ALL twin at W3 g4 and a z^2 twin of the ET0 plane. I declined both for this lane. The
    first decides nothing new, and is worth it only as a calibration of the guard weight at volume scale before a
    four-parameter run (Sec. 7). The second is argued against by ETL (the plain weighting was best on ET0's line).

## 6. Tools (this directory; every input written by `qslib.msolve.write_input`, linted, hash-checked)

- `cluster/gen.sh` (T1), `cluster/gen3.sh` (T3, all three parameters + calibrations + plane s0 = 2) and
  `cluster/gen_et0.sh` (T2: M70's Q-model with its canonical sha256 checked, h0 chart, all ET0 inputs): fail-closed
  generators, pipeline-tested from an empty directory (`runs/gen*_test_*.txt`).
- `et0.py`: ET0 / control on the plane h = 0 or a line, weighted, the charts e24, e32, main, main2, main2A, main2B,
  `--wscale` (w_j -> w_j / s^a_j).
- `gate_inputs.sh`: all T2 inputs.
- `wsearch88.py`: covering-weight hill climb for 20+ unknowns, where M60's brute force is too large. `grading.py`:
  the gradings of a system; ET0 has none.
- `cluster/f4prof.py`: compresses an msolve -v 2 log, DMTCP segments included, into a small F4 profile.
- `cluster/threads.sh`: thread and wait-policy scaling of one input.
- `run88.py`: the workstation runner; writes `runs/results88.jsonl` and `runs/f4_<tag>.txt`.

## 7. What this says about the structure (graded)

- **(exact) msolve's DRL is the wrong order for (i), and a covering weighted order is the right one.** This holds on
  lines (M60), planes (T1, s0 = 2) and the whole parameter space (T3):
  - DRL's top forms contain no unknown (three-parameter core) or only nr2 and the parameters (planes);
  - the covering vectors are close to "physical" level weights: (3,2,4,3,5) here; on ET0 about 2k - 5 by jet level k;
  - (heuristic) with them the F4 degree stays below about 20-25 and (i) becomes an ordinary F4 problem of a day.
- **(measured) Each new parameter direction multiplies the cost: x60-90 for the second, x400 for the third.** Memory:
  x20-40, then x50. Two systems are not a law. The jump at the third suggests that the generic stratum of the full
  space is genuinely larger, not that a plane is special.
- **(exact, ET0) The odd core at h = 0 has a staircase with pivots linear in the single jet coordinate e3_3.**
  - That is why ET0 splits into small charts where e3_3 is fixed or tied to (g, s): those close in minutes.
  - The generic chart (e3_3 free) carries the cost.
  - The pivot rows are odd rows of stages 7-9.
- **(measured) Systems with points cost more than the inconsistent ones near them.** The controls with finitely many
  points took 9-16 min and 5-8 GB, where the matching `[1]` charts took 1-2 min and 1-1.6 GB. K64's positive controls
  are expensive by nature.
- **(measured) Implementation effects of order 10x appear only at scale.** Two of them: the OpenMP wait policy on
  AMD nodes, and the guard weight (M104). A calibration line on the target node type is cheap insurance.

## 8. New ideas and unexplained observations (for the round's IDEAS.md)

- **Idea: Route D for the other three-parameter finite statements.** (AX0)(i) (ea4faafd; (h, s, g_1), stage 10) is
  the candidate. First test: the same pipeline (M60-style monomial-pivot core, a covering weighted order,
  master + PASSIVE + DMTCP, a guard weight calibrated on lines, M104's cal104.py) on one line and one plane, then
  the volume.
- **Idea: lift Route D's mod-p UNIT on h0 g0 s0 != 0 towards characteristic 0 (I67).**
  - The unit is now known on the whole parameter space mod two primes;
  - a Nakayama-type step (K84, cec55bc5, 2e47fe33) needs p-torsion-freeness of the cokernel. Lines are cheap, so a
    census of primes on random lines gives evidence first;
  - exactness of (i) at stage 11 off the guards would then be within reach, but only with that step.
- **Idea: the g0 = 0 plane of (i)** (the last guard plane inside (i) besides h0 = 0).
  - It needs its own core, since M60's pivots contain g0: `core60.py` on (t, 0, u), from the all-symbolic export.
  - Expected minutes, like T1.
  - Then the line h0 = g0 = 0 against ET0 (T2).
- **Unexplained:** the cost factor of the third parameter direction (x400) against the second (x60-90) on the same
  core.
- **Unexplained:** why the e3_3-pivots are exactly 24 e3_3 - 1 and 32 e3_3 - 1 (and 280 e3_3 - 11 in row 6).
- **Unexplained:** the 16-thread update pathology occurs on AMD EPYC 7352 nodes only (Xeon fine, AMD fine at 8
  threads), and PASSIVE removes it.

## 9. Next steps

1. **T2's pending answers** (Sec. 4): the full ET0 (30476306/08) and main2A (30478081).
   - Reading each takes minutes once they end (expected within one or two 48 h segments).
   - If the full ET0 at 65519 is still open after three segments: main2B and main2A at 65519 (README ET0P2, P = 65519;
     main2B about 30 min / 16 GB; main2A unknown).
   - A second engine for e24 / e32 (and for the decisive pieces): Singular or Groebner.jl on the e24 chart (14.6k
     terms, 22 unknowns), first on a line, then the plane. Hours to a day locally or on the cluster.
2. **The cluster-result check of row 1** (both primes) and of T1 (97c10cc1's second solver). The inputs are
   regenerated by `gen3.sh` / `gen.sh` byte-identically; the logs and binaries are on the cluster.
3. **g0 = 0** (Sec. 8): one generator change (`gen3.sh`-like, the plane (t, 0, u)) and a plane run of minutes at
   both primes.
4. **Calibrating the guard weight at volume scale** (M104's W11ALL twin at W3 g4). Only if a four-parameter Route D
   run ((AX_p)) is planned: about 100-200 core-h, 32 cores, 160-380 GB, one day.
