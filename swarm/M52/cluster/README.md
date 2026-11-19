Last updated 2026-11-19 11:10 by M52 (Claude Opus 5.5)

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
   - chart B (`iia_<p>_B.ms`): L' = 0 (s1v eliminated through it), inverse zt nr2 h0 g0 (8h0 + g0) - 1; 23 rows,
     7 variables, degrees up to 26, about 0.6 MB;
   - chart AN (`iia_<p>_AN.ms`): nothing substituted, inverse zt nr2 h0 g0 (8h0 + g0) L' - 1; 23 rows, 8 variables,
     degrees up to 25, about 2.2 MB.
   B and AN together cover nr2 h0 g0 (8h0 + g0) != 0. All rows are kept (row subsets were tried locally: an 8-row
   subset of AN made F4 explode on a line, while the full chart stayed calm; see Local evidence).
3. Calibration target `iia_<p>_AN_h1.ms`: chart AN on the line h0 = 1 (g0 symbolic), all rows (degrees up to 18).
   On h0 = 1 chart B is decided locally in seconds (prior art), so a `[1]` here decides the first target on h0 = 1,
   and its time and memory calibrate the plane.

**Commands.** Step 1, p = 65521. Job B first (each generator run builds the core and writes all three files, about
1-2 min, 0.5 GB):

    qslib/cluster/gen_solve.sh -g "bash swarm/M52/cluster/gen.sh 65521 OUTB" -G g2 -l 44 -m 300 -t 40000 -o OUTB -- OUTB/iia_65521_AN_h1.ms OUTB/iia_65521_B.ms

Job A (the plane chart AN) after the line target of job B is `[1]` (the prior art's gate: no plane AN job unless chart
AN decides a line; locally every line run ended at the 3 GB cap, so the gate has to run here), or in parallel if the
queue allows:

    qslib/cluster/gen_solve.sh -g "bash swarm/M52/cluster/gen.sh 65521 OUTA" -G g2 -l 44 -m 300 -t 84000 -o OUTA -- OUTA/iia_65521_AN.ms

(OUTA, OUTB = output directories, e.g. `out/M52/IIA10_65521_AN`, `out/M52/IIA10_65521_B`.) Resources per job: 32
cores, 380 GB, 24 h (`mit_preemptable` is acceptable: a restart from scratch costs only time). `-l 44` is sound here
because only a unit answer is used and 65521 > 2^15. `-m 300`: K60 (rounds of 1000+ dense pairs stall). If the line
target times out (40000 s), job A is not worth running in this form.

Step 2 (only for the targets that were `[1]` in step 1): the same commands with 65519 in place of 65521 (keep
`-l 44`; sound for a unit since 65519 > 2^15).

Please return gen_solve's log, the generator's stdout and the head of each answer; for a NO ANSWER, the last F4 lines
of the msolve log (degree, pairs, matrix size) and the peak memory.

**Answers and meaning.**
- `iia_<p>_B` and `iia_<p>_AN` both `[1]` at a prime: no stage-10 jet with nr2 != 0 for any (h0, g0) with
  h0 g0 (8h0 + g0) != 0, over the closure of F_p. At both primes: with the guard loci and X37's second target,
  (AX)(ii-a) at stage 10 holds mod 65521 and 65519 for all (h0, g0 != 0) (CLAIM).
- `iia_<p>_AN_h1` `[1]`: the first target holds on the line h0 = 1 mod p (with chart B there).
- A non-unit basis: candidate exceptional parameters at stage 10, NOT yet jets: (i) with `-l 44` a non-unit is not
  sound (rerun that target with `-l 2`); (ii) the charts omit the a6v row c17, whose a6v-coefficient has the non-unit
  factor N17 = 96h0^2 nr2 + 2h0 g0 nr2 - 4h0 s1v - g0 s1v - 16nr2^2 - ... (times guard powers), so solutions with
  N17 = 0 may be spurious (there c17 imposes its a6v-free part). Keep the basis file (not needed in git); the next step
  eliminates it to (h0, g0), rechecks with c17 included, and tests stage 11 there.
- NO ANSWER (timeout, memory): this formulation is too large for 24 h; report the F4 degree and memory reached. Not to
  be resubmitted (brief).

**Local evidence before this request** (stage 10, mod 65521; 3 GB address space, 4 cores; `swarm/M52/NOTES.md`,
`swarm/M52/runs/`):
- Neither chart decides anything beyond points locally. Chart AN on lines: 6-row subsets on g0 = 6 and h0 = 1
  crashed at the 3 GB cap at F4 degree 17 / 15 (430 s / 905 s); an 8-row subset on h0 = 1 exploded at degree 11
  (36000 pairs, every round all new, stopped at 699 s); the FULL chart (the calibration target itself) on h0 = 1
  with -t 4 -m 300: SIGSEGV at 747 s at the cap (RSS 2.5 GB, 'Allocating memory for hash-column lookup table
  failed') at F4 degree 14 with only 476 pairs left, after draining about 14500 pairs with few new elements per
  round: close to the end, stopped by memory, not by divergence. Chart B on
  the plane (10 rows): SIGSEGV at 1313 s, RSS 2.45 GB, F4 degree 16, 13200 pairs left, mostly zero reductions.
- Chart B on lines: decided by the prior art (h0 = 1 in 22 s, g0 = 6 in 131 s, full chart, no ratio).
- Control (brief step 3): chart B restricted to the stage-9 rows on g0 = 6 plants a finite set (1123-1124 points);
  the pipeline's symbolic line eliminant has the F_p-roots h0 = {20, 35} mod 109 and {32, 43, 52, 92} mod 113, and
  none mod 101, exactly the hits of M41's independent pointwise census at these primes.
- Second engine (brief step 4): at three points, M35's pcross (qslib.engines.axis) and this lane's core give the
  identical stage-9 fibre (minimal polynomial of a linear form in a2, a3, nr2, nr3, degree 338) and both give `[1]`
  at stage 10.

**Priority:** high for this lane (its main deliverable); job B before job A. Expected cost: unknown.
The plane AN target may well not finish in 24 h (M27's unsplit AXP2 did not); this formulation has 5 jet unknowns
instead of 8 and lower degrees (25 against 30).
