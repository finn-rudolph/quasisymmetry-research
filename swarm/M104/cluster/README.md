Last updated 2026-11-26 16:25 by lane M104 (Claude Opus 5.5)

# M104 cluster requests

All commands from the root of the orchestrator's checkout of branch `swarm` (`rules/CLUSTER.md`); `../out/...` is
`~/orcd/scratch/orch/out/...`. msolve master (the default build); the drivers set `OMP_WAIT_POLICY=PASSIVE`. Every
answer here is calibration: a `[1]` duplicates a statement already decided mod p in another weighting (Kummer
substitution, K70; sound for `[1]`, fact 7ec0b7a5; `-l 44` at a prime in (2^15, 2^16) is sound for `[1]`). What is
read is time, peak memory and the F4 profile. An unexpected non-unit answer contradicts a decided statement: report
it at once (it is not sound under `-l 44`; rerun that input with `-l 2`).

Weights: "x1" = the input's own unknown weights, "x2" = those doubled (unknowns squared once more), "gk" = the guard
(Rabinowitsch) variables `zg*` substituted by their k-th powers; the parameters keep weight 1. All inputs were made
and linted on the workstation (26 Nov 15:0x; (i)'s plane inputs carry M60's two exact duplicate rows, lint warns,
harmless); the generators below check every sha256 and exit 1 on a difference (then nothing is solved).

## P1: (i)'s plane h0 = 3 in five weightings, both primes (minutes each)

