Last updated 2026-11-21 11:40 by M61 (Claude Opus 5.5)

# M61 cluster requests

All commands from the repository root of a checkout of branch `swarm` (project Python with python-flint, msolve 0.11
on PATH; `swarm/ORCH/cluster/shell_job.sbatch` sets both). Everything decided mod p is a CLAIM (`rules/COMMON.md`).

## IIA10W

**What.** (AX)(ii-a), first target, stage 10: M52's generic chart AN (L' != 0) on the whole region
h0 g0 (8h0 + g0) != 0 (fact b9112a7a), mod 65521 and 65519, in a weighted degree order (Kummer substitution,
knowledge K70). It is the one piece of the first target still open mod p (fact f55883cb; `swarm/M52/REVIEW.md`
verdict 14). The same chart in DRL gave no answer at msolve's 84000 s cap (M52/IIA10: 75 GB, F4 degree 17, 63 k
pairs pending); it is not resubmitted (K18). This is M61's one plane request (brief step 4).

**Formulation.** M52's chart exactly (fact 80e146af; `swarm/M52/result.md` Sec. 1), then one substitution:
1. `swarm/M61/core61.py` (= `swarm/M52/core.py` with a configurable output directory): M31's exporter qexp with
   s0 = 0, top-down linear elimination over Q, pivots const x h0^a g0^b (8h0 + g0)^c; 27 rows c0..c26. The generator
   checks the sha256 f45b0a4a... (the IIA10 core) and stops with status 1 otherwise.
2. `swarm/M61/chart61.py --ratio 1 --chart AN` (= `swarm/M52/chart.py` plus a line restriction and a Kummer option;
   without them it writes the IIA10 inputs byte for byte: plane AN fbc9658e..., line h0 = 1 4bf14a95...): c17
   dropped, a4v and a5v eliminated with unit pivots, s1v -> nr2 s1v, nr3 -> nr2 nr3, split on L = nr2 L' (E0 = c4);
   chart AN: 23 rows, inverse zt nr2 h0 g0 (8h0 + g0) L' - 1.
3. Kummer substitution a2v -> a2v^4, a3v -> a3v^8, s1v -> s1v^2, nr2 -> nr2^2, nr3 -> nr3^4 in every row and in the
   inverse: weights (a2v, a3v, s1v, nr2, nr3) = (4, 8, 2, 2, 4), h0, g0 and zt weight 1. F4 in DRL on the substituted
   system is F4 in the weighted order on the original one, and a `[1]` is unchanged (K[y] is free over K[x];
   ACCEPTED, `swarm/M60/REVIEW.md` item 1). Choice: on a generic line the scale of the unknown weights against the
   parameter is the knob: x1 = (2,4,1,1,2) (the w61 vector, best max degree) ~800 s, x2 = (4,8,2,2,4) 285 s / 1.9 GB,
   x3 318 s, x4 507 s (`swarm/M61/NOTES.md`, 10:32).

**Commands.** For P = 65521 and P = 65519 (one job per prime):

    qslib/cluster/gen_solve.sh -g "bash swarm/M61/cluster/gen.sh P OUT" -G g2 -l 44 -m 300 -t 84000 -o OUT -- OUT/iiaW_P_l1.ms OUT/iiaW_P_AN.ms

(OUT e.g. `out/M61/IIA10W_P`.) Target 1 `iiaW_P_l1.ms`: chart AN on the generic line (h0, g0) = (1234 + 567t,
891 + 2345t) in the same order: the calibration (locally `[1]` at both primes in 279-285 s, 1.9 GB, 4 threads; on the
cluster it measures the node's speed against the workstation). Target 2 `iiaW_P_AN.ms`: the plane.
Input hashes (gen.sh prints them; regenerated locally with gen.sh at both primes, 11:19):

| P | line `iiaW_P_l1.ms` | plane `iiaW_P_AN.ms` |
|---|---|---|
| 65521 | da6145620c9cff99... | 8b94098febad3175... |
| 65519 | 66ed1eb585ada143... | 276258d69dae8776... |

Pipeline test (K37): the command above, run locally with the line target only (`-t 1200 -j 4`, 4 GB): generator
rc 0 in 31 s (core f45b0a4a..., the hashes above), line `UNIT` in 279 s, 1.98 GB
(`swarm/M61/runs/pipeline_test_65521.txt`).

**Resources (proposal).** 32 cores, 380 GB, Slurm limit 25 h (the line target takes minutes; the plane up to the
84000 s cap), `mit_preemptable`; gen_solve's `-j` = 16 is enough (msolve kept 1.3-1.6 cores busy in every
measured run: symbolic preprocessing is serial). Both primes at once if the queue allows: the plane answer gates the
lane's end and the statement (`rules/CLUSTER.md`).
Local calibration (6 GB cap, 4 threads, 30 min, 65521): the weighted plane reached weighted degree 31 with the pair
list growing from 4.2 k to 11.8 k, largest matrix 107 k x 309 k, peak RSS 4.5 GB, about 0.15 GB per minute in its
growth phase; the DRL plane (the IIA10 input) under the same conditions died at the 6 GB cap after 19 min with the
pair list at 22 k and growing (4.8 k at 150 s), largest matrix 41 k x 343 k, about 0.27 GB per minute. At equal time
(about 1120 s) the weighted plane had half the pairs (10.4 k) and about 70 % of the memory, i.e. the weighted order
halves the plane's growth rates, where it gave a factor 3-10 on lines. M52's DRL plane on the cluster: 75 GB at
23 h 20, pairs 71 k -> 63 k at degree 15-17 in the last 3 h, about 2 GB per hour at the end. Logs:
`swarm/M61/runs/log_cal_iia_65521_AN_k48224.txt`, `swarm/M61/runs/log_cal_iia_65521_AN.txt` (with `rss_*.txt`). Expected memory: unknown; a linear extrapolation of the local growth phase gives about 200 GB
at 23 h (an upper estimate if the growth phase ends, as it did on every line).

**Answers and meaning.**
- Plane `[1]` at P: no stage-10 jet with s0 = 0, nr2 != 0 and L' != 0 over any (h0, g0) with h0 g0 (8h0 + g0) != 0,
  over the closure of F_P. With chart B on the plane (fact ae723db4, both primes) and the guard lines (h0 = 0,
  8h0 + g0 = 0: facts dc3541db, c4655d1a) the first target of (ii-a) at stage 10 holds mod P for all (h0, g0 != 0);
  at both primes, with the second target (exact), (AX)(ii-a) at stage 10 is complete mod p (CLAIM).
- Line `[1]`: the first target on that line in chart AN (already decided locally; a consistency check and the
  cluster's speed against the workstation).
- A non-unit basis: with `-l 44` not sound; rerun that target with `-l 2` before reading it (and c17 was dropped: a
  non-unit can be spurious on N17 = 0). Not expected (every point, line and census tested is unit).
- NO ANSWER: K70's "planes not" extends to (ii-a) at cluster scale in this order; return the F4 tail (degree, pairs,
  matrix sizes) and the peak memory: M61 records the measured negative with its scope (K18: no resubmission).

**Please return** gen_solve's log (with the generator's stdout: core sha256, the two CHART lines, the input hashes),
the head of each answer, and for each target the last 100 lines of the msolve log and the peak RSS.

**Priority.** High for this lane (its main deliverable). Local work meanwhile: brief steps 2 and 5.
