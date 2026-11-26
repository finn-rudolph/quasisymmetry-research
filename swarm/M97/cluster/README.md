Last updated 2026-11-26 12:17 by M97 (Claude Opus 5.5)

# M97 cluster requests

All commands from the root of the orchestrator's checkout of branch `swarm` (`rules/CLUSTER.md`); `../out/M97/...` is
`~/orcd/scratch/orch/out/M97/...`. msolve master (the default build). Everything decided mod p is a CLAIM; a `[1]`
holds off the guard loci h s = 0 and kappa_6 = 0 only (Rabinowitsch variables zg0, zg1 in every input).

The inputs come from `swarm/M97/gen_z0.py` (M40's stage-9 model at g = 0 with (h, s) symbolic, `prior/z0_build.py`,
about 35 s and under 2 GB; the 6-equation core of `prior/z0lib.py` in e3_1, e3_2, e3_3, e4_2, e4_4, hh, ss; M63's
F1..F4 composed in; guards hh*ss and kappa_6). It checks every file it writes against
`swarm/M97/cluster/z0_inputs.sha256` and exits 2 on a difference (then nothing downstream may run). The hashes were
made on the workstation (11-26 11:4x, from an empty directory); L, V, Z0, F1F2 equal the prior-art check's
(`prior/z0_ideal_inputs.txt`). All 16 inputs pass `python -m qslib.msolve lint` clean.

| input | equations / variables | bytes | expected |
|---|---|---|---|
| `z0_P_Z0.ms` | core + F1..F4: 10 in 7 (+2 guards) | 696 k | `[1]` |
| `z0_P_F1F2.ms` | core + F1 + F2: 8 in 7 (+2) | 380 k | `[1]` |
| `z0_P_L.ms` | core + random line a hh + b ss = c: 7 in 7 (+2) | 200 k | finite, non-empty |
| `z0_P_F1.ms` | core + F1: 7 in 7 (+2) | 240 k | finite, non-empty |
| `z0_P_V.ms` | core + e3_3 (q + 4hs = 0): 7 in 7 (+2) | 200 k | finite (maybe empty) |
| `z0_P_Z0_w2.ms`, `z0_P_F1F2_w2.ms` | Z0, F1F2 with e3_1, e3_2, e3_3, e4_2, e4_4 -> squares (Kummer, K70) | 755 k, 413 k | `[1]` |

