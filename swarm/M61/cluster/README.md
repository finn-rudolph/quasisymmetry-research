Last updated 2026-11-21 11:05 by M61 (Claude Opus 5.5)

# M61 cluster requests

All commands from the repository root of a checkout of branch `swarm` (project Python with python-flint, msolve 0.11
on PATH; `swarm/ORCH/cluster/shell_job.sbatch` sets both). Everything decided mod p is a CLAIM (`rules/COMMON.md`).

## IIA10W

DRAFT, not registered: the local calibration (brief step 4) is still running; numbers marked [cal] are missing.

**What.** (AX)(ii-a), first target, stage 10, M52's generic chart AN (L' != 0) on the whole region
h0 g0 (8h0 + g0) != 0 (fact b9112a7a), mod 65521 and 65519, in a weighted degree order (Kummer substitution,
knowledge K70). It is the one piece of the first target still open mod p (fact f55883cb; `swarm/M52/REVIEW.md`
verdict 14). The same chart in DRL gave no answer at msolve's 84000 s cap (M52/IIA10, 75 GB, F4 degree 17, 63 k pairs
pending; not resubmitted, K18).

**Formulation.** M52's chart exactly (fact 80e146af; `swarm/M52/result.md` Sec. 1), then one substitution:
1. `swarm/M61/core61.py` (= `swarm/M52/core.py` with a configurable output directory): M31's exporter qexp with
   s0 = 0, top-down linear elimination over Q, pivots const x h0^a g0^b (8h0 + g0)^c; 27 rows c0..c26. The generator
   checks the sha256 f45b0a4a... (the IIA10 core) and stops otherwise.
2. `swarm/M61/chart61.py --ratio 1 --chart AN` (= `swarm/M52/chart.py` plus a line restriction and a Kummer option;
   without them it writes the IIA10 inputs byte for byte: plane AN fbc9658e..., h0 = 1 4bf14a95..., checked):
   c17 dropped, a4v and a5v eliminated with unit pivots, s1v -> nr2 s1v, nr3 -> nr2 nr3, split on L = nr2 L' (E0 = c4);
   chart AN: 23 rows, inverse zt nr2 h0 g0 (8h0 + g0) L' - 1.
3. Kummer substitution a2v -> a2v^2, a3v -> a3v^4, nr3 -> nr3^2 (weights (a2v, a3v, s1v, nr2, nr3) = (2, 4, 1, 1, 2);
   h0, g0, zt weight 1) in every row and in the inverse. F4 in DRL on the substituted system is F4 in the weighted
   order on the original one; a `[1]` is unchanged (K[y] is free over K[x]; ACCEPTED, `swarm/M60/REVIEW.md` item 1).
   Weights: the best vector of `swarm/M61/prior/w61.py` on the plane (max weighted degree 25, as in DRL; every
   unknown in some weighted top form).

**Commands.** For P = 65521 and P = 65519 (one job per prime; both at once is the orchestrator's choice):

    qslib/cluster/gen_solve.sh -g "bash swarm/M61/cluster/gen.sh P OUT" -G g2 -l 44 -m 300 -t 84000 -o OUT -- OUT/iiaW_P_l1.ms OUT/iiaW_P_AN.ms

(OUT e.g. `out/M61/IIA10W_P`.) Target 1 (`iiaW_P_l1.ms`, the generic line (h0, g0) = (1234 + 567t, 891 + 2345t) in the
same chart and order) is the calibration: [cal]. Target 2 (`iiaW_P_AN.ms`) is the plane.
Expected input hashes (gen.sh prints them; regenerated locally with `gen.sh`): 65521: line 2f975d23db2323a6...,
plane d2b7b5545995ed8e...; 65519: [cal].

**Resources.** [cal]

**Answers and meaning.**
- Plane `[1]` at P: no stage-10 jet with s0 = 0, nr2 != 0 and L' != 0 over any (h0, g0) with h0 g0 (8h0 + g0) != 0,
  over the closure of F_P. With chart B on the plane (fact ae723db4, both primes) and the guard lines (h0 = 0,
  8h0 + g0 = 0: facts dc3541db, c4655d1a) the first target of (ii-a) at stage 10 then holds mod P for all
  (h0, g0 != 0); at both primes, with the second target (exact), (AX)(ii-a) at stage 10 is complete mod p.
- Line `[1]`: the first target on that line (chart AN; chart B is the plane's restriction), and the cluster's speed
  on the decided local run (local: [cal]).
- A non-unit basis: with `-l 44` not sound; rerun that target with `-l 2` before reading it (and c17 was dropped: a
  non-unit can be spurious on N17 = 0). Not expected (every point, line and census tested is unit).
- NO ANSWER: K70's "planes not" extends to (ii-a) at cluster scale in this order; return the F4 tail (degree, pairs,
  matrix sizes) and the peak memory.

**Please return** gen_solve's log (with the generator's stdout: core sha256, the two CHART lines, the input hashes),
the head of each answer, and for each target the msolve log tail (last 100 lines) and peak RSS.
