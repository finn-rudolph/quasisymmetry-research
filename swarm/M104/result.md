Last updated 2026-11-26 15:57 by lane M104 (Claude Opus 5.5)

# M104 result: weights for plane-sized weighted F4 runs (R11 U32, I75)

DRAFT: P2, P3 and ETL pending; the places marked PENDING are filled when they answer.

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
   weighting used so far, x1 g1 (2.0x, 1.6x); x1 g4 904 / 3.1. PENDING: P2 (Z_0's plane, x2 g2 against Z0W's 6932 s /
   122.5 GiB), P3 ((ii-a)'s chart-AN plane at x2 g4 and g8 against MPLANE's 7 h 22 / 183 GB).
2. **On lines, the best guard weight was 1-2 times the median unknown weight on four of five systems** (Z_0: 2 = 1x;
   (i): 4 = 1-2x; W11ALL's core: 4, about 1.3x; (ii-a)'s chart AN: 8 = 2x, the heaviest tried), with CPU gains of
   1.3-2.9x and memory gains of 2-6x against g1; **on ET0 g1 was best** (s = 2: g2 1.15x, g4 1.45x slower; PENDING:
   the generic line, ETL). The cost is not convex in g ((ii-a): g2 worse than g1 and g4) and too heavy loses (Z_0: g8
   unfinished where g2 took 99 s; dropping the guard rows altogether is worse everywhere it was tried).
3. **lambda* predicts the scale on lines, not on planes at guard weight 1.** It picked the best line scale or a tie on
   all five systems (new here: (ii-a)'s chart AN, lambda* = 2 at (2,4,1,1,2), x2 390 against 872 CPU s and 2.5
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
| P2 | Z_0's plane at 65521, x2 g2 (366b7bb9) against Z0W's x2 g1 (2644417c: 6932 s, 122.5 GiB, 32 threads) | x2 g2 | PENDING | | |
| P3 | (ii-a)'s chart-AN plane at 65521, x2 g4 (795a9829) and x2 g8 (9492698d) against MPLANE's x2 g1 (8b94098f: 7 h 22, 183 GB, 16 threads) | x2 g4, x2 g8 | PENDING | | |

Files: `rounds/R11/JOBS.md` (OUT 11-26 15:47), `rounds/R11/cluster_out/M104_P1/` (slurm logs and the ten F4
profiles); the requests and generators `cluster/README.md`, `cluster/p1_gen.sh`, `cluster/p2_gen.sh`,
`cluster/p3_gen.sh` (each tested on the workstation, Sec. 1.4).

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
| (i), h0 = 3, M88's line (`-m 300`) | 2 | x1 23 / 0.21, x2 23 (tie) | x1: g2 13, **g4 12 / 0.14**; (PA, `-m 0`: x2 g4 8 / 0.07) | non-unit, 9 / 0.12 | g4 (1.9-2.9x) |
| W11ALL's core, its line (W3, `-m 300`) | 1 | **W3 10**, x2 19 | W3: g2 7, **g4 5 / 0.12**, g8 8 | non-unit, 15 (deg 34) | W3 g4 (2x) |
| (ii-a) chart AN, l1 (`-m 300`) | 2 | x1 872 / 5.36, **x2 390 / 2.46** | x2: g2 542 / 1.46, g4 305 / 0.86 | | |
| (ii-a) chart AN, l2 (plane restricted, `-m 300`) | 2 | x2 393 / 2.46 | x2: g2 544 / 1.46, g4 304 / 0.86, **g8 246 / 0.42** | unf. at 288 s (828 CPU s, deg 59, 4.15 GB) | x2 g8 (1.6x CPU, 5.9x memory vs x2 g1; 3.5x, 13x vs x1 g1) |
| ET0, s = 2 (WL, `-m 300`) | 2 | WL 563 / 1.00, x2 505 / 1.03 (tie) | WL: **g1 563**, g2 650 / 1.12, g4 819 / 1.27, PENDING | PENDING | g1 |
| ET0, (5 + 3t, 2 + 7t) (WP, cluster ETL) | 2 | PENDING | PENDING | | |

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
(ii-a) and ET0 it reproduces the earlier rankings and the prior art's numbers within a few %. PENDING: `ip`, `z0p`
(planes of (i) and Z_0 restricted to random lines), `i` with the final defaults.

### 1.4 Inputs and hashes

P1: `cluster/p1_gen.sh` (M88's gen.sh, then `prof104.py --rekummer`; the four variants' sha256 at both primes in the
script; test `runs/p1_gen_test_65521.txt`). P2: `cluster/p2_gen.sh` (source 2644417c, output
366b7bb9; tested locally, rc 0). P3: `cluster/p3_gen.sh` (x2 plane 8b94098f = M61/MPLANE's input; x2 g4 795a9829,
x2 g8 9492698d; test `runs/p3_gen_test_65521.txt`). ETL: `cluster/etl.sh` (input 04445ffc = M88/ET0L's).

## 2. The rule: proposed rewrite of K70

PENDING (after P2, P3, ETL).

## 3. What failed, what is unfinished

- lambda* as a scale rule for planes at guard weight 1: wrong on (i)'s plane (Sec. 0 item 3). Scope: one plane, two
  primes; on lines it never failed.
- The median-unknown-weight rule for the guard weight: right on Z_0, within 1.1x on (i) and W11ALL's core, half the
  best on (ii-a) (g4 304 against g8 246), wrong on ET0. Kept only as the centre of the calibration grid.
- No row statistic predicts the guard weight; the guard rows' shapes (parameter-only on (i), ET0 and Z_0's zg0;
  with unknowns on (ii-a) and Z_0's zg1) do not separate ET0 from the others.
- Unfinished: PENDING (P2, P3, ETL).

## 4. What this says about the structure

PENDING.

## 5. New ideas and unexplained observations

PENDING.

## 6. Next steps

PENDING.
