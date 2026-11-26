Last updated 2026-11-26 16:48 by lane M104 (Claude Opus 5.5)

# M104 result: weights for plane-sized weighted F4 runs (R11 U32, I75)

Status at hand-back: P1, P2, P3 (g4) and ETL answered; P3's g8 twin and Q2L running (Sec. 3, 6).

Evidence words as in `rules/COMMON.md`. Every `[1]` here is a CLAIM mod p that duplicates a statement already decided
in another weighting (Kummer substitution, fact 7ec0b7a5; `-l 44` at a prime in (2^15, 2^16)): calibration, not a new
fact. Costs are single runs unless a repeat is named; on the workstation CPU times are the steadier number (wall
times are noisy), on the cluster the comparisons inside one job are on one node.

Notation: "xk" or "scale k" = the unknowns' weights of the input times k (parameters weight 1); "gk" = the
Rabinowitsch (guard) variables substituted by their k-th powers ("g = inf": the guard rows dropped, a diagnostic);
lambda* = the row statistic of `PRIOR_ART.md` item 3 (`prof104.py`, `cal104.py`).

## 0. Summary

1. **The guard weight is the knob that carries to planes.** On (i)'s plane h0 = 3 (P1, both primes, one node per
   prime) x2 g4 closed in 806 CPU s / 2.7 GB against 6464 / 12.9 at x2 g1 (8x, 4.8x) and 1611 / 4.4 at the
   weighting used so far, x1 g1 (2.0x, 1.6x); x1 g4 904 / 3.1. On Z_0's plane (P2, 65521) x2 g2 closed in 2198 s /
   35225 CPU s / 47.0 GiB against Z0W's x2 g1 6932 s / 84253 / 122.5 GiB (3.2x wall, 2.4x CPU, 2.6x memory; the
   largest matrix 3.3x smaller at the same closing degree 25). **On (ii-a)'s chart-AN plane (P3, 65521) x2 g4 closed
   in 1272 s / 8522 CPU s / 11.8 GiB against MPLANE's x2 g1 7 h 25 / 174419 CPU s / 184 GB: about 20x in time and
   15x in memory** (other nodes; far beyond the 1.6x spread). The g8 twin: PENDING. Three planes of three; the plane
   gains were 2-20x in CPU where the lines said 1.3-4.6x.
2. **On lines, the best guard weight was 1-2 times the median unknown weight on four of five systems** (Z_0: 2 = 1x;
   (i): 4-8 = 1-2x; W11ALL's core: 4, about 1.3x; (ii-a)'s chart AN: 8 = 2x, the heaviest tried), with CPU gains of
   1.3-4.6x and memory gains of 2-6x against g1; **on ET0 g1 was best** on both lines (s = 2: g2 1.15x, g4 1.45x,
   g8 1.3x slower; the generic line, ETL on the cluster: g2 1.1x, g4 1.7x slower). The cost is not convex in g
   ((ii-a): g2 worse than g1 and g4) and too heavy loses (Z_0: g8 unfinished where g2 took 99 s; dropping the guard
   rows altogether is worse everywhere it was tried).
