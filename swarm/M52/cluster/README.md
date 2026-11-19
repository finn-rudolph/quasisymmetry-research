Last updated 2026-11-19 09:41 by M52 (Claude Opus 5.5)

# M52 cluster requests

All commands from the repository root of a checkout of branch `swarm` (project Python with python-flint, msolve on
PATH; `swarm/ORCH/cluster/shell_job.sbatch` sets both). Everything decided mod p is a CLAIM (`rules/COMMON.md`).

## IIA10

**What.** (AX)(ii-a), first target, at stage 10 for ALL (h0, g0) with h0 g0 (8h0 + g0) != 0, mod p: no stage-10 jet
with s0 = 0 and nr2 != 0 over the algebraic closure of F_p. The guard loci are decided elsewhere at two primes:
h0 = 0 (M41 CEN3), 8h0 + g0 = 0 (M27 AXP2b); g0 = 0 is outside (AX). With X37's second target (all (h0, g0), two
primes) this is (ii-a) at stage 10 mod p for all (h0, g0 != 0). This is the lane's one plane request (brief, step 2).

**Formulation** (details: `swarm/M52/result.md`):
1. `swarm/M52/core.py`: M31's exporter `qexp` (s0 = 0), top-down linear elimination over Q with pivots
   const x h0^a g0^b (8h0 + g0)^c (15 pivots; guards g0, h0, 8h0 + g0): 27 rows c0..c26 in a2v..a6v, s1v, nr2, nr3
   (JSON sha256 f45b0a4a...; 45 s, 0.5 GB). Rows c0..c11 are the stage-9 core.
2. `swarm/M52/chart.py --ratio 1`, mod p: the a6v row c17 dropped (a6v occurs only there, linearly: a necessary
   subsystem); a4v, a5v eliminated through c2, c12 (pivots const x nr2^k x guard monomials: units on the chart
   nr2 != 0); s1v -> nr2 s1v, nr3 -> nr2 nr3 (invertible on nr2 != 0); split on L, the non-unit factor of the
   a3v-coefficient of c4: d(c4)/d(a3v) = -192 g0 h0 (8h0 + g0)^2 L, and L = nr2 L' after the rescaling, L' linear in
   s1v with coefficient -h0 g0.
   - chart B: L' = 0 (s1v eliminated through it), inverse zt nr2 h0 g0 (8h0 + g0) - 1;
   - chart AN: nothing substituted, inverse zt nr2 h0 g0 (8h0 + g0) L' - 1.
   B and AN together cover nr2 h0 g0 (8h0 + g0) != 0.
3. Rows kept (a subset of the generators is sound for a `[1]`):
   - chart AN: c1, c3, c4, c5, c6, c15, c18, c25 (8 rows, degrees 12-23, 8 variables). The full chart (23 rows, up
     to degree 25) is highly redundant: on a line almost all F4 pairs reduce to zero. These 8 rows are 2-robust at
     sample points (still `[1]` there after removing ANY two rows; `swarm/M52/robust.py`), the dimension heuristic
     for two parameters; they contain the three informative stage-10 rows c6, c15, c18 (rows that do not vanish on
     the stage-9 variety V9, which is irreducible of degree 338 over the plane).
   - chart B: c0, c1, c3, c4, c5, c6, c8, c15, c18, c25 (10 rows, degrees 12-25, 7 variables).
   - calibration: chart AN with the same 8 rows on the line h0 = 1 (g0 symbolic; degrees 9-17).

**Commands.** Step 1, p = 65521, two jobs in parallel (separate output directories; each generator run writes all
three files, about 1 min):

    qslib/cluster/gen_solve.sh -g "bash swarm/M52/cluster/gen.sh 65521 OUTA c0,c1,c3,c4,c5,c6,c8,c15,c18,c25 c1,c3,c4,c5,c6,c15,c18,c25" -G g2 -l 44 -m 300 -t 84000 -o OUTA -- OUTA/iia_65521_AN.ms
    qslib/cluster/gen_solve.sh -g "bash swarm/M52/cluster/gen.sh 65521 OUTB c0,c1,c3,c4,c5,c6,c8,c15,c18,c25 c1,c3,c4,c5,c6,c15,c18,c25" -G g2 -l 44 -m 300 -t 40000 -o OUTB -- OUTB/iia_65521_AN_h1.ms OUTB/iia_65521_B.ms

