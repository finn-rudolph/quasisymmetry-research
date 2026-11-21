Last updated 2026-11-21 14:55 by M61 (Claude Opus 5.5)

# M61 result: (ii-a) first target, M52's chart AN by weighted F4

Question (brief): decide M52's generic chart AN (L' != 0) of the (AX)(ii-a) first target at stage 10 on the whole
region h0 g0 (8h0 + g0) != 0 mod 65521 and 65519 (fact b9112a7a), by a weighted degree order (Kummer substitution,
K70; idea I12).

Status: the plane is on the cluster (request IIA10W, jobs 29972585 at 65521 and 29972586 at 65519, running since
21 Nov 13:16; answer at the latest at msolve's 84000 s cap). Everything local is done. All results are mod p,
one engine (M31's qexp + M52's split core + msolve 0.11) unless stated, CLAIM unless stated.

## 1. Established

| # | Statement | Evidence | Files (in `swarm/M61/`) |
|---|---|---|---|
| 1 | `chart61.py` (M52's chart.py plus line, Kummer and output options) without weights writes the IIA10 inputs byte for byte (plane AN fbc9658e..., plane B 2de6f2d2..., line h0 = 1 4bf14a95...; core f45b0a4a...); `core61.py` rebuilds the core byte for byte | exact (hash identity) | `runs/charts_split.txt`, `NOTES.md` |
| 2 | Weighted path, vdim identity at (3, 5) (plane chart AN, stage-9 rows, `--at`, -l 2): 338; 5408 = 16 x 338 for (a2v, a3v, s1v, nr2, nr3) = (2,4,1,1,2); 6760 = 20 x 338 for (2,5,1,1,2); 1352 = 4 x 338 for s1v = nr2 = 2 (the target is substituted consistently) | exact (mod p counts) | `runs/log_ctrl35_s9AN_*.txt` |
| 3 | Weighted path, planted line control (M52's plant: chart B of the stage-9 rows on g0 = 6, 65521, -l 2): vdim 1124, and 2248, 4496, 8992 with prod w = 2, 4, 8 (exactly 1124 x prod w; the weighted runs were FASTER: 33 -> 19 -> 13 -> 7 s) | exact (mod p counts) | `runs/log_ctrlB9_g6_*.txt` |
| 4 | Split check (K59): E0 = c4 and the line chart's L' = the plane chart's L' restricted, for charts AN and B on h0 = 1, g0 = 6, l1, l2, at 65521 and 65519 (`lcheck.py`, fault-injected: both faults caught) | exact (mod p identity) | `runs/charts_split.txt` |
| 5 | Chart AN on h0 = 1: `[1]` at 65521 and 65519 with (2,4,1,1,2) (110 s, 0.92 GB; DRL needed 629-796 s and 8.6 GB on 32 cores) and at 65521 with (4,8,2,2,4) (116 s) | CLAIM (two primes) | `runs/log_lANr_h1_k24112_p*.txt`, `runs/log_lANr_h01_k48224_p65521.txt` |
| 6 | **Deliverable 1. The first target on g0 = 6, h0 (8h0 + 6) != 0, mod 65521 and 65519**: chart AN weighted (2,5,1,1,2) `[1]` (322 s and 330 s, 2.5 GB; identical F4 profiles), also (4,8,2,2,4) at 65521 (232 s, 1.5 GB); chart B `[1]` (17 s, inputs = M52's); both charts split on E0 = c4 with the same L'. Chart AN on g0 = 6 was open (M52 Open ends 4) | CLAIM (two primes, one engine; the second-formulation legs did not run, Sec. 3) | `runs/log_lANr_g6_k25112_p*.txt`, `runs/log_lANr_g06_k48224_p65521.txt`, `runs/log_lBr_g6_p*.txt` |
| 7 | **Generic lines (the brief's gate).** Chart AN, weights (4,8,2,2,4), on l1 = (1234 + 567t, 891 + 2345t) and l2 = (31415 + 9265t, 35897 + 9323t): `[1]` at 65521 and 65519, 279-285 s, 1.93 GB each, identical F4 profiles (37219 pairs reduced, largest matrix 67572 x 71566 at weighted degree 31). With chart B (the plane's restriction, fact ae723db4) and the same split: the first target on l1 and l2 off their guard points | CLAIM (two primes, one engine) | `runs/log_lANr_l123_k48224_p65521.txt` (l1, 65521), `runs/log_lANr_l1234_k48224_p65519.txt`, `runs/log_lANr_l3141_k48224_p*.txt` |
| 8 | Scale of the unknown weights against the parameter (l1, 65521): (2,4,1,1,2) 616 s / 4.2 GB (the prior art's input, which died at the 3 GB cap at 592 s; params-last order 814 s / 4.1 GB; (3,5,1,2,2) 776 s / 3.0 GB); x2 = (4,8,2,2,4) 285 s / 1.9 GB; x3 318 s / 2.2 GB; x4 507 s / 3.0 GB. Every one `[1]` | measured (each a CLAIM `[1]`) | `runs/log_lANr_l123_*`, `runs/log_lANr_l1234_k*` |
| 9 | Point cross-checks at (5203, 17306) (on l1), (2288, 7408) (on l2), (777, 4321), (54321, 12345) mod 65521: pcross (independent exporter) stage 9 nr2 NON-UNIT vdim 338, stage 10 nr2 unit; this lane's plane charts AN and B at the points (`--at`, unweighted and (4,8,2,2,4)) unit | CLAIM at points (two engines) | `runs/pts61_65521.txt` |
| 11 | Step 5 (template for X38 / I11): V9 (chart N, stage-9 rows) meets the informative row c15 over l1 in 3996 points (vdim 31968 = 8 x 3996 with weights a2v = a3v = nr3 = 2, -l 2, 65521, 802 s, 2.3 GB): the special curve of c15 has degree about 4000 | measured (two primes: the same vdim at 65519) | `runs/log_t5_l123_c15_N_k222*.txt` |
| 10 | Local plane calibration (65521, 6 GB, 4 threads): weighted (4,8,2,2,4) no answer in 30 min (degree <= 31, pairs 4.2k -> 11.8k growing, largest matrix 107k x 309k, peak 4.5 GB, ~0.15 GB/min); DRL (the IIA10 input) SIGSEGV at the 6 GB cap at 19 min (degree <= 18, pairs 4.8k -> 22.4k, ~0.27 GB/min). The weighted order halves the plane's growth rates (it gave 2-3x on generic lines) | measured | `runs/log_cal_iia_65521_AN*.txt`, `runs/rss_cal_*` |

## 2. The cluster request IIA10W (pending)

`cluster/README.md` (formulation, commands, hashes, meaning of each answer), `cluster/gen.sh` (core rebuilt and hashed,
then the l1 calibration target and the plane, weights (4,8,2,2,4)). Pipeline tested locally on the line target (K37,
`runs/pipeline_test_65521.txt`). Submitted 13:16 by the orchestrator: 29972585 (65521), 29972586 (65519), 16 cores,
380 GB, 25 h, mit_preemptable, `-j 16 -t 84000`; the 65521 job was preempted once and restarted from scratch at 14:40.
Calibration target l1 on the cluster (orchestrator's report): UNIT at both primes, 168.7 s / 1.98 GB (65521) and
237.0 s / 1.97 GB (65519), 16 threads, inputs da6145620c9cff99... / 66ed1eb585ada143... (locally 279-285 s on 4
threads). Lane paused at 14:55 until the plane answers. Meaning: plane `[1]` at both primes = chart AN decided on the
region; with chart B (ae723db4), the guard lines (dc3541db, c4655d1a) and the exact second target, (AX)(ii-a) at
stage 10 is complete mod p. NO ANSWER = K70's "planes not" extends to (ii-a) at cluster scale in this order.

## 3. What failed (DEAD within the brief's limits, with scope)

- Second formulation / second engine on g0 = 6 (brief step 2, 1.5 h, 6 GB, stage 10, msolve 0.11, 65521):
  - X37's first chart (M31's exporter, X37's elimination; input = X37's g6_chart.ms): DRL `-t 2` SIGSEGV at the cap
    after 624 s (degree 13, 1106 pairs left, matrix 295k x 490k); with every unknown weight 2 the pair list exploded
    (37k at 750 s, stopped). No weight vector puts more than 4 of its 14 unknowns into top forms.
  - pcross (`pcross_line.py`: qslib.engines.axis, independent exporter, target nr2, no split): weights (a2 3, nr3 3,
    ni2 2) no answer in 20 min (4.9 GB, pairs <= 12k, end-game-like zero reductions); x2 of that no answer (pairs 36k).
  - So deliverable 1 rests on one engine; the independent engine agrees at points (item 9). Larger memory (the
    cluster) would probably decide X37's chart (its diagonal run needed 3.15 GB, g0 = 6 is beyond 6 GB).
- The plane locally (expected): no answer in 30 min at 6 GB in either order (item 10).

## 4. What this says about the structure (graded)

1. The weighted order works on (ii-a)'s chart AN because the DRL leading forms are degenerate [exact fact, heuristic
   reading]: every chart AN row has total degree equal to its (h0, g0)-degree, so the DRL top forms contain pure
   parameter monomials and, with the parameters first, the leading monomials ARE pure parameter monomials. With the
   unknown weights scaled by lambda > 1 against the parameters, every top form is the max-unknown-degree part
   (Newton profile in (parameter degree, weighted unknown degree): pd + ud <= D with a corner). Measured optimum
   lambda ~ 2 on generic lines (616 -> 285 s, 4.2 -> 1.9 GB), worse again for lambda = 3, 4; no gain on h0 = 1, 1.4x on
   g0 = 6. The w61/wsearch60 criterion (minimal max weighted degree) picks lambda = 1.
2. The generic structure, not the line, sets a line's cost [measured]: four generic-line runs (two lines, two primes)
   have identical F4 profiles; every line's end-game is a long zero-reduction phase followed by one or two S-pairs at
   the top weighted degree whose reducer matrix (67k-183k columns) produces the element that collapses the basis to 1.
3. The plane's cost is the second parameter, in this order too [measured locally, heuristic extrapolation]: the
   weighted order halves the plane's growth rates (pairs, memory) against DRL, where it gave 2-3x on generic lines and
   up to 10x on h0 = 1 (against M52's cluster DRL run). The cluster run decides whether that is enough.
4. The I11 template is expensive [measured]: one informative row's special curve has degree about 4000 (3996 points
   over a generic line), on top of the RUR degree >= 675 measured by the prior art: "generic fibre plus finitely many
   special curves" means curves of degree in the thousands, not lines.
5. Stage 9 has 338 jets over every point tested by the independent engine (pcross, exact vdim at six points, two
   primes), stage 10 none (U2 again).

## 5. New ideas and unexplained observations (for IDEAS.md)

- N1 (cheap, transferable): scale the K70 weight vector by lambda = 2 against the parameters before running a line
  or a plane. Untested on (AX)(i) (K63/K70's "planes not" used lambda = 1 vectors) and on M48's C10SYM chart AN.
- N2: the decisive step on every line is one or two top-degree S-pairs; a solver option that selects such pairs early
  (or a sugar/weighted strategy in another F4 implementation) might shorten planes. Not available in msolve 0.11.
- O1 (unexplained): why lambda = 2 is optimal (x1 and x3-x4 slower) and why h0 = 1 does not care.
- O2 (unexplained): the planted chart B set gets FASTER with heavier weights (33 s -> 7 s for 8x the points).

## 6. Open ends

1. IIA10W (pending): read the OUT rows; if `[1]` at both primes, the cross-checks are in place (restrictions agree with
   the decided lines h0 = 1, g0 = 6, l1, l2; pcross at six points); the referee checks the cluster logs.
2. If IIA10W gives no answer: record K70's "planes not" for (ii-a) at cluster scale with the trace; candidates for a
   structural reformulation (not started, brief): split chart AN again on a second non-unit factor; a sign-symmetry
   quotient in the weighted order; the generic-fibre route is measured as expensive (item 11).
3. Deliverable 1 has one engine: X37's chart or pcross on g0 = 6 on the cluster (8-16 GB, minutes to an hour) would
   give the second formulation / engine.

## 7. Files (all in `swarm/M61/`)

- Generators and tools: `chart61.py` (M52's chart.py + `--line`, `--kummer`, `--outdir`, full sha256), `core61.py`
  (M52's core.py, output directory configurable), `run61.py` (msolve runner with RSS / F4 sampling), `trace.py` (F4
  log digest), `lcheck.py` (split check, K59), `wsearch.py` (weight search with partial-cover fallback), `gen_x37.py`
  (X37's generator with a Kummer option), `pcross_line.py` (pcross on a coordinate line), `pts61.py` (point
  cross-checks), `cluster/gen.sh` and `cluster/README.md` (IIA10W).
- Logs: `runs/log_<tag>.txt` (first line: input sha256 and the run summary) and `runs/rss_<tag>.txt` (RSS and last
  flushed F4 row every 15-30 s); `runs/charts_split.txt`, `runs/pts61_*.txt`, `runs/pipeline_test_65521.txt`.
  Runs stopped by hand carry `_stopped_by_hand` in the name. Inputs (`.ms`) are in the scratch directory and are
  regenerated by the commands in `NOTES.md` (hashes recorded there).
- `NOTES.md`: the full record with times; `prior/`: the prior-art check's scripts and logs.