3. **lambda* is a fair scale rule on lines, not on planes at guard weight 1.** It picked the best line scale or a tie
   on four systems and on ET0's line s = 2, and missed by 1.25x on ET0's generic line (WP 1569 against x2 1964 CPU s;
   lambda* = 2) (new here: (ii-a)'s chart AN, lambda* = 2 at (2,4,1,1,2), x2 390 against 872 CPU s and 2.5
   against 5.4 GB; W11ALL's core, lambda* = 1 at W3, W3 10 against 19 s at x2). But on (i)'s plane, where the line had
   x1 and x2 tied, x2 g1 was 4x slower than x1 g1 and used 2.9x the memory; with the guard at g4 the two scales were
   within 12 % (x2 g4 ahead). The scale and the guard weight interact; the guard weight must be chosen with the scale.
4. **A calibration tool**, `cal104.py`: given an input (line or plane), its parameters and guard variables (and lines
   to restrict a plane to), it prints lambda*, writes the variants, runs scales {1, ceil(lambda*)} at g1, then guard
   weights 1, 2, 4, 8 (doubled while the heaviest is best) at the best scale(s), prints the table and a pick, and
   writes the plane at the pick. Tested on the lines of the five systems (Sec. 1.3) and on restrictions of the
   planes of (i), Z_0 and (ii-a).
5. **The rule (Sec. 2)**: weight the guard; calibrate it with the scale on one or two generic lines in the plane's mode
   (minutes); send the plane at the pick, with the previous weighting as a twin when the plane matters.

## 1. Results

### 1.1 Plane A/B runs (cluster)

| run | system, input | weightings | answer | wall s / CPU s / peak GB | evidence |
|---|---|---|---|---|---|
| P1 65521 (node2008) | (i) stage 11, plane h0 = 3 (W11H3's input 83fe8365, x1 = (2,1,3,2,5)), `-G g2 -l 44 -m 300`, 16 threads | x1 / x1 g4 / x2 / x2 g2 / x2 g4 | all `[1]` | 242 / 1611 / 4.4; 136 / 904 / 3.1; 882 / 6464 / 12.9; 309 / 2003 / 5.5; **144 / 806 / 2.7** | CLAIM `[1]`; costs measured, same node |
| P1 65519 (node2010) | the same at 65519 (f85dbd2e) | the same | all `[1]` | 203 / 1385 / 4.4; 117 / 775 / 3.1; 729 / 5443 / 12.9; 292 / 1906 / 5.5; **139 / 788 / 2.7** | the repeat: the same ranking |
| P2 65521 (node4702, EPYC 9475F) | Z_0's plane (M97: core + F1..F4, guards hh ss and kappa_6), x2 g2 (366b7bb9), `-g 1 -l 44 -m 2000`, 32 threads; against Z0W's x2 g1 (2644417c; node5900-c1, Xeon, master-spr) | x2 g2 | `[1]` | **2198 / 35225 / 47.0 GiB** against 6932 / 84253 / 122.5 GiB: 3.2x wall, 2.4x CPU, 2.6x memory | CLAIM `[1]` (a second formulation of M97's Z_0 mod 65521); costs measured, two node types (CPU factor approximate, beyond the 1.6x spread) |
| P3 g4 65521 (node4004, EPYC 9135, master-znver4; a first segment on node5204 was preempted after about 9 min and restarted from scratch) | (ii-a)'s chart-AN plane (M52/M61, stage 10, guard zt nr2 h0 g0 (8h0 + g0) L'), x2 g4 (795a9829), `-g 2 -l 44 -m 300`, 16 threads; against MPLANE's x2 g1 (8b94098f; node5203, master, the same flags) | x2 g4 | `[1]` | **1272 / 8522 / 11.8 GiB** against 26511 (7 h 25) / 174419 / 184 GB: 21x wall, 20x CPU, 15x memory | CLAIM `[1]` (a second formulation of the chart-AN plane mod 65521); costs measured, other nodes |
| P3 g8 65521 | the same, x2 g8 (9492698d) | x2 g8 | PENDING | | |

Files: `rounds/R11/JOBS.md` (OUT rows 11-26 15:47 P1, 15:58 P2, 16:35 P3 g4), `rounds/R11/cluster_out/M104_P1/`,
`M104_P2/`, `M104_P3/` (slurm logs and F4 profiles); the requests and generators `cluster/README.md`, `cluster/p1_gen.sh`, `cluster/p2_gen.sh`,
`cluster/p3_gen.sh` (each tested on the workstation, Sec. 1.4).

F4 profiles of P2 against Z0W (`rounds/R11/cluster_out/M104_P2/z0g.f4prof.txt`, `z0w_x2g1.f4prof.txt`): the same
closing degree 25; the largest matrix 0.86M x 0.97M against 2.85M x 3.02M (3.3x fewer rows); new elements 68.3k
against 92.7k, zero reductions 162k against 201k; F4 rounds 545 against 504.

F4 profiles of P3 g4 against MPLANE (`rounds/R11/cluster_out/M104_P3/an_g4.f4prof.txt`,
`mplane_65521_x2g1.f4prof.txt`; the g4 profile's totals also contain the preempted first segment's rounds): largest
matrix 81k x 205k at degree 34 against 542k x 594k at degree 32; new elements 88.8k (both segments) against 228k,
zero reductions 58k against 174k.

F4 profiles of P1 (65521): closing degree 19 / 21 / 30 / 31 / 32 and new basis elements 38.1k / 26.8k / 68.8k /
41.1k / 25.9k for x1 / x1 g4 / x2 / x2 g2 / x2 g4: the guard weight cuts the elements F4 produces (at x2 by 2.7x),
the scale raises the closing degree by about 12 per unit of scale, the guard weight by 1-2.

### 1.2 Lines (workstation, msolve master, 4 threads, `-g 1 -l 44`, 65521)

CPU s / peak GB; "unf." = stopped at the memory cap or at 3x the best wall time (unfinished, never a ranking against
a finished run). Rows marked PA are the prior-art check's runs (`runs/results104.jsonl`); the others are `cal104.py`
runs (`runs/cal_*.txt`, JSON in `scratch/cal/<tag>/`).

| system, line, mode | lambda* | scale at g1 | guard weight at the best scale | no guard | best |
|---|---|---|---|---|---|
| Z_0, h = 3 (PA, `-m 0`) | 2 | x1 126 / 0.96, **x2 84 / 1.40** | x2: g1 84, **g2 29 / 0.70**, g4 53 / 0.46, g8 91 / 0.49 | | x2 g2 (2.9x) |
| Z_0, h = 1234 + 567 s (`-m 2000`) | 2 | x1, x2 unf. at 3.5 GB | x2: **g2 99 / 1.38**, g4 137 / 1.00, g8 unf. (276 s) | non-unit, 141 / 0.97 (deg 33) | x2 g2 |
| (i), h0 = 3, M88's line (`-m 300`; first defaults) | 2 | x1 23 / 0.21, x2 23 (tie) | x1: g2 13, **g4 12 / 0.14**; (PA, `-m 0`: x2 g4 8 / 0.07) | non-unit, 9 / 0.12 | g4 (1.9-2.9x) |
| (i), the same line, final defaults (a second session; CPU about 1.6x higher throughout) | 2 | x1 38, x2 37 (tie) | x1: g2 21, g4 20, g8 11, g16 14; x2: g2 20, g4 13, **g8 9 / 0.11**, g16 11 | non-unit, 20 (deg 42) | x2 g8 (4.2x) |
| (i), the plane W11H3 restricted to two random lines (`-m 300`) | 2 | x1 23, x2 23 per line (tie) | x1: g2 13, g4 11.5, g8 7, g16 8; x2: g2 11, g4 8, **g8 5 / 0.18**, g16 5 (per line) | | x2 g8 (4.6x) |
| W11ALL's core, its line (W3, `-m 300`) | 1 | **W3 10**, x2 19 | W3: g2 7, **g4 5 / 0.12**, g8 8 | non-unit, 15 (deg 34) | W3 g4 (2x) |
| Z_0's DRL plane restricted to two random lines (`-m 2000`) | 2 | x1, x2 unf. at 3.5 GB | x2: **g2 99 / 1.39**, g4 138 / 1.00, g8 unf. (per line) | | x2 g2 (P2's choice) |
| (ii-a) chart AN, l1 (`-m 300`) | 2 | x1 872 / 5.36, **x2 390 / 2.46** | x2: g2 542 / 1.46, g4 305 / 0.86 | | x2 g4 (1.3x CPU, 2.9x memory vs x2 g1; 2.9x, 6.2x vs x1 g1) |
| (ii-a) chart AN, l2 (plane restricted, `-m 300`) | 2 | x2 393 / 2.46 | x2: g2 544 / 1.46, g4 304 / 0.86, **g8 246 / 0.42** | unf. at 288 s (828 CPU s, deg 59, 4.15 GB) | x2 g8 (1.6x CPU, 5.9x memory vs x2 g1; 3.5x, 13x vs x1 g1) |
| ET0, s = 2 (WL, `-m 300`) | 2 | WL 563 / 1.00, x2 505 / 1.03 (tie) | WL: **g1 563**, g2 650 / 1.12, g4 819 / 1.27, g8 732 / 1.27; x2: g2 unf. (504 s), g4 674 / 1.00, g8 unf. | x2: unf. at 504 s (1294 CPU s) | x2 g1 (505; 1.1x against WL g1) |
| ET0, (5 + 3t, 2 + 7t) (WP; cluster ETL, 16 threads, `-G g2 -m 300`, `--grid`) | 2 | **WP 1569 / 3.21** (265 s wall), x2 1964 / 3.27 | WP: g2 1719 / 3.24, g4 2625 / 4.10; x2: g2 2766 / 3.02, g4 2860 / 2.46, g8 unf. (795 s) | | WP g1 (lambda* wrong by 1.25x; the guard weight 1.1-1.7x worse) |

Repeats: (ii-a) l1 and l2 gave the same F4 profiles and CPU within 1 % (generic lines give identical profiles, M61);
ET0 s = 2 WL g1 563 against the prior art's 568, g4 819 against 800; Z_0's generic line as in the prior art.

### 1.3 The tool (deliverable 3)

`swarm/M104/cal104.py` (usage in its docstring), with `prof104.py` (row profiles, `--rekummer`), `calsum.py` (one
table from the JSON lines), `wsearch104.py` (a covering weight vector for any input, M88's search made generic; for
inputs with no weights yet) and `tooltest.sh` (the tests below). What it does: reads each unknown's current weight
off the input (the gcd of its exponents), computes lambda* and prints the equations that set it and the guard rows'
shape; restricts a plane input to given or random lines (refusing a line on which an equation becomes a non-zero
constant); writes the Kummer variants; runs them through `qslib.msolve.run_msolve` with a slack time limit (3x the
best wall time so far); prints the table and the pick (least CPU summed over the lines among the variants finished on
every line); `--write pick` writes the plane at the pick; `--noguard` adds the diagnostic with the guard rows dropped.

Tests (all 65521, `runs/cal_*.txt`): the variants of M61's l1 input are byte-identical to M61's x1 and x2 inputs
(2f975d23, da614562); the restricted (ii-a) plane on l2 reproduces M61's l1 F4 profile; on (i), W11ALL's core, Z_0,
(ii-a) and ET0 it reproduces the earlier rankings and the prior art's numbers within a few %; the planes of (i) and
Z_0 restricted to random lines (`ip`, `z0p`) give the same profiles on both lines and the same picks as the lines
generated directly (generic lines give identical F4 profiles); ETL ran it on the cluster (16 threads, `--grid`)
without change. Its picks against the plane runs: (i) x2 g8 on lines, x2 g4 the best of the five plane variants run
(g8 not run on the plane); Z_0 x2 g2 = P2; (ii-a) x2 g8 on lines, x2 g4 on the plane 20x (g8 PENDING); ET0 WP g1.

### 1.4 Inputs and hashes

P1: `cluster/p1_gen.sh` (M88's gen.sh, then `prof104.py --rekummer`; the four variants' sha256 at both primes in the
script; test `runs/p1_gen_test_65521.txt`). P2: `cluster/p2_gen.sh` (source 2644417c, output
366b7bb9; tested locally, rc 0). P3: `cluster/p3_gen.sh` (x2 plane 8b94098f = M61/MPLANE's input; x2 g4 795a9829,
x2 g8 9492698d; test `runs/p3_gen_test_65521.txt`). ETL: `cluster/etl.sh` (input 04445ffc = M88/ET0L's). Q2L:
`cluster/q2l.sh` (Q2PLANE's input rebuilt, 591c2339; dry test `runs/q2l_dry_test.txt`).

### 1.5 Application: M77's Q2PLANE (deliverable 5; started, not finished)

Q2PLANE (the second-order system, (h0, g0) symbolic, 48 unknowns, 111 equations, guard tg; DRL) has run since 23 Nov
and was killed at 380G in degree 9 after 14 h (65519; continuing at 740G). Its input has lambda* = 3 at DRL and **no
covering weight vector**: `wsearch104.py` (weights 1..6, 6 starts) leaves at best 32 of 48 unknowns outside every
weighted top form (`runs/wsearch_q2plane.txt`), as E_T's forms did (K63). So the candidates are uniform scales and
the guard weight. Request Q2L (running, job 30628081, submitted 11-26 16:29): `cal104.py` on Q2PLANE's input
restricted to M77's line h0 = 1 and a random generic line, scales 1-3 x guard tg 1-8+, Q2PLANE's flags. If a variant
closes the generic line, the next step is a weighted Q2PLANE request at the pick (`cal104.py --write`); if nothing
closes in 3000 s / 150 GB, the DRL plane run stays the only route.

## 2. The rule: proposed rewrite of K70

For the referee (who edits `knowledge/`): a full replacement of K70's text in `knowledge/methods.md`; the bullets on
(AX)(i) lines, solve mode and controls are K70's own, kept.

> ### K70. Weighted F4 by Kummer substitution: weight the guard variables too; calibrate on lines, send the plane at the pick
> - Lesson: msolve has only DRL. Substituting x -> y^w for any variable (unknowns, Rabinowitsch guard variables,
>   parameters) gives F4 in a weighted order, and `[1]` is unchanged: K[y] is free over K[x], so J ∩ K[x] = I (a
>   zero pulls back over the closure; fact 7ec0b7a5). Three choices: a covering vector for the unknowns, its scale
>   against the parameters, and the weight of the guard variables.
>   - Covering vector: every unknown in some weighted top form, least maximal weighted degree
>     (`swarm/M60/wsearch60.py`; `swarm/M104/wsearch104.py` for any msolve input). On (AX)(i) it turned DRL failures at
>     3 GB into `[1]` in 5-70 s at about 0.2 GB on every line tried, at stages 10-11 (M60's, CORE10, M50's cores).
>   - **The guard weight g** (each Rabinowitsch variable -> its g-th power) is the knob that carried to planes. Plane
>     A/B runs (M104): (i)'s plane h0 = 3 at stage 11 (16 threads, both primes, one node per prime): x2 g4 806 CPU s /
>     2.7 GB against x2 g1 6464 / 12.9 and the earlier x1 g1 1611 / 4.4; Z_0's plane at 65521 (32 threads): x2 g2
>     2198 s / 35225 CPU s / 47 GiB against x2 g1 6932 s / 84253 / 122.5 GiB; (ii-a)'s chart-AN plane at 65521 (16
>     threads): x2 g4 1272 s / 8522 CPU s / 11.8 GiB against x2 g1 7 h 25 / 174419 / 184 GB (20x, 15x).
>     On generic lines the best g was 1-2 times the median unknown weight on four of five systems (Z_0 2, (i) 4-8,
>     W11ALL's core 4, (ii-a)'s chart AN >= 8), 1.3-4.6x less CPU and 2-6x less memory than g = 1; on ET0 (E_T on
>     h0 = 0) g = 1 was best (line s = 2: g = 2, 4, 8 1.15-1.45x slower; the generic line: g = 2, 4 1.1x, 1.7x slower). The cost is not convex
>     in g ((ii-a): g = 2 worse than 1 and 4; ET0: 8 better than 4), too heavy loses (Z_0: g = 8 unfinished where 2
>     took 99 s), and dropping the guard rows is worse than any weight tried. No row statistic predicts g: measure it.
>   - **The scale** k (the unknowns' weights times k, parameters weight 1): a U-shape with a sharp bad side (k < 1 or a
>     parameter weight > 1: unfinished or 10x slower); beyond the optimum the closing degree grows about linearly in
>     k while zero reductions stay flat. The row statistic lambda* (`swarm/M104/cal104.py`; the least scale at which
>     every equation's top form contains its highest-unknown-degree terms, maximised over the equations) picked the
>     best line scale or a tie on four systems ((ii-a)'s chart AN: lambda* = 2 at (2,4,1,1,2), x2 2.2x faster;
>     W11ALL's core: lambda* = 1, its covering vector W3 best) and missed by 1.25x on ET0's generic line (lambda* = 2;
>     the covering vector itself best). But a line's scale does not carry to a plane at g = 1:
>     on (i)'s plane x2 g1 was 4x slower than x1 g1 where the line had them tied; at g = 4 the two scales were within
>     12 %. Choose k and g together.
>   - **Calibration** (minutes; `cal104.py IN --par P1[,P2] --guard Z[,Z2] [--line random --line random] --pairs <the
>     plane's -m> --write pick`): lambda*; the scales 1 and ceil(lambda*) at g = 1; then g = 1, 2, 4, 8 (doubled while
>     the heaviest is best) at every scale within 15 % of the best; a table and a pick (least CPU summed over the
>     lines among the variants finished on all), and the plane written at the pick. Calibrate on generic lines (a
>     coordinate line can be far easier: Z_0's h = 3) and in the plane's msolve mode (K60). Send the plane at the pick;
>     when the plane decides something, send the previous weighting as a twin.
>   - A line predicts the direction, not the size: guard weight on (i) 1.9-4.6x on lines, 2.0x on the plane (CPU);
>     Z_0 2.9x and 2.4x; (ii-a) 1.3x (memory 2.9x) on lines, 20x (memory 15x) on the plane; DRL against x2 on Z_0:
>     1.8x on the line, dying at 128 GB against finishing on the plane (M97).
>   - On the cluster weighting decided planes that DRL had not: (ii-a)'s chart AN (K18; 23-37 h, 111 GB with 0.11.0;
>     6-7 h, 183-185 GB with master at x2 g1; 21 min, 12 GB at x2 g4) and the (AX0) stage-9 plane Z_0 (M97: about 2 h and 125 GiB at x2 g1; M104: 37
>     min and 47 GiB at x2 g2; the DRL forms were killed at 128 GB in degree 18). For a plane that must give `[1]`,
>     submit the weighted form with or before the DRL one.
>   - Solve mode (the points themselves) is not helped: the point count is multiplied by prod w_j over all
>     substituted variables, so a zero-dimensional second route through a weighted form grows FGLM; M97's DRL
>     solve-mode route died at 128 GB.
>   - Controls: vdim is multiplied by exactly prod w_j. Use the vdim identity at a point (CORE10 on (1, -2, t):
>     12048 = 2 x 6024; (ii-a)'s chart AN at (3, 5): 338 x 16, x 20; M97's single zero of F3 on h = 11 mod 101: 1 and
>     32), and a planted finite set on a line where one exists: M52's chart B of the stage-9 rows on g0 = 6 gave
>     1124 x prod w exactly for prod w = 1-8, in 7-64 s.
> - Scope: msolve 0.11 and master, 65521/65519. Planes: (ii-a)'s chart AN at x2 g1 (M61/IIA10W, M84/MPLANE) and
>   x2 g4 (M104/P3, 65521; g8 PENDING); Z_0 at x2 g1 (M97/Z0W) and x2 g2 (M104/P2, 65521 only); (i)'s plane h0 = 3 at stage 11 in
>   five weightings at both primes (M104/P1). Lines: Z_0 (h = 3 and a generic line), (i) at stage 11 (h0 = 3 line),
>   W11ALL's core (its line), (ii-a)'s chart AN (l1, l2), ET0 (s = 2 and a generic line, the latter at 16 threads), single
>   runs on 4 threads. Not tried: Singular `std` in `wp`; a weighted parameter in a plane (lines: always worse); planes with
>   three parameters (W11ALL ran at W3 g1).
> - Evidence: soundness exact (algebra; ACCEPTED, re-derived by the referees of M61 and M97); runs CLAIM mod p; costs
>   measured (single runs; P1 repeated at the second prime with the same ranking). Source: `swarm/M60/result.md`,
>   `REVIEW.md`; `swarm/M61/result.md`, `REVIEW.md` (verdicts 3, 4, 9); `swarm/M97/result.md`, `REVIEW.md`;
>   `swarm/M104/result.md`, `PRIOR_ART.md`; `rounds/R10/JOBS.md`, `rounds/R11/JOBS.md` (M61/IIA10W, M84/MPLANE,
>   M97/Z0W, M104/P1, P2, P3, ETL).
> - Reopen if: a plane where the line-calibrated guard weight loses against g = 1; a row or profile statistic that
>   predicts g (ET0 is the case to explain); a formulation removes the second parameter's cost (K65/K67).

## 3. What failed, what is unfinished

- lambda* as a scale rule for planes at guard weight 1: wrong on (i)'s plane by 4x (Sec. 0 item 3; one plane, two
  primes). On lines it missed once, by 1.25x (ET0's generic line, where the covering vector WP itself was best).
- The median-unknown-weight rule for the guard weight: right on Z_0, within 1.1x on (i) and W11ALL's core, half the
  best on (ii-a) (g4 304 against g8 246), wrong on ET0. Kept only as the centre of the calibration grid.
- No row statistic predicts the guard weight; the guard rows' shapes (parameter-only on (i), ET0 and Z_0's zg0;
  with unknowns on (ii-a) and Z_0's zg1) do not separate ET0 from the others.
- Unfinished (cluster, running at hand-back): P3's g8 twin (30625352; the g4 run answered) and Q2L (30628081).

## 4. What this says about the structure

Graded heuristic throughout; these are readings of F4 profiles, not statements about the ideals.

1. **Where the guard weight helps, the guard variables carry much of F4's work at g = 1.** On every system where it
   helped, it cut the elements F4 produces and the largest matrix at a closing degree that moved by 0-2: (i)'s plane
   68.8k -> 25.9k new elements at x2 (g1 -> g4), largest matrix 56.7k x 115.7k -> 25.1k x 60.5k; Z_0's plane
   92.7k -> 68.3k new, 2.85M -> 0.86M rows; (ii-a)'s line 18.9k -> 12.4k new (g1 -> g4), 65.9k -> 22.8k rows. With
   g = 1 the guard variables are, with the parameters, the only weight-1 variables, so F4 meets the multiples of the
   guard rows by guard powers at the lowest degrees, in large numbers; a heavier guard spreads them over more,
   smaller rounds (the rounds grow 2-10x; the matrices shrink). The descent at the end (thousands of single-element
   rounds) is where (ii-a)'s weighted runs spend their extra rounds, cheaply, because the pending pair list is short
   there (about 1k pairs).
2. **ET0 is the system where the guard does not carry the work.** On its s = 2 line the elements produced (16.4k)
   and the pending pair list (75k) were the same at g = 1 and g = 2; the work is the guard-free part, and a heavier
   guard only moves the closing degree up by one (13 -> 14) and makes the final rounds crawl against a long pair list.
   ET0 also differs in having light unknowns already (e3_1, e3_2, e3_3 of weight 1 in its covering vector) and 20
   unknowns. Which of these matters is not settled (Sec. 5).
3. **The scale and the guard weight interact; the scale's cost grows with the number of light variables.** On (i)'s
   line x1 and x2 tied at g = 1; on the plane (one more weight-1 variable) x2 g1 was 4x slower and 2.9x larger, but
   at g = 4 x1 and x2 were within 12 %. lambda*, a statistic of the rows without guards, cannot see this; it is a good
   scale rule on lines and, with the guard weighted, it was not wrong on (i)'s plane either.
4. **Lines are guides with the right sign, not with the right size.** In all three plane A/B runs the line's sign
   held. The size did not transfer either way: (i) 2.0x on the plane against 1.9-4.6x on lines (CPU), Z_0 2.4x against
   2.9x, (ii-a) 20x (memory 15x) against 1.3x (memory 2.9x). The plane with the hardest g1 run gained most: (ii-a)'s
   x2 g1 plane (MPLANE) spent 5.5 of its 7.4 h in degrees 24-29 producing about 150k new elements, every selected
   pair a new element and no zero reductions, against a pending pair list of 115k-196k; at g4 that phase is gone
   (88.8k new elements in all, the pair list at most 57k; `rounds/R11/cluster_out/M104_P3/`). A reading
   (heuristic): at g = 1 the plane's two parameters and the guard are three weight-1 variables, the line's one parameter and the guard two, so the
   guard multiples are a larger share of a plane's work than of a line's.

## 5. New ideas and unexplained observations

Ideas:
- **Weight the guard variables in every plane request from now on, by the tool's pick** (the orchestrator's and the
  lanes' generators: M88's `gen*.sh`, M61's `gen.sh`, M97's `gen_z0.py` take a Kummer string that can include the
  guard; `prof104.py --rekummer` re-weights any input). Candidates now: M77's Q2PLANE (unweighted since 23 Nov;
  Q2L), the pressure planes to come, and above all **the runs that K18 and K63 call the wall**: three-parameter runs
  (W11ALL: 14 h 08 / 161 GiB at W3 g1, its core line 2x at W3 g4; Route D for (ii-a), priced at 200 days / 600 GB
  from DRL factors in R10, now that its plane went from 7 h 25 / 184 GB to 21 min / 12 GB) and the (AX)(i) planes at
  stage 10 (never tried weighted). A weighted-guard W11ALL twin is the cheapest test of the three-parameter case.
- ET0's plane (M88's et0_plane_w at WP g1, running since 25 Nov): its lines say g = 1, but lines missed the plane's
  size by 15x on (ii-a); a z^2 twin of the plane is a cheap test of the one exception (M88's question; for the
  orchestrator).
- A cheap discriminator for the guard (to test): the g = 1 and g = 2 line runs' counts of new elements and pending
  pairs; where they fall with g (Z_0, (i), (ii-a)) go heavier; where they do not move (ET0), keep g = 1.
- A joint 2-D calibration (scale x guard) on lines (`cal104.py --grid`) where the scales tie at g = 1: the tool's
  first version took only the best scale on to the guard stage and so went to x1 on (i)'s line tie; the final one
  runs the guard stage at every scale within 15 % and picked x2 g8 there.
- The same knob for any Rabinowitsch-type auxiliary variable (saturation variables of other formulations, M72's
  certificate supports, where a heavy guard shrank supports 5-20x).

Unexplained:
- Why ET0's guard does not carry work; why the guard-weight curve is not convex ((ii-a): g = 2 worse than 1 and 4,
  6130 rounds against 545; ET0: g = 8 better than 4).