Calibration on the workstation (msolve master, 4 threads, `-g 1 -l 44`, 65521, the h-line h = 3, s symbolic, guards
s kappa_6; `gen_z0.py --h0 3`): F1F2 `[1]` in 13.9 s, 1.0 GB; Z0 `[1]` in 14.0 s, 1.0 GB; weighted x2 (unknowns
squared): F1F2 8.0 s, Z0 7.8 s, 1.5 GB each. The curve itself on that line: 2311 points (solve mode, 78 s, 3.7 GB),
none with any of F1..F4 zero (`eval_s1.py`). The plane is the second parameter: other planes of (AX) cost 90-470x a
line in time and 20-60x in memory (M88 T1, M61's IIA10W), i.e. perhaps 0.5-2 h and 20-60 GB here, but that is a
guess (heuristic): the plane forms exceeded 3 GB within 85 s locally.

## Scheduling under the memory limit (26 Nov 12:17, after Z0 65521 OOM at 128G in degree 18)

Ranking for the 380G slots: (1) Z0_w2 at 65521 and Z0 at 65521 (the two forms of the deliverable, to learn which one
progresses: both were [1] on the h = 3 line, the weighted 1.8x faster); (2) the 65519 twin of whichever reaches a
higher degree first (or both, if room); (3) the F1F2 forms last (F1F2 contains fewer equations: if Z0 does not fit,
F1F2 is unlikely to fit better). Keep Z0C's F1 job (the zero-dimensional route S1 = C n {F1 = 0}) running: if it
finishes, eval_s1.py decides Z_0 at that prime without any plane. Not requested: Singular over F_p(h) (h-lines over
F_p(h)): it gives only "no common zero for all but finitely many h" without the list of exceptional h (Singular does
not log the denominators it divides by), and its coefficient growth is likely worse than the plane; the S1 route is
the complete zero-dimensional alternative. The cheap fallback is the census Z0CEN below (K54 reading).

## Z0GEN

**What.** The inputs, one job per prime, into `../out/M97/in/`.

    for P in 65521 65519; do
      mkdir -p ../out/M97/in
      sbatch -p mit_preemptable -c 2 --mem=8G -t 00:30:00 -J M97-z0gen-$P -o ../out/M97/in/gen_$P.slurm.out \
        swarm/ORCH/cluster/shell_job.sbatch M97 "python -B swarm/M97/gen_z0.py --p $P --out ../out/M97/in \
          --tests L,V,Z0,F1F2,F1,F2,F3,F4 --hashes swarm/M97/cluster/z0_inputs.sha256 && \
          python -B swarm/M97/gen_z0.py --p $P --out ../out/M97/in --pkl ../out/M97/in/z0_$P.pkl --tests Z0,F1F2 \
          --kummer e3_1=2,e3_2=2,e3_3=2,e4_2=2,e4_4=2 --ktag w2 --hashes swarm/M97/cluster/z0_inputs.sha256"
    done

**Resources.** 2 cores, 8 GB, 30 min (about 45 s and 2 GB on the workstation). **Answer.** rc 0 and "hash OK" on
the 10 lines of each prime; rc 2 = an input differs from the workstation's: stop and tell me. **Priority.** High
(Z0P and Z0W depend on it).

## Z0P (the deliverable)

**What.** Z_0 at the ideal level: Z0 and F1F2 at both primes (4 jobs), msolve master under the checkpointing driver
(K82), `-g 1 -l 44 -m 2000` (expected answer `[1]`, primes in (2^15, 2^16): `rules/CLUSTER.md`), 32 threads, images
every 3 h.

    for P in 65521 65519; do for T in Z0 F1F2; do
      OUT=../out/M97/Z0P_${T}_$P; mkdir -p $OUT
      sbatch -p mit_preemptable -c 32 --mem=128G -t 2-00:00:00 -J M97-z0p-$T-$P \
        --dependency=afterok:<the Z0GEN job of P> -o $OUT/z0p.slurm.out \
        swarm/M84/cluster/msolve_ckpt.sbatch ../out/M97/in/z0_${P}_$T.ms $OUT z0p 10800 -g 1 -l 44 -m 2000
    done; done

Read the answer with `python -m qslib.msolve answer $OUT/z0p.answer --mode g1`. Beyond 48 h: the same command again
with `--dependency=afternotok:<id>` (same CPU type). If memory is short, start Z0 at both primes first (its `[1]` is
the deliverable; F1F2 is stronger and may be harder or easier: unknown). On an OOM at 128G: resubmit at 380G (the
driver refuses another command in the same `<outdir>/<tag>`; same command, so it resumes or restarts there).

**Resources.** 32 cores, 128 GB to start (380 GB on OOM), 48 h segments, mit_preemptable. Expected peak memory and
time: unknown (heuristic): every two-parameter form exceeded 3 GB within 85 s on the workstation; the related chart AN
of M48's C10SYM ((AX0)(i) at stage 10 on h s g_1 != 0, which a Z_0 `[1]` implies) gave no answer at 84000 s and 46 GB
(0.11.0, DRL; ea4faafd). Images up to the peak (so up to 2 x 128-380 GB per job on scratch or pool, K90).

**Answers and meaning.**
- `[1]` for Z0 at P: F1..F4 have no common zero on (AX0)'s stage-9 jets of M40's model with h s kappa_6 != 0, over
  the closure of F_P (Z_0 mod P, CLAIM). `[1]` for F1F2: already F1 = F2 = 0 has no solution there (implies Z0). At
  both primes: the deliverable (then cross-checks on slices, h = 0 separately). It also gives (AX0)(i) at stage 10
  mod P on h s g_1 != 0 in M40's model (PRIOR_ART.md, What is new), the chart C10SYM did not decide.
- A non-unit leading ideal: not sound under `-l 44`: rerun that input with `-l 2`, then (if non-unit and finite) in
  solve mode: a common zero of F1..F4, to verify in a second engine.
- No answer: record degree reached, pairs, matrix sizes and memory (the K-entry); the fallbacks are Z0W (weighted)
  and the zero-dimensional route through F1's points (Z0C's F1 jobs).

**Priority.** High (the lane's deliverable). Request all four at once; schedule as memory allows.

## Z0C (controls; route through S1 = {F1 = 0} on the curve)

**What.** Six jobs by `gen_solve.sh` (each regenerates its inputs into its own directory, hash-checked):
L in exact mode (`-G g1`, msolve's default `-l 2`), F1 and V in solve mode (in characteristic p msolve prints the
rational parametrisation).

    for P in 65521 65519; do
      for T in L F1 V; do
        case $T in L) M="-G g1";; *) M="-G solve";; esac
        OUT=../out/M97/Z0C_${T}_$P; mkdir -p $OUT
        case $T in L) EV="";; *) EV=" && python -B swarm/M97/eval_s1.py --pkl $OUT/z0_$P.pkl \
          --answer $OUT/z0_${P}_$T.ms.answer --target $T";; esac
        sbatch -p mit_preemptable -c 16 --mem=128G -t 1-00:00:00 -J M97-z0c-$T-$P -o $OUT/z0c.slurm.out \
          swarm/ORCH/cluster/shell_job.sbatch M97 "qslib/cluster/gen_solve.sh \
            -g 'python -B swarm/M97/gen_z0.py --p $P --out $OUT --tests $T --hashes swarm/M97/cluster/z0_inputs.sha256' \
            $M -m 2000 -t 84000 -j 16 -o $OUT -- $OUT/z0_${P}_$T.ms$EV"
      done
    done

