Last updated 2026-11-19 05:20 by M48 (Claude Opus 5.5)

# M48 cluster requests

All commands from the repository root of a checkout of branch `swarm` (project Python with python-flint, msolve on
PATH; `swarm/ORCH/cluster/shell_job.sbatch` sets both). Everything decided mod p is a CLAIM (`rules/COMMON.md`).

## C10SYM

**What.** (AX0)(i) at stage 10 for ALL parameters (h, s, g1), mod p: no stage-10 (AX0) jet with h s g1 != 0 (strain
s != 0 and g1 != 0 are the hypotheses of (i); h = 0 is a separate statement, done locally). This is the brief's one
symbolic cluster job (`swarm/M48/MISSION.md`, item 2).

**Formulation.** Model J (X29's exporter as in M34's `ax0_par.py`) with g1 promoted to a parameter; top-down linear
elimination with pivots = constant x monomial in (h, s, g1) (`swarm/M48/j48.py`). The core: 17 equations in k3v1, k3v3,
k4v4 and h, s, g1, degrees 13..37, at most 13587 terms (built in 85 s / 128 MB locally, `runs/core10_sym_p65521.json`).
Its smallest equation is c g1 h^3 Q k3v1 + r0 with Q of degree 4 (linear in g1). Two charts cover h s g1 != 0:
- `C10_<p>_B.ms`: chart B, core + (Q = 0), guard h s g1 (Rabinowitsch variable zg0); 7 variables, 19 polynomials;
- `C10_<p>_AN.ms`: chart AN, the core, guard h s g1 Q; 7 variables, 18 polynomials.
Both are written by `qslib.msolve.write_input` (lint-checked; about 1.8 MB each).

**Commands.** Step 1, p = 65521, two jobs in parallel (one per target; separate output directories because each
generator run writes both files):

    qslib/cluster/gen_solve.sh -g "bash swarm/M48/cluster/gen10.sh 65521 OUTB" -G g2 -l 44 -m 300 -t 84000 -o OUTB -- OUTB/C10_65521_B.ms
    qslib/cluster/gen_solve.sh -g "bash swarm/M48/cluster/gen10.sh 65521 OUTA" -G g2 -l 44 -m 300 -t 84000 -o OUTA -- OUTA/C10_65521_AN.ms

(OUTB, OUTA = output directories, e.g. `out/M48/C10_65521_B`, `out/M48/C10_65521_AN`.) Resources per job: 32 cores,
380 GB, 24 h (`mit_preemptable` is fine: restart from scratch is acceptable). The generator takes about 2 min.
`-l 44` is sound here because only a unit answer is used and 65521 > 2^15. `-m 300`: locally, F4 rounds with 1000+
pairs of these dense rows stalled for minutes and GBs; the cap removed that (line s = 1: `[1]` in 721 s).

Step 2 (only for the targets that were `[1]` in step 1): the same with **65519** in place of 65521 (keep `-l 44`;
sound for a unit since 65519 > 2^15). Not 32003: below 2^15 msolve runs exact linear algebra (-l 2), and on the
line s = 1 chart AN mod 32003 one F4 round (degree 12, a 4600 x 11400 matrix that takes 2 s with -l 44) did not
finish in 9 min (`runs/line10_hsym_s1_p32003_AN.ms.log`, 19 Nov 05:05-05:14). The lane's local second prime is
65519 as well.

Please return gen_solve's log, the generator's stdout and the head of each answer.

**Answers and meaning.**
- Both targets `[1]` at a prime: (AX0)(i) holds at stage 10 mod that prime for all (h, s, g1) with h s g1 != 0 (over the
  algebraic closure). With both primes: the CLAIM the brief asks for.
- A non-unit basis: exceptional parameters at stage 10. Keep the basis file (the next step eliminates it to (h, s, g1)
  and tests stage 11 there); it is not needed in git.
- NO ANSWER (timeout): this formulation is too large for 24 h; report the F4 degree reached and the peak memory (last
  lines of the msolve log). Not to be resubmitted (brief).

**Local evidence before this request** (stage 10, mod 65521 unless stated; `swarm/M48/NOTES.md`):
- line s = 1 (h, g1 symbolic): chart B `[1]` 12 s; chart AN `[1]` 721 s / 2 GB (-l 44 -m 300, core equations of
  degree <= 20); Singular std agrees on chart B. Line s = 2: chart B `[1]` 15 s; chart AN see NOTES.
- full (h, s, g1) chart B without -l 44 and -m: F4 at degree 18 after 3.5 min (matrix 138138 x 237650, 636 MB),
  stopped (`runs/core10_sym_B.txt`). Locally (3 GB, 4 cores) the full system is out of reach.
- the core is invariant under (h, s, g1, k3v1) -> -(h, s, g1, k3v1) (all 17 equations, `symtest.py`).
- positive controls: the same pipeline at stage 9 finds the known exceptional points ((91, 1) mod 101 etc.).

**Priority:** high for this lane (its main deliverable). Expected cost: unknown; the line took 12 min on 4 cores, the
full system has one more parameter (typically 10-1000x).