**What.** (AX)(i) at stage 11 on the plane h0 = 3 (M88's W11H3 input, `swarm/M88/cluster/gen.sh`, read-only), in the
weightings x1 (the W11H3 input itself, the same-node baseline), x1 g4, x2, x2 g2, x2 g4, in W11H3's mode (`-G g2 -l
44 -m 300`, 16 threads). One job per prime; 65519 is the repeat of the decisive comparison (single plane timings vary
1.6x between nodes, K60).

    for P in 65521 65519; do
      OUT=../out/M104/P1_$P; mkdir -p $OUT
      sbatch -p mit_preemptable -c 16 --mem=64G -t 06:00:00 -J M104-p1-$P -o $OUT/p1.slurm.out \
        swarm/ORCH/cluster/shell_job.sbatch M104 "qslib/cluster/gen_solve.sh -g 'bash swarm/M104/cluster/p1_gen.sh \
          $P $OUT' -G g2 -l 44 -m 300 -t 3000 -j 16 -o $OUT -- $OUT/w11h3_$P.ms $OUT/w11h3_${P}_x1g4.ms \
          $OUT/w11h3_${P}_x2.ms $OUT/w11h3_${P}_x2g2.ms $OUT/w11h3_${P}_x2g4.ms; rc=\$?; for f in $OUT/w11h3_*.log; do \
          python3 swarm/M88/cluster/f4prof.py \$f --bin 60 > \${f%.log}.f4prof.txt; done; exit \$rc"
    done

`p1_gen.sh` runs `gen.sh` (which checks the x1 plane's sha256: 83fe8365... at 65521, f85dbd2e... at 65519), then
`prof104.py --rekummer` for the four variants, lints them and checks their sha256:

| prime | x1 g4 | x2 | x2 g2 | x2 g4 |
|---|---|---|---|---|
| 65521 | cdc4b245... | b29a524b... | 426c2fb1... | 5aea176a... |
| 65519 | a0481e5f... | ec967a59... | 722422c8... | 8d8e678c... |

(full hashes in `p1_gen.sh`; tested on the workstation 26 Nov 15:0x at 65521 from a directory holding only
M88's raw export: rc 0, gen.sh's and all four variant hashes OK).

**Resources.** 16 cores, 64G, 6 h, mit_preemptable (generator about 3 min, W11H3L's; each target 3-10 min expected,
3000 s timeout each, five targets: at most 4.2 h). No checkpointing needed.

**Expected answer and meaning.** Five `[1]` per prime. Reference: W11H3 (x1, the same input and flags): 338 s /
4.8 GB at 65521 (node3405), 194 s at 65519 (node3801). On the h0 = 3 line (workstation, 4 threads, `-m 0`): x1 27 CPU
s, x1 g4 13, x2 23, x2 g4 8 (0.44 -> 0.07 GB).
- x2 g4 (or x1 g4, x2 g2) clearly faster than x1 on the same node at both primes (more than 1.6x): the guard weight
  carries to this plane; the brief's P3 follows.
- All within 1.6x of x1: no plane gain on (i); the line gain did not transfer (then P2 decides alone).
- A weighted form slower than x1 at both primes: the guard weight hurts on this plane (as on ET0's line).

**Please return** per prime: `p1.slurm.out` (gen_solve's per-target lines: sha256, lint, answer, seconds, GB; the
generator's hash lines) and the five `w11h3_*.f4prof.txt` (small; into `rounds/R11/cluster_out/M104_P1/`).

**Priority.** High (deliverable 1; minutes of cluster time).

## P2: Z_0's plane at x2 g2 (65521), an A/B against Z0W

**What.** M97's Z_0 plane (core + F1..F4, (h, s) symbolic, five unknowns squared: Z0W's input
`../out/M97/in/z0_65521_Z0_w2.ms`, sha256 2644417c...) with the two guard variables zg0, zg1 also squared (x2 g2), under
the same driver and flags as Z0W's 65521 job 30604475 (`[1]` in 1 h 56, 6932 s, 122.5 GiB msolve peak, node5900-c1).
On the h = 3 line x2 g2 was 2.9x faster in CPU and used half the memory of x2; on the generic line h = 1234 + 567 s
x2 g2 closed in 35 s / 1.33 GB where x1 and x2 were unfinished at 2.6 GB (`swarm/M104/PRIOR_ART.md`).

    # 1. the input (hash-checked; rebuilds Z0W's source with Z0GEN's command if it is gone)
    mkdir -p ../out/M104/in
    sbatch -p mit_preemptable -c 2 --mem=8G -t 00:30:00 -J M104-p2gen -o ../out/M104/in/p2gen.slurm.out \
      swarm/ORCH/cluster/shell_job.sbatch M104 "bash swarm/M104/cluster/p2_gen.sh ../out/M97/in ../out/M104/in"
    # 2. the plane (afterok 1)
    OUT=../out/M104/P2_65521; mkdir -p $OUT
    sbatch -p mit_preemptable -c 32 --mem=192G -t 2-00:00:00 -J M104-p2-65521 --dependency=afterok:<job 1> \
      -o $OUT/z0g.slurm.out \
      swarm/M84/cluster/msolve_ckpt.sbatch ../out/M104/in/z0_65521_Z0_w2g2.ms $OUT z0g 10800 -g 1 -l 44 -m 2000

`p2_gen.sh` checks the source against `swarm/M97/cluster/z0_inputs.sha256`, writes the x2 g2 form with
`prof104.py --rekummer --w zg0=2,zg1=2`, lints it and checks its sha256 (366b7bb9cd7a0e6b8669432414f9b96c6767ad68c31894aac563051f3f5dac8d;
tested on the workstation 26 Nov 15:04: rc 0, lint clean, both hashes OK).

**Resources.** 32 cores, 48 h, mit_preemptable, checkpoints every 3 h as Z0W. Memory 192G instead of Z0W's 128G: Z0W's
batch step peaked at 129-134 GB against its 128G limit, so a variant that needs a little more must not die on the
limit (the limit does not change msolve's computation; if 192G delays the start, 160G is fine). Delete
`z0g.ckpt/` after the run.

**Expected answer and meaning.** `[1]` (Z_0 mod 65521 is decided, M97). Read the time and the peak against Z0W's
6932 s / 122.5 GiB (same prime, same flags, same thread count; other node):
- clearly faster (under about 4300 s, i.e. beyond the 1.6x node spread) or clearly less memory (under about 80 GiB):
  the guard weight carries to Z_0's plane. Then a 65519 twin may beat M97's x2 twin there (the orchestrator decides),
  and P3 follows.
- within 1.6x: no decisive plane gain; I would then ask for a same-node pair (x2 and x2 g2 in one gen_solve job) to
  settle the sign.
- slower or OOM at 192G: the guard weight hurts on this plane; report the degree reached (F4 profile).

**Please return** `z0g.slurm.out`, the driver's per-segment lines (host, CPU, Elapsed, Maximum resident), the answer
head, and `python3 swarm/M88/cluster/f4prof.py $OUT/z0g.log > $OUT/z0g.f4prof.txt` (into
`rounds/R11/cluster_out/M104_P2/`); for the comparison also Z0W's profile if it exists
(`../out/M97/Z0W_Z0_w2_65521/z0w.log`, same command).

**Priority.** High (deliverable 1; the decisive plane A/B, about 2 h).

## ETL: the calibration tool on ET0's generic line (deliverable 2; locally above 3 GB)

**What.** ET0 (E_T on h0 = 0, M88's full weighted formulation, guard z) on the generic line (g, s) = (5 + 3t, 2 + 7t),
weights WP: M88/ET0L's target (`[1]` in 340 s / 3.4 GB at 16 threads, job 30476310). On the workstation it was
killed at 3 GB after 6 min (M88 NOTES 09:31). `swarm/M104/cal104.py` runs every pair of scale k in {1 (WP), 2 (x2,
lambda* = 2 for ET0)} and guard weight g in {1, 2, 4, median unknown weight}: 7 variants, ET0L's mode. On the line
s = 2 (workstation, `-m 300`): WP z1 568 CPU s, WP z4 800, x2 529, x2 z2 unfinished at 300 s (PRIOR_ART.md).

    OUT=../out/M104/ETL_65521; mkdir -p $OUT
    sbatch -p mit_preemptable -c 16 --mem=64G -t 08:00:00 -J M104-etl -o $OUT/etl.slurm.out \
      swarm/ORCH/cluster/shell_job.sbatch M104 "bash swarm/M104/cluster/etl.sh $OUT 16"

`etl.sh` checks the input's sha256 (04445ffc...; rebuilds it with M88's `gen_et0.sh` if it is gone) and runs
`cal104.py ... --grid --scales 1,2 --guards 1,2,4,M --mode g2 --pairs 300 --threads 16 --timeout 3000 --cap 60
--slack 3` (a variant is stopped at 3x the best wall time so far and reported unfinished).

**Resources.** 16 cores, 64G, 8 h, mit_preemptable (expected 0.5-2 h: 7 runs of 3-17 min; the slack cuts the slow
ones).

**Expected answer and meaning.** Seven `[1]` or unfinished ('>' at 3x the best). The table (wall, CPU, GB, closing
degree, zero reductions) in `etl.slurm.out`, JSON lines in `$OUT/results.jsonl`.
- k = 2 faster than k = 1 at g = 1: lambda* predicts ET0's scale, and ET0's plane (M88's et0_plane_w, running at WP)
  might gain from x2 (a note for the orchestrator, not my question).
- g = 1 best at both scales: the guard weight hurts on ET0's generic line as on s = 2 (the exception to the rule
  stands on two lines); g > 1 best: the s = 2 line was not representative.

**Please return** `etl.slurm.out`, `results.jsonl` and the `*.f4prof.txt` files (small; into
`rounds/R11/cluster_out/M104_ETL/`).

**Priority.** Medium (deliverable 2; about an hour of 16 cores).

## P3: (ii-a)'s chart-AN plane at x2 with the guard zt weighted 4 and 8 (65521)

**Why now.** P1 answered (JOBS OUT 11-26 15:47): on (i)'s plane the guard weight carries: x2 g4 `[1]` in 806 CPU s /
2.7 GB against x2 g1's 6464 s / 12.9 GB (8x, 4.8x) and the baseline x1 g1's 1611 s / 4.4 GB (2.0x, 1.6x), both
primes alike. On (ii-a)'s generic lines l1 and l2 (workstation, master, 4 threads, `-m 300`; `runs/cal_iia_l1.txt`,
`runs/cal_iial2.txt`) at x2: zt weight 1 / 2 / 4 / 8: 393 / 544 / 304 / 246 CPU s, 2.46 / 1.46 / 0.86 / 0.42 GB.

**What.** M52's/M61's chart AN of (ii-a)'s first target on the (h0, g0)-plane at x2 = (4,8,2,2,4) (M61/IIA10W's and
M84/MPLANE's input `iiaW_65521_AN.ms`, sha256 8b94098f...), with the Rabinowitsch variable zt -> zt^4 and zt -> zt^8.
Reference: MPLANE at 65521 (x2, zt weight 1, master, the same flags): `[1]` in 7 h 22, 183 GB peak (node5203); at
65519 6 h 09, 185 GB.

    # 1. the inputs (M61's gen.sh, then prof104.py --rekummer; every sha256 checked)
    OUT=../out/M104/P3_65521; mkdir -p $OUT
    sbatch -p mit_preemptable -c 2 --mem=8G -t 00:30:00 -J M104-p3gen -o $OUT/p3gen.slurm.out \
      swarm/ORCH/cluster/shell_job.sbatch M104 "bash swarm/M104/cluster/p3_gen.sh $OUT"
    # 2. the two planes (afterok 1), each under the checkpointing driver, as MPLANE's flags
    for G in 8 4; do
      sbatch -p mit_preemptable -c 16 --mem=192G -t 2-00:00:00 -J M104-p3-g$G --dependency=afterok:<job 1> \
        -o $OUT/an_g$G.slurm.out \
        swarm/M84/cluster/msolve_ckpt.sbatch $OUT/iiaW_65521_AN_x2g$G.ms $OUT an_g$G 10800 -g 2 -l 44 -m 300
    done

`p3_gen.sh` runs M61's `gen.sh 65521 $OUT` (core f45b0a4a... checked there; the x2 plane 8b94098f... checked here),
writes the two variants with `prof104.py --rekummer --w zt=4` / `zt=8`, lints them and checks their sha256
(x2 g4 795a9829..., x2 g8 9492698d...; full hashes in the script). Tested on the workstation 26 Nov 15:4x from an
empty directory: rc 0, all hashes OK.

**Resources.** 16 cores, 192G, 48 h each, mit_preemptable; checkpoints every 3 h (images up to the run's peak; if the
lines' memory ratio carries, 30-80 GB). The x2 g1 run peaked at 183-185 GB, so 192G covers the case of no gain; a
run killed for memory at 192G is itself the answer "no memory gain" (report the degree reached). Delete
`an_g*.ckpt/` after the runs.

**Expected answer and meaning.** `[1]` (the chart-AN plane is decided at both primes: M61/IIA10W, M84/MPLANE).
- peak well below 183 GB (under about 100 GB) and/or time below about 4.5 h (beyond the 1.6x node spread): the guard
  weight carries to (ii-a)'s plane as to (i)'s; it then belongs in every plane request (K70 rewrite), and g8 against
  g4 says whether the line's ranking holds on the plane.
- about the same as MPLANE: the plane gain did not transfer here (the line gain was 1.6x CPU, 5.9x memory).

**Please return** per run: `an_g*.slurm.out`, the driver's per-segment lines (host, CPU, Elapsed, Maximum resident),
the answer head, and `python3 swarm/M88/cluster/f4prof.py $OUT/an_g$G.log > $OUT/an_g$G.f4prof.txt` (into
`rounds/R11/cluster_out/M104_P3/`); MPLANE's 65521 profile for comparison if it exists.

**Priority.** High (deliverable 1's P3, triggered by P1's gain; hours of 16 cores).

## Q2L: the calibration tool on lines of M77's Q2PLANE (deliverable 5)

**Why.** P1 and P2 showed the guard weight carrying to planes (2.4-8x CPU, 2.6-4.8x memory). M77's Q2PLANE (the
second-order system, h0 and g0 symbolic, 48 unknowns, 111 equations, guard tg, DRL) has run since 23 Nov: at 65519
it was killed at 380G after 14 h in degree 9 (a 1.3M x 6.9M matrix) and continues at 740G (30605491). Its line
h0 = 1 died at 2.5 GB in DRL on the workstation. No covering weight vector exists in 1..6 (`wsearch104.py`: at best
32 of 48 unknowns uncovered, `runs/wsearch_q2plane.txt`; like E_T, K63), so the candidates are the uniform scales
(lambda* = 3 at DRL) and the guard weight.

**What.** `cluster/q2l.sh` rebuilds Q2PLANE's input with M77's generator (q2build.py + q2ms.py, about 1 min; sha256
591c2339... = Q2PLANE's target, checked) and runs `cal104.py` on it restricted to two lines, M77's h0 = 1 and a random
generic line: scales 1 (DRL), 2, 3 at tg weight 1, then tg weights 1, 2, 4, 8 (doubled while the heaviest is best)
at the best scales; `-g 1 -l 44`, no pair cap (Q2PLANE's flags); 3x slack, 3000 s and 150 GB per variant.

    OUT=../out/M104/Q2L_65521; mkdir -p $OUT
    sbatch -p mit_preemptable -c 16 --mem=190G -t 20:00:00 -J M104-q2l -o $OUT/q2l.slurm.out \
      swarm/ORCH/cluster/shell_job.sbatch M104 "bash swarm/M104/cluster/q2l.sh $OUT 16"

Tested on the workstation with `DRY=1` (no msolve runs): rc 0, hash OK, the 12 variants written
(`runs/q2l_dry_test.txt`).

**Resources.** 16 cores, 190G, 20 h, mit_preemptable. Expected: minutes to hours per variant; worst case (nothing
finishes) about 10 h of slack-limited runs.

**Expected answer and meaning.** A table per line (`q2l.slurm.out`, `results.jsonl`, `*.f4prof.txt`).
- A weighted variant `[1]` on the generic line (a CLAIM `[1]` at 65521 on that line, sound under `-l 44`): then I
  write a weighted Q2PLANE request at the pick (`cal104.py --write`), to run next to the DRL one.
- Nothing finishes in 3000 s / 150 GB: Q2's lines are not cheap in any of these weightings; the DRL plane run stays
  the only route (report the degrees reached).

**Please return** `q2l.slurm.out`, `results.jsonl` and the `*.f4prof.txt` (into `rounds/R11/cluster_out/M104_Q2L/`).

**Priority.** Medium (deliverable 5; a long-running plane may profit).