The F1 and V jobs then run `eval_s1.py` on the answer (minutes): it checks that the parametrisation solves core +
target + guard equations (exit 3 otherwise) and prints, for F1..F4, kappa_6 and e3_3, at how many of the points each
vanishes (deg gcd(w, f)), and the number of points with all of F1..F4 zero. Tested on the h-line h = 3 (2311 points,
18 s locally).

**Resources.** 16 cores, 128 GB, 24 h each, mit_preemptable (unknown size; L exceeded 3 GB locally within 85 s; an
h-line of the curve, 2305-2311 points, solves in about 60 s and 2-4 GB locally).

**Answers and meaning.**
- L: a finite non-unit leading ideal; its vdim is the number of points of the curve on a generic line. A `[1]` or a
  positive-dimensional answer means a broken input or a wrong picture of the curve: stop the Z0P jobs, tell me.
- F1: finite and non-empty expected (the positive control for Z0's `[1]`: F1 alone does not cut the curve to
  nothing). Its parametrisation is the second route to Z_0: Z_0 lies in S1 = C n {F1 = 0}, and `eval_s1.py` evaluates
  F2, F3, F4 on it. "points with F1 = F2 = F3 = F4 = 0: 0" at both primes = Z_0 mod P by a second computation (not
  a second engine for the curve: same model and core). Please copy the job's stdout (`z0c.slurm.out`) into
  `rounds/R11/cluster_out/`; keep `z0_P_F1.ms.answer` on the cluster (I may need it for a factorisation).
- V: the finite set C n {q + 4hs = 0} (M96's N1; the orchestrator's request): parametrisation, on which I evaluate
  F1..F4 and (1, -1) in Pi. Empty (`[-1]`) is also an answer.

**Priority.** Medium (L and F1 at 65521 first: the controls of Z0P).

## Z0W (weighted form of Z0P)

**What.** The same as Z0P with the weighted inputs (Kummer substitution of the five unknowns by their squares, K70:
sound for a `[1]`; on the h = 3 line 1.8x faster, 1.5x memory). If Z0P has no answer, this is the next formulation;
if memory allows, run both at once (unknown which one finishes first).

    for P in 65521 65519; do for T in Z0_w2 F1F2_w2; do
      OUT=../out/M97/Z0W_${T}_$P; mkdir -p $OUT
      sbatch -p mit_preemptable -c 32 --mem=128G -t 2-00:00:00 -J M97-z0w-$T-$P \
        --dependency=afterok:<the Z0GEN job of P> -o $OUT/z0w.slurm.out \
        swarm/M84/cluster/msolve_ckpt.sbatch ../out/M97/in/z0_${P}_$T.ms $OUT z0w 10800 -g 1 -l 44 -m 2000
    done; done

**Resources, answers.** As Z0P. **Priority.** Medium-high: after Z0P's Z0 jobs; if only four 128G jobs fit, take
Z0 and Z0_w2 at both primes, then the two F1F2 forms.

## Z0CEN (fallback: h-line census at small primes, K54)

**What.** `swarm/M97/z0_census.py`: for every h0 in 1..p-1 the core at h = h0 (s an unknown, guards s and kappa_6) in
msolve's solve mode, then F1..F4, kappa_6, e3_3 on all its points over the closure of F_p at once (gcd with the
eliminant; the parametrisation is checked against the core and the guard equations first). One job per prime; it
builds its own pickle (`prior/z0_build.py`, 35 s).

    for P in 101 103 107 109 113 127 131 137 139 149 151 157 163 167 173; do
      OUT=../out/M97/Z0CEN_$P; mkdir -p $OUT
      sbatch -p mit_preemptable -c 4 --mem=8G -t 12:00:00 -J M97-z0cen-$P -o $OUT/z0cen.slurm.out \
        swarm/ORCH/cluster/shell_job.sbatch M97 "python -B swarm/M97/z0_census.py --p $P --out $OUT --threads 4"
    done

**Resources.** 15 jobs x 4 cores, 8 GB, 12 h (a line takes 93 s at 4 threads and 2-4 GB at p = 101 on the workstation, runs/census_test_p101.txt, which agrees
with the prior check's orbit-based z0_lines.py;
p - 1 lines per job: 2-4 h). mit_preemptable; a preempted job simply reruns (no state). **Answer and meaning.** The
last line of each log is the tally: "points with all four: 0" at every prime = no Galois orbit of Z_0 with an
F_p-rational h at any of the 15 primes (evidence, CLAIM census; K54: an orbit is seen at a positive share of primes);
single zeros of F_i at the expected rate are the positive control. A line "all four: k > 0" = a candidate common zero:
tell me at once (I verify it in a second engine). Exit 3 = a line without answer (then the tally is incomplete).
Please copy the 15 logs (small) to `rounds/R11/cluster_out/M97_Z0CEN/`. **Priority.** Low-medium (cheap; useful
whatever the planes do; a fallback if they do not finish).
