Last updated 2026-11-25 11:51 by M88 (Claude Opus 5.5)

# M88 cluster requests

All commands from the root of the orchestrator's checkout of branch `swarm` (`rules/CLUSTER.md`); `../out/M88/...`
is `~/orcd/scratch/orch/out/M88/...`. msolve master (0ae16f24) only, no 0.11.0 run (the brief; `rules/CLUSTER.md`).
If by submission time the tooling refuses a master binary without a pass of M91's suite, the cluster builds need that
pass first. Everything decided mod p is a CLAIM.

## W11H3L

**What.** The generator (brief's M88/GEN) and the calibration line, one job per prime. `swarm/M88/cluster/gen.sh P OUT`
exports the stage-11 conditions with h0 = 3 over Q (M31's qexp through `swarm/M60/exp60.py`, about 50 s), builds M60's
core mod P on the plane (h0, g0, s0) = (3, t, u) and on the in-plane generic line (3, 2t - 7, 2 + 11t)
(`swarm/M60/core60.py --order lin`), writes both inputs in the weighted order (s1v, nr2, nr3, ni2, ni3) =
(2, 1, 3, 2, 5) by the Kummer substitution (K70; `swarm/M60/ms60.py --wsub ... --write-only 1`, written by
`qslib.msolve.write_input`), lints them and checks their sha256 against the table below (exit 1 on a difference, so
gen_solve exits 2 and the plane jobs, queued afterok, do not start). Then msolve master solves the line.

    for P in 65521 65519; do
      OUT=../out/M88/W11H3_$P; mkdir -p $OUT
      sbatch -p mit_preemptable -c 16 --mem=16G -t 01:00:00 -J M88-w11h3l-$P -o $OUT/genline.slurm.out \
        swarm/ORCH/cluster/shell_job.sbatch M88 "bash swarm/M84/cluster/with_master.sh qslib/cluster/gen_solve.sh \
          -g 'bash swarm/M88/cluster/gen.sh $P $OUT' -G g2 -l 44 -m 300 -t 1800 -j 16 -o $OUT/line -- $OUT/w11h3l_$P.ms"
    done

Input hashes (tested on the workstation, 11-25 08:3x; `swarm/M88/runs/gen_test_65521.txt` is the pipeline test from
an empty directory: export 48.8 s, rc 0):

| P | plane `w11h3_P.ms` | line `w11h3l_P.ms` |
|---|---|---|
| 65521 | 83fe83654e8671c8... (50 polys, max degree 27, 435072 terms, 11.4 MB) | b46b622785a2240d... (48 polys) |
| 65519 | f85dbd2ea5ad7fca... (50 polys, 435078 terms) | 8611574d6a439863... (53 polys, max degree 28) |

The raw export hashes to e29f59d1594f7040... at both. The 65521 line is byte-identical to the prior-art check's
input (`swarm/M88/prior/line_calibration.txt`: `[1]` in 15.8 s, 0.16 GB, 0.11.0, 4 threads). The 65519 line is
another elimination (core60's greedy pivot choice breaks ties by term counts, which differ by prime; the pivots are
g0^a s0^b at both primes). Both planes: guard zg0 t^2 u^2 - 1 (g0 s0 != 0), the domain of fact 97c10cc1; lint
warns on two exact duplicate rows (M60 `result.md` Sec. 4), harmless.

**Resources.** 16 cores, 16 GB, 1 h, mit_preemptable (generator about 2 min, under 2 GB; the line seconds to a
minute).

**Answers.** Line `[1]` at P: (i) at stage 11 on that line off g0 s0 = 0 mod P (already known at 65521, 0.11.0);
the time against the workstation's (15.8 s on 4 threads, 0.11.0) gives the node's speed for the plane. A non-unit
or no answer: stop, do not run the plane, report.

**Priority.** High; first (the plane jobs depend on it).

## W11H3

**What.** T1: the plane h0 = 3 of (AX)(i) at stage 11, both primes at once, msolve master under the checkpointing
driver (K82), images every 3600 s.

    for P in 65521 65519; do
      OUT=../out/M88/W11H3_$P
      MSOLVE_VER=master sbatch -p mit_preemptable -c 16 --mem=380G -t 2-00:00:00 -J M88-w11h3-$P \
        --dependency=afterok:<the W11H3L job of P> -o $OUT/w11h3m.slurm.out \
        swarm/M84/cluster/msolve_ckpt.sbatch $OUT/w11h3_$P.ms $OUT w11h3m 3600 -g 2 -l 44 -m 300
    done

Beyond 48 h: the same command again with `--dependency=afternotok:<id>` (it resumes from the newest image on the same
CPU type; restrict the nodes to the first segment's CPU type). At most three segments per prime (the brief's stop
criterion). Delete `$OUT/w11h3m.ckpt/` after the run.

**Resources.** 16 cores, 380 GB, 48 h per segment, mit_preemptable. Expected (heuristic, unknown by a factor of 10):
the brief's 1-10 h and 10-60 GB, from the line-to-plane factors of (ii-a)'s chart-AN plane (290-470 in time, 58 in
memory, 0.11.0) applied to this line, +30-65 % memory for master. A caution against the low end: on the workstation
the same plane had about 31 k pairs pending after 11 min at 3 GB (M60), where (ii-a)'s plane had 12 k after 30 min
at 4.5 GB; this plane may be heavier than (ii-a)'s, whose master run took 6-7 h at 183-185 GB.

**Answers and meaning.**
- `[1]` at P: no invariant stage-11 jet (qexp's L = 11 conditions, M60's core) over h0 = 3 and any (g0, s0) with
  g0 s0 != 0, over the algebraic closure of F_P (CLAIM; a unit under `-l 44` at a prime in (2^15, 2^16) is sound;
  the Kummer substitution keeps a `[1]`, 7ec0b7a5). At both primes: a second solver (F4) for fact 97c10cc1
  (certificates at 2147483647, 2147483629), at two other primes. The exporter is still qexp (K57: not a second
  exporter). The guard locus g0 s0 = 0 is a separate statement (s0 = 0 is outside (i); g0 = 0 is not covered).
- A non-unit basis: not sound under `-l 44`; rerun that prime with `-l 2`. A true non-unit would mean points of the
  plane over the closure of F_P (a bad prime for 97c10cc1's statement, or a contradiction): report it at once.
- No answer after three segments: the price is the profile (degree, pairs, matrices, memory); K63 extends to weighted
  planes at 380 GB.

**Please return** per prime: the W11H3L log (gen_solve with the generator's stdout: raw and input sha256, "input
hashes ... OK"; the line's answer, seconds, peak memory); for the plane, the driver's output of every segment (host,
CPU, binary sha256, start/restore, Elapsed and Maximum resident per segment, the images' sizes), the answer head,
the last 100 lines of `w11h3m.log`, and the F4 profile
`python3 swarm/M88/cluster/f4prof.py $OUT/w11h3m.log > $OUT/w11h3m.f4prof.txt` (small; copy it into the repository with
the logs; `--bin 1800` is the default).

**Priority.** High (the lane's main deliverable).

## W11H3U

**What.** The same plane at 65521 without the pair cap (msolve's default `-m 0`), for the price only: on (ii-a)'s
plane 0.11.0 took 23 h with `-m 300` and 6.4 h without (K60); master was run only with the cap. Not needed for the
check of 97c10cc1.

    OUT=../out/M88/W11H3_65521
    MSOLVE_VER=master sbatch -p mit_preemptable -c 16 --mem=380G -t 2-00:00:00 -J M88-w11h3u-65521 \
      --dependency=afterok:<the W11H3L job of 65521> -o $OUT/w11h3u.slurm.out \
      swarm/M84/cluster/msolve_ckpt.sbatch $OUT/w11h3_65521.ms $OUT w11h3u 3600 -g 2 -l 44

**Resources.** As W11H3 (more memory than the capped run is expected; nodes with more than 380 GB are fine).
**Answers.** As W11H3; its time and memory against W11H3's at 65521 say which setting a Route D run should use.
**Please return** as W11H3 (tag `w11h3u`). **Priority.** Medium (with W11H3 if the queue allows; it is a variant).

## W11H3T

**Why.** W11H3L's line took 92 s (65521) and 147 s (65519) with master on 16 threads (v3 build, AMD EPYC 7352),
and msolve's TIMINGS put 90-93 % of it in the pair update (82.8 s; cpu 1222 s, 13x the elapsed time). On the
workstation the same input with the same master commit (suite-passed build) takes 3.9 s on 4 threads and 6.3 s on
1 thread, with the update at 0.5 s: the identical F4 computation (8147 pairs reduced, 22129585 GM-criterion checks,
max matrix 5693 x 10733; `swarm/M88/runs/f4_w11h3l_65521_t{1,2,4}.txt`). So the update step is about 170x slower on
the node at 16 threads; CPU speed explains at most ~2x. Suspects: OpenMP barrier/spin cost of master's parallel
update loops at 16 threads (thousands of small parallel regions), a shared or oversubscribed node, NUMA. The plane
jobs W11H3 / W11H3U (pending) run 16 threads; M60's local log of this plane shows rounds whose cost is far above
their matrix size, so the plane may pay the same. This test chooses their thread count before they start.

    for C in v3 spr; do    # one job on a v3 node (AMD EPYC, as W11H3L) and one on an spr node (Xeon, as M84/MPLANE)
      OUT=../out/M88/W11H3T_$C; mkdir -p $OUT
      sbatch -p mit_preemptable -c 16 --mem=16G -t 01:00:00 -J M88-w11h3t-$C -o $OUT/slurm.out <node choice for $C> \
        swarm/ORCH/cluster/shell_job.sbatch M88 "bash swarm/M84/cluster/with_master.sh bash swarm/M88/cluster/threads.sh \
          ../out/M88/W11H3_65521/w11h3l_65521.ms $OUT 1 2 4 8 16"
    done

(The input is W11H3L's, sha256 b46b6227...; it exists on the cluster.) `threads.sh` runs gen_solve once per thread
count and once more with OMP_WAIT_POLICY=PASSIVE at 16 threads, and prints seconds and msolve's update / symbolic
prep. / linear algebra / overall lines per run; tested locally (1 and 4 threads, master: 6.3 s and 4.0 s).

**Resources.** 16 cores, 16 GB, 1 h per job, mit_preemptable (about 10 min: seven runs of 4-150 s).

**Answers and meaning.**
- Time grows with the threads (update dominating at 8-16): the plane should run with fewer threads (the fastest
  count of this table), or with OMP_WAIT_POLICY=PASSIVE if that removes the update cost. Then resubmit W11H3 /
  W11H3U with that setting before they start (the checkpointing driver takes the thread count from `-c`; the
  policy passes through the environment). If one CPU type is clean, restrict the plane to it.
- 16 threads as fast as 4 or faster on both types: the 92 s were the node (load); the plane jobs stay as they are.
- Each run: UNIT (the line is decided; nothing new).

**Please return** the slurm.out of both jobs (it is the table). **Priority.** High: before W11H3 / W11H3U start.

## ET0 (T2): ET0GEN, ET0L, ET0P

**What.** ET0 = E_T on the guard plane h0 = 0 in M70's exact h = 0 chart (24 equations in 23 unknowns; fact
841e645a; `swarm/M70/cluster/README.md` ET_H0). Inconsistent => (AX)(i) at stage 10 on h0 = 0 (344bb284) by M40
Theorem 2 (dd5bb762). M70/ET_H0 (DRL, 0.11.0) gave no answer in 22 h. New here (`swarm/M88/et0.py`, `NOTES.md`):
- a weighted order (Kummer substitution, K70) with a covering weight vector (`wsearch88.py`): the line s = 2 closes
  in 94 s / 1.0 GB (DRL: killed at 3 GB);
- **a split by e3_3** (exact structure of the composed odd core N0: five kernel coordinates have pivots
  c g^a s^b (24 e3_3 - 1) or (32 e3_3 - 1)): ET0 = chart e24 (e3_3 = 1/24) u chart e32 (e3_3 = 1/32) u chart main
  ((24 e3_3 - 1)(32 e3_3 - 1) != 0, w3, w5, w6, w7, w8 eliminated: 19 equations in 18 unknowns, guard
  z g s (e3_3 - 1/24)(e3_3 - 1/32) - 1). Each chart `[1]` excludes its part; all three `[1]` = ET0 `[1]`.
  **Locally (master, 4 threads, both primes): e24 `[1]` on the whole plane in 87-94 s / 0.93 GB, e32 `[1]` in
  187-198 s / 1.56 GB.** The main chart and the full ET0 exceed 3 GB already on the generic line (5 + 3t, 2 + 7t)
  (weighted degree 17-19, about 88k pairs after 6 min): hence the cluster.

The generator `swarm/M88/cluster/gen_et0.sh P OUT` builds M70's Q-model (checks its canonical sha256 88ab5152...) and
h = 0 chart into OUT/m70 (about 2 min, 4 processes, under 2 GB), writes every input of `swarm/M88/gate_inputs.sh`
into OUT and checks the sha256 of the twelve ET0 targets and three controls per prime against the workstation's (exit 1 on a
difference).
Pipeline tests from an empty directory: `swarm/M88/runs/gen_et0_test_65521.txt`, `..._65519.txt` (rc 0, "15 targets
OK"); hashes in `swarm/M88/runs/gate_inputs_<P>.txt`. All commands with OMP_WAIT_POLICY=PASSIVE (W11H3T).

### ET0GEN (first; per prime): the generator and the two small charts on the plane

    for P in 65521 65519; do
      OUT=../out/M88/ET0_$P; mkdir -p $OUT
      OMP_WAIT_POLICY=PASSIVE sbatch -p mit_preemptable -c 16 --mem=32G -t 02:00:00 -J M88-et0gen-$P -o $OUT/gen.slurm.out \
        swarm/ORCH/cluster/shell_job.sbatch M88 "bash swarm/M84/cluster/with_master.sh qslib/cluster/gen_solve.sh \
          -g 'bash swarm/M88/cluster/gen_et0.sh $P $OUT' -G g2 -l 44 -m 300 -t 3000 -j 16 -o $OUT/small -- \
          $OUT/et0e24_plane_w_$P.ms $OUT/et0e32_plane_w_$P.ms"
    done

Expected: both `[1]` in minutes (the workstation's answers on the cluster builds; a rerun, not a second engine).

### ET0P (the main question; afterok ET0GEN of the same prime): the main chart and the full ET0 on the plane

    for P in 65521 65519; do
      OUT=../out/M88/ET0_$P
      for T in et0m_plane_w et0_plane_w; do
        OMP_WAIT_POLICY=PASSIVE MSOLVE_VER=master sbatch -p mit_preemptable -c 16 --mem=380G -t 2-00:00:00 \
          -J M88-$T-$P --dependency=afterok:<ET0GEN job of P> -o $OUT/$T.slurm.out \
          swarm/M84/cluster/msolve_ckpt.sbatch $OUT/${T}_$P.ms $OUT $T 3600 -g 2 -l 44 -m 300
      done
    done

`et0m_plane_w` (the main chart; 19 equations, 18 unknowns, degree <= 29, 144k terms; weights w0 3, w1 3, w2 2,
w4 5, e3_1 2, e3_2 2, e4 (4,4,3), e5 (6,5), e6 (8,7), e7_5 10) is the piece that completes the split;
`et0_plane_w` (the whole ET0, 24 in 23, weights WP of `gate_inputs.sh`) is the other formulation of the same
question (its `[1]` alone decides ET0, and agreeing with the split cross-checks the split's code). Up to three 48 h
segments each (resubmit the same command, afternotok; same CPU type for restores). Delete `<tag>.ckpt/` after.

**Resources.** ET0GEN: 16 cores, 32 GB, 2 h. ET0P: four jobs of 16 cores, 380 GB, 48 h segments. Expected
(heuristic): unknown; the line s = 2 is 25x the T1 line, and the generic line already passes 3 GB in minutes.
If memory becomes the limit, nodes with more than 380 GB are welcome.

### ET0L (pricing and the gate on the cluster; afterok ET0GEN 65521; lower priority)

    OUT=../out/M88/ET0_65521
    for T in et0m_gl_w et0_gl_w et0_gl_drl; do
      OMP_WAIT_POLICY=PASSIVE sbatch -p mit_preemptable -c 16 --mem=190G -t 12:00:00 -J M88-$T \
        --dependency=afterok:<ET0GEN job of 65521> -o $OUT/$T.slurm.out swarm/ORCH/cluster/shell_job.sbatch M88 \
        "bash swarm/M84/cluster/with_master.sh qslib/cluster/gen_solve.sh -G g2 -l 44 -m 300 -t 41000 -j 16 \
          -o $OUT/lines -- $OUT/${T}_65521.ms"
    done

The generic line (5 + 3t, 2 + 7t) in three formulations: main chart weighted, full ET0 weighted, full ET0 DRL.
Their times give the line-to-plane factor of ET0 and the order's effect (DRL against weighted) at cluster scale.

Positive controls (K64 type; same job shape, `-l 2` so that a non-unit basis is exact):

    for T in ctl_s2_w ctle24_plane_w ctle32_plane_w; do
      OMP_WAIT_POLICY=PASSIVE sbatch -p mit_preemptable -c 16 --mem=190G -t 12:00:00 -J M88-$T \
        --dependency=afterok:<ET0GEN job of 65521> -o $OUT/$T.slurm.out swarm/ORCH/cluster/shell_job.sbatch M88 \
        "bash swarm/M84/cluster/with_master.sh qslib/cluster/gen_solve.sh -G g2 -l 2 -m 300 -t 41000 -j 16 \
          -o $OUT/controls -- $OUT/${T}_65521.ms"
    done

`ctl_s2_w`: the even core alone on the line s = 2 in the order that decided ET0 there (finitely many points of C0
on the line, expected non-unit, vdim = points x Kummer degree); `ctle24_plane_w`, `ctle32_plane_w`: the even core
with e3_3 = 1/24 resp. 1/32 on the plane (12 equations in 12 unknowns: finitely many points expected). Locally all
three passed 2-3 GB within 3-5 min without an answer (degree 21-23, matrices to 717k x 722k), i.e. the systems are
far from trivially inconsistent. A non-unit answer shows the formulation (writer, guard, weights, chart) can see
points; a `[1]` would mean C0 misses e3_3 = 1/24 (or 1/32) and makes that chart's ET0 `[1]` trivially true (still
valid). These controls do not gate ET0P.

**Answers and meaning.**
- ET0P main chart `[1]` at P (with e24, e32 `[1]`, local and ET0GEN): ET0 is empty over the closure of F_P, i.e.
  no invariant stage-9 jet over (0, g, s) with g s != 0 has v in Pi, so (AX)(i) holds on h0 = 0 at stage 10 mod P
  (CLAIM; by dd5bb762 and 841e645a). At both primes: the decisive claim for 344bb284 (CLAIM, two primes), which
  then needs the cluster-result check and a second engine (K57: the exporter of M70's Q-model is M40's engine;
  the split code is mine). Full ET0 `[1]`: the same statement in one run, without the split.
- A non-unit basis: not sound under `-l 44`; rerun that target with `-l 2`. A true non-unit = points of E_T over
  h = 0 (the jets must then be tested at stage 10; M40's pointwise test).
- No answer after three segments: the price of the h = 0 plane (profile from f4prof.py); the split then says which
  chart is the wall.
- ET0L: times; a line `[1]` decides nothing new (the plane does).

**Please return** per job: the slurm output (gen_solve log, or the driver's segment lines with Elapsed and Maximum
resident), the answer head, and `python3 swarm/M88/cluster/f4prof.py <log> > <log>.f4prof.txt` for each plane and
line log.

**Priority.** ET0GEN and ET0P high (T2's decision), at once with both primes; ET0L and the controls medium.

### ET0P2 (a smaller formulation of the main chart; 65521; afterok its own generator run)

`et0.py --chart main2` is the main chart with the pivot factors (e3_3 - 1/24), (e3_3 - 1/32) divided out of every
row (non-zero in that chart): 98.9k terms against 144k, degrees 27 / 23 / 20 against 29 / 26 / 21. Row 0 is untouched
and its w0 coefficient is c s P0, P0 = g s + 4 s^2 + 4 e3_3 (up to a constant), so main2 splits once more:
**main2A** (P0 != 0: w0 eliminated with row 0, guard times P0; 18 equations in 17 unknowns) and **main2B** (P0 = 0:
e3_3 = -(g s + 4 s^2)/4 substituted; 19 equations in 17 unknowns). main = main2A u main2B as solution sets; with
e24 and e32, ET0 = e24 u e32 u main2A u main2B. Locally: main2B on the generic line `[1]` in 0.5 s; main2B on the
plane and main2A on the generic line passed 3 GB in 2.7-4.4 min (weighted degree 17-23, 47-71k pairs): unfinished,
hence the cluster. An alternative to ET0P's main chart, run in parallel; whichever closes first decides it.

    P=65521; OUT=../out/M88/ET0b_$P; mkdir -p $OUT
    OMP_WAIT_POLICY=PASSIVE sbatch -p mit_preemptable -c 4 --mem=8G -t 00:30:00 -J M88-et0gen2-$P -o $OUT/gen.slurm.out \
      swarm/ORCH/cluster/shell_job.sbatch M88 "bash swarm/M88/cluster/gen_et0.sh $P $OUT"
    for T in et0m2A_plane_w et0m2B_plane_w; do
      OMP_WAIT_POLICY=PASSIVE MSOLVE_VER=master sbatch -p mit_preemptable -c 16 --mem=380G -t 2-00:00:00 \
        -J M88-$T-$P --dependency=afterok:<the generator job> -o $OUT/$T.slurm.out \
        swarm/M84/cluster/msolve_ckpt.sbatch $OUT/${T}_$P.ms $OUT $T 3600 -g 2 -l 44 -m 300
    done

(A new OUT directory, so that ET0GEN's files stay as they were.) main2B is expected to be the lighter one (e3_3 is
a function of (g, s) there, as in e24 / e32; 380 GB is generous for it, 128 GB would do). Answers as in ET0P: both
`[1]` (with e24, e32) = ET0 `[1]` at 65521; then the same at 65519. **Priority.** Medium-high: after ET0P's four
jobs if the memory quota binds.

## T3 (scope added 25 Nov): W11GEN3, W11S2, W11ALL (submit together; step 1 prices, it does not gate)

**What.** (AX)(i) at nominal stage 11 on all (h0, g0, s0) with h0 g0 s0 != 0, mod p (Route D at stage 11), beside a
second plane in another direction. T1 closed the plane h0 = 3 in 3-6 min under 5 GB (line-to-plane factor ~90 in
time, ~20 in memory). `swarm/M88/cluster/gen3.sh P OUT` exports the stage-11 conditions with h0, g0, s0 all
symbolic (qexp via exp60.py, 72 s locally), builds:
- M60's three-parameter core mod P (core60.py --order lin, (h0, g0, s0) = (t, u, v); all 22 pivots are monomials in
  h0, g0, s0, so the guards are h0 g0 s0; 52 polys, max degree 34) and from it, by substitution (spec60.py), the
  calibration plane (3, a, b) and line (3, 2a - 7, 2 + 11a) of the same formulation; inputs in the weights
  (s1v, nr2, nr3, ni2, ni3) = (3, 2, 4, 3, 5) (M60's covering vector of this core; on the calibration line it beats
  x2 (6,4,8,6,10) and the plane vector (2,1,3,2,5): 1.8 s against 3.6 s and 2.2 s, master, 4 threads, 65521):
  `w11all_P.ms` (1.23 M terms, 36.8 MB), `w11allp_P.ms` (472 k terms), `w11alll_P.ms` (122 k terms);
- step 1 as T1 (core60 directly on the plane from the same export): the plane (t, u, 2) and its in-plane line
  (3 + 5t, 2t - 7, 2), weights (2,1,3,2,4) (M60's vector for s0 = 2): `w11s2_P.ms`, `w11s2l_P.ms`.
It lints the five inputs and checks their sha256 against the workstation's (table; exit 1 on a difference). The
raw export hashes to 5ea8f2d269ec9035...; lint warns on one exact duplicate row per input (harmless).

| P | w11all | w11allp | w11alll | w11s2 | w11s2l |
|---|---|---|---|---|---|
| 65521 | 2e0d72b8faac39f0... | 842fc11e60b1b2e3... | 0897fd379453df31... | aa262267b16aac1b... | 43b9711c7266d4e3... |
| 65519 | 99d7d4b05a89baf7... | 17352d7766476bda... | e95d82b627efd366... | 83ffb0cd97e8f94c... | 48fd88d4bf94280d... |

### W11GEN3 (first, per prime): generator and the two calibration lines

    for P in 65521 65519; do
      OUT=../out/M88/T3_$P; mkdir -p $OUT
      OMP_WAIT_POLICY=PASSIVE sbatch -p mit_preemptable -c 16 --mem=32G -t 01:00:00 -J M88-gen3-$P -o $OUT/gen.slurm.out \
        swarm/ORCH/cluster/shell_job.sbatch M88 "bash swarm/M84/cluster/with_master.sh qslib/cluster/gen_solve.sh \
          -g 'bash swarm/M88/cluster/gen3.sh $P $OUT' -G g2 -l 44 -m 300 -t 1200 -j 16 -o $OUT/lines -- \
          $OUT/w11alll_$P.ms $OUT/w11s2l_$P.ms"
    done

Expected: generator about 5 min (export, the 3-parameter core about 2 min, under 3 GB); both lines `[1]` in seconds
(locally, master, 4 threads: w11alll 1.8 s / 0.09 GB at both primes; w11s2l 4.4 s / 0.27 GB at 65521).

### W11S2 (step 1, per prime, afterok W11GEN3 of P): the plane s0 = 2, as T1

    for P in 65521 65519; do
      OUT=../out/M88/T3_$P
      OMP_WAIT_POLICY=PASSIVE MSOLVE_VER=master sbatch -p mit_preemptable -c 16 --mem=128G -t 2-00:00:00 \
        -J M88-w11s2-$P --dependency=afterok:<W11GEN3 job of P> -o $OUT/w11s2.slurm.out \
        swarm/M84/cluster/msolve_ckpt.sbatch $OUT/w11s2_$P.ms $OUT w11s2 3600 -g 2 -l 44 -m 300
    done

Expected (heuristic): like T1's plane (minutes, about 5 GB); 128 GB is generous. Answer `[1]` at P: no invariant
stage-11 jet over s0 = 2 and any (h0, g0) with h0 g0 != 0, mod P (CLAIM). Its time against T1's says whether the
plane cost holds away from h0 = 3.

### W11ALL (step 2, both primes at once, afterok W11GEN3 of P): the three-parameter run and its calibration plane

    for P in 65521 65519; do
      OUT=../out/M88/T3_$P
      OMP_WAIT_POLICY=PASSIVE MSOLVE_VER=master sbatch -p mit_preemptable -c 32 --mem=380G -t 2-00:00:00 \
        -J M88-w11all-$P --dependency=afterok:<W11GEN3 job of P> -o $OUT/w11all.slurm.out \
        swarm/M84/cluster/msolve_ckpt.sbatch $OUT/w11all_$P.ms $OUT w11all 3600 -g 2 -l 44 -m 300
      OMP_WAIT_POLICY=PASSIVE MSOLVE_VER=master sbatch -p mit_preemptable -c 16 --mem=128G -t 2-00:00:00 \
        -J M88-w11allp-$P --dependency=afterok:<W11GEN3 job of P> -o $OUT/w11allp.slurm.out \
        swarm/M84/cluster/msolve_ckpt.sbatch $OUT/w11allp_$P.ms $OUT w11allp 3600 -g 2 -l 44 -m 300
    done

- Up to three 48 h segments per prime for `w11all` (resubmit the same command with afternotok; restores need the
  same CPU type: pin the nodes of the first segment's type). Images every hour, as large as msolve's memory.
- **Size.** Heuristic: the third parameter costing like the second (x90 time, x20 memory) gives about 8 h and 100 GB
  at -m 300; costing like (ii-a)'s second (x600-700, x70) gives 55-65 h and about 340 GB. So 380 GB may be tight: if
  a segment is OOM-killed (or its peak passes about 300 GB), restart it from scratch on a 1-1.5 TB node with
  `--mem` near the node's size (an image restore is fine on the same CPU type). 32 cores: the linear algebra
  dominated T1's plane-size runs; PASSIVE keeps the update step cheap at high thread counts (W11H3T).
- `w11allp` (the plane h0 = 3 cut out of the three-parameter core, same weights): the calibration of this
  formulation against T1's plane (334 s, 4.8 GB); expected minutes and under 20 GB.

**Answers and meaning.**
- `w11all` `[1]` at P: no invariant stage-11 jet (qexp's L = 11 conditions, M60's core) over any (h0, g0, s0) with
  h0 g0 s0 != 0, over the closure of F_P (CLAIM; -l 44 at a prime in (2^15, 2^16): a unit is sound; the Kummer
  substitution keeps a `[1]`, 7ec0b7a5). At both primes: (AX)(i) at stage 11 mod p off h0 g0 s0 = 0. With T2 (ET0,
  h0 = 0 at stage 10) all of (i) mod p except g0 = 0 (and s0 = 0, outside (i)). The guard loci are separate
  statements. Not exact (Route D has no route to Q).
- A non-unit basis: not sound under -l 44; rerun with -l 2. A true non-unit = exceptional parameters mod P: eliminate
  to (h0, g0, s0) (-e 6, `--elim-drl` set explicitly) and test the exceptional set one stage higher (COMMON.md).
- No answer after three segments: the profile (f4prof.py) is the price; then what a fourth direction or stage 12
  would cost (brief).
- The calibration plane and W11S2: `[1]` expected; their times calibrate the formulation and the direction.

**Please return** per job: the driver's segment lines (host, CPU, binary sha256, Elapsed, Maximum resident, images),
the answer head, the last 100 lines of `<tag>.log`, and `python3 swarm/M88/cluster/f4prof.py <tag>.log` (small);
for W11GEN3 the gen_solve log (raw sha256, input hashes "OK", the two lines' answers and times).

**Priority.** High (the user's go, 25 Nov): W11GEN3, then W11S2, W11ALL (both primes) and w11allp at once.
