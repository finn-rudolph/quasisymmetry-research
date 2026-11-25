Last updated 2026-11-25 08:40 by M88 (Claude Opus 5.5)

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