(OUTA, OUTB = output directories, e.g. `out/M52/IIA10_65521_AN`, `out/M52/IIA10_65521_B`.) Resources per job: 32
cores, 380 GB, 24 h (`mit_preemptable` is acceptable: a restart from scratch costs only time). `-l 44` is sound here
because only a unit answer is used and 65521 > 2^15. `-m 300` (K60). If only one job can run, run the second
(OUTB: line calibration, then chart B): it is cheaper and its line answer tells whether chart AN is in reach.

Step 2 (only for the targets that were `[1]` in step 1): the same commands with 65519 in place of 65521 (keep `-l 44`;
sound for a unit since 65519 > 2^15).

Please return gen_solve's log, the generator's stdout and the head of each answer; for a NO ANSWER, the last F4 lines
of the msolve log (degree, pairs, matrix size) and the peak memory.

**Answers and meaning.**
- `iia_<p>_B` and `iia_<p>_AN` both `[1]` at a prime: no stage-10 jet with nr2 != 0 for any (h0, g0) with
  h0 g0 (8h0 + g0) != 0, over the closure of F_p. At both primes: with the guard loci and X37's second target,
  (AX)(ii-a) at stage 10 holds mod 65521 and 65519 for all (h0, g0 != 0) (CLAIM).
- `iia_<p>_AN_h1` `[1]`: chart AN decides the line h0 = 1 (chart B decides it locally in seconds; prior art): the
  first target holds on h0 = 1 mod p. Its time and memory calibrate the plane run.
- A non-unit basis: jets exist for the kept rows over some parameter set (possible for a subset). Keep the basis file
  (not needed in git); the next step eliminates it to (h0, g0) and tests the full chart there. With `-l 44` a
  non-unit is not a sound answer: rerun with `-l 2` before using it.
- NO ANSWER (timeout, memory): this formulation is too large for 24 h; report the F4 degree and memory reached. Not to
  be resubmitted (brief).

**Local evidence before this request** (stage 10, mod 65521; 3 GB, 4 cores; `swarm/M52/NOTES.md`, `runs/`):
- chart AN on lines is NOT decidable locally in any form tried: 6-row subsets on g0 = 6 and h0 = 1 (SIGSEGV at the
  3 GB address-space cap at F4 degree 17 / 15 after 430 s / 905 s), the full 23-row chart with ratio on h0 = 1
  (degree 11, 12000 pairs reducing to zero, stopped at 8.5 min), the 8-row subset above on h0 = 1 (degree 11, 36000
  pairs, every round all new, 1.7 GB, stopped at 699 s). So the plane AN run is uncertain; the line target measures
  how far off it is.
- chart B: lines decided by the prior art in 22 s (h0 = 1) and 131 s (g0 = 6); the plane locally: see `NOTES.md`.
- control (planted set, brief step 3): chart B restricted to the stage-9 rows on g0 = 6 is a finite set of 1123-1124
  points; the pipeline's line eliminant mod 113 has the roots h0 = 32, 43, 52, 92 in F_113, exactly the hits of
  M41's independent pointwise census at p = 113 (none on either side at p = 101).
- second engine (brief step 4): at three points, M35's pcross (qslib.engines.axis) and this lane's core give the
  identical stage-9 fibre (minimal polynomial of a linear form in a2, a3, nr2, nr3, degree 338) and both give `[1]`
  at stage 10.

**Priority:** high for this lane (its main deliverable); OUTB before OUTA if only one can run. Expected cost: unknown;
chart AN lines exceed 3 GB locally (the plane AN may not finish in 24 h; M27's unsplit AXP2 did not).
