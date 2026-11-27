Last updated 2026-11-26 20:16 by the I95 checker (Claude Opus 5.5)

# I95 cluster requests (the checker of R11 I95; report `swarm/M88/review/I95_CHECK.md`)

For the orchestrator to submit (the checker submits nothing). All commands from the root of the orchestrator's
checkout of branch `swarm` after this diff is committed and pulled; `../out/M88/...` is
`~/orcd/scratch/orch/out/M88/...`. msolve master through `shell_job.sbatch` (it puts the node's admitted build on
PATH). Generator: `bash swarm/M88/review/i95_gen.sh P OUT` (exact export, about 30 s, under 2 GB; then core60, ms60,
`i95_line.py`; lint; it compares the sha256 of its six inputs (four `.ms`, two `.sing`) with the workstation's and
exits 1 on a difference, so gen_solve exits 2 and nothing is solved). Everything decided mod p is a CLAIM.

The generic line of both requests: g0 = 44669 + 3566 T, s0 = 34119 + 19859 T in the plane h0 = 0 (the same integers
at both primes; drawn with seed 9595); I95CTL also uses the axis-parallel line g0 = T, s0 = 34119. Guard row
zg0 (g0 s0)^2 - 1 (g0 s0 != 0 on the line).

| P | `ctl9g_P.ms` (control, axis line) | `ctl9_P.ms` (control, generic line) | `l11wp_P.sing` (stage 11, Singular wp) | `ctl9wp_P.sing` (control, Singular wp) |
|---|---|---|---|---|
| 65521 | 83be3cbcba8c1f17... | 612136ec63b07975... (25 rows, 12 variables) | 50b6fe6d47eb80aa... (71 rows, 16 variables) | 39cfcbf524829f9f... |
| 65519 | 32fcf88f6631253f... | c58b1ba2e48043dc... | 309149f407c33e5a... | 293c6ccaed13d745... |

## I95CTL: the positive control (stage <= 9 on a line of h0 = 0, exact)

**What.** `core60 --stages 5,6,7,8,9` on the plane (0, t, u) (8 monomial pivots, guards g0, s0; 24 rows in 10
unknowns), restricted to the axis-parallel line g0 = T, s0 = 34119 (`ctl9g`, degree 10 in T) and to the generic line
above (`ctl9`, degree 15 in T), DRL without weights (the Kummer form multiplies every solution by
prod w = 5443200 on these ten unknowns and cannot serve as a non-unit control, K70), msolve `-g 2 -l 2 -m 2000`.

    for P in 65521 65519; do
      OUT=../out/M88/I95_$P; mkdir -p $OUT
      sbatch -p mit_preemptable -c 16 --mem=190G -t 24:00:00 -J M88-i95ctl-$P -o $OUT/ctl.slurm.out \
        swarm/ORCH/cluster/shell_job.sbatch M88 "qslib/cluster/gen_solve.sh \
          -g 'bash swarm/M88/review/i95_gen.sh $P $OUT' -G g2 -l 2 -m 2000 -t 40000 -j 16 -o $OUT/ctl -- \
          $OUT/ctl9g_$P.ms $OUT/ctl9_$P.ms"
    done

**Resources.** 16 cores, 190 GB, 24 h, mit_preemptable (two targets of at most 40000 s each). Locally (2 threads):
the generic line with `-m 300` was killed at the 3 GB cap in F4 degree 9 after 7 min; the axis line with `-m 300`
crawled in degree 9 (300-pair rounds, about 17000 pairs pending; stopped after 8 min), with `-m 2000` it reached
degree 9 in 2 min and was killed at the 6 GB cap after 13 min inside its first degree-9 round (2001 pairs, matrix
18404 x 39223, 285 new elements). The size of the answer is unknown.

**Expected answer** (each target). A non-unit basis (BASIS, finite vdim most likely): the line meets M70's curve C0,
over which stage-9 jets exist (M64's count: stage <= 9 is empty over a generic point of h0 = 0 and non-empty over a
curve). It shows that this core keeps points at stage 9. A `[1]` at either prime contradicts the curve C0 and **stops
the use of the plane fact** (fact "(AX)(i) at stage 11 on the plane h0 = 0 (M88 referee, confirmed)"): report it to
the orchestrator. No answer: unfinished, not a result.

## I95SING: Singular on the stage-11 line (second engine)

**What.** The 70 rows of the stage-11 plane core on the same line, not Kummer-substituted, Singular `std` in the
ordering wp(level weights) (zg0 and T weight 1), through `qslib.singular.run` (fail-closed); then the same for the
control script (expected non-unit). Singular is single-threaded.

    for P in 65521 65519; do
      OUT=../out/M88/I95S_$P; mkdir -p $OUT
      sbatch -p mit_preemptable -c 2 --mem=32G -t 48:00:00 -J M88-i95sing-$P -o $OUT/sing.slurm.out \
        swarm/ORCH/cluster/shell_job.sbatch M88 "bash swarm/M88/review/i95_gen.sh $P $OUT && \
          python swarm/M88/review/i95_sing.py $OUT/l11wp_$P.sing 165000"
    done

(and, as a second pair of jobs with `-J M88-i95singctl-$P -o $OUT/singctl.slurm.out` and OUT=../out/M88/I95SC_$P,
the same command with `ctl9wp_$P.sing` in place of `l11wp_$P.sing`.)

**Resources.** 2 cores, 32 GB, 48 h, mit_preemptable (a preemption restarts it from scratch; there is no
checkpoint). Locally at 65521 nothing finished: on this line `std` and `slimgb` in wp no answer in 1500 s, `std` in dp
on msolve's own Kummer-form input none in 1600 s; on the axis line g0 = T, s0 = 34119 `std` in wp none in 3500 s; all
under 0.7 GB. msolve on the Kummer form of the same rows takes 2.4 s (65521) and 6.0 s (65519).

**Expected answers.** `l11wp`: `values {'unit': '1', 'size': '1', 'dim': '-1'}` at both primes (agrees with msolve's
`[1]` on this line, 2.4 s). `ctl9wp`: `unit 0` (dim 0 expected). A non-unit `l11wp` is a disagreement of the engines:
stop, report, and the plane fact goes back to the orchestrator.

**Please return** per job: the slurm log (generator hashes "OK", the answer lines), copied by
`swarm/ORCH/cluster_out.py` into `rounds/R11/cluster_out/M88_I95*/`.