- Why x2 g1 loses 4x on (i)'s plane while the line ties them, and why the loss disappears at g = 4.
- (ii-a)'s closing descent has exactly 3996 single-element rounds at g = 2 and 4 on both lines, the number of points
  M61 found for V9 cap {c15 = 0} over l1 (M61 `result.md` Sec. 1 item 11): the last phase of F4 seems to walk through
  that zero-dimensional set (not checked).

## 6. Next steps

1. P3's g8 twin (30625352, running): whether g8, the lines' pick, also beats g4 on (ii-a)'s plane; it changes only
   the K70 scope line (Sec. 2), not the rule. Waiting only.
2. Q2L (30628081, running; Sec. 1.5): if a weighted variant closes Q2's generic line, write a weighted Q2PLANE
   request at the pick (an hour of work; then the cluster). A fresh short lane or this one resumed can do it.
3. **The runs K18 and K63 call the wall, with the guard weighted** (Sec. 5, first idea): a W11ALL twin at W3 g4 (its
   line 2x; 65521; the old run took 14 h 08 / 161 GiB), then Route D for (ii-a) (three parameters) and an (AX)(i)
   plane at stage 10, each calibrated with `cal104.py` on two lines first (minutes) and sent at the pick. The
   orchestrator's call; this is where the 20x on (ii-a)'s plane matters most.
4. Promotion of `cal104.py` (with `prof104.py`'s profile and `--rekummer`, `wsearch104.py`) into `qslib` is the
   orchestrator's decision; a day of work with tests (the line restriction, the Kummer variants against known
   hashes, the slack logic with a stub msolve).
5. The side question (why ET0) is open; a cheap next look: msolve `-v 3` (if it names the new elements' leading
   monomials) on ET0's s = 2 line and (i)'s line at g = 1, 2: count the new elements divisible by the guard
   variable (minutes, workstation).
