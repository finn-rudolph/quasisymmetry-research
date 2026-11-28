Last updated 2026-11-27 23:10 by M112 (Claude Opus 5.5)

# M112 cluster requests

## AXREPRO

Priority: moderate (cheap; it decides the grade of the only new claim, `swarm/M112/REVIEW.md` verdicts 4-7). The
astra-AX experiment's certificates rest on rank computations that the swarm has not rerun: the brief forbade it on
the workstation (about 4 GB free; the experiment itself was stopped by a 4 GB cap). Everything before them was rerun
by M112 with the final code and reproduces exactly (`swarm/M112/review/pipeline.txt`, `compare.txt`).

Command, from the repository root of a checkout at the commit that contains this section:

```bash
set -o pipefail; mkdir -p ../out/M112/AXREPRO && bash swarm/M112/cluster/axrepro.sh 2>&1 | tee ../out/M112/AXREPRO/axrepro.log
```

It checks the copies against `swarm/M112/astra/SHA256SUMS.txt`, then runs four steps and exits 3 if any fails:

1. `python3 swarm/M112/astra/generic.py ii-a`: the (ii-a) parameter-field certificate (FLINT `parameter_rank.c`,
   two parameters, 813 pivots). The decisive step.
2. `python3 swarm/M112/astra/generic.py i`: the (i) certificate (three parameters, 478 pivots; the experiment's final
   run of it never finished).
3. `python3 swarm/M112/astra/verify.py points`: the two point certificates (exact rational rank with FLINT).
4. `swarm/M112/review/run_symII.py`: the experiment's Singular version of step 1 (elimination over Q(p, g)), run
   fail-closed through `qslib.singular.run`: the second engine for the decisive step.

Environment: python3 >= 3.10 (the experiment's scripts use only the standard library), Singular on PATH, and a C
compiler with OpenMP plus FLINT >= 3 and GMP headers and libraries: steps 1-3 compile `rank_check.c` and
`parameter_rank.c` with `cc -O2 -pipe [-fopenmp] SRC -lflint -lgmp`. Under the conda env `qs`, if its Singular came
with conda-forge's `libflint`, export `CPATH=$CONDA_PREFIX/include LIBRARY_PATH=$CONDA_PREFIX/lib
LD_LIBRARY_PATH=$CONDA_PREFIX/lib` first; if there are no FLINT headers on the cluster, run the same script on the
workstation when about 8 GB are free (it is no heavier than that: the experiment ran all of it under a 4 GB cap).

Resources: 8 cores, 32 GB, 2 h (`mit_normal` or `mit_preemptable`; nothing to checkpoint). Expected times from the
experiment's logs: step 1 about a minute, step 2 about 12 minutes single-threaded (`parameter_rank` uses up to four
threads), step 3 a few minutes, step 4 about 3 minutes. Peak memory is unknown; each step ran under the experiment's
4 GB cap, step 2 alongside other processes.

Expected output and what each answer means:

- Step 1: `ii-a verified over the parameter field. 4812 rows, 4430 columns, nullity 581, 1394 selected columns, rank
  bound 813.` Then (ii-a) holds at stage 15 on a nonempty Zariski-open set of (h0, g0) (verdict 4 becomes ACCEPTED,
  exact, computer-assisted), and with M112's membership runs (`review/membership_ii-a.txt`) at the points listed
  there, (h0, g0) = (-1, 2) and (1, -2) among them.
- Step 2: `i verified over the parameter field. 2762 rows, 2079 columns, nullity 86, 564 selected columns, rank bound
  478.` Then the (i) claim is confirmed (verdict 6; not new to the graph).
- Step 3: `rows 2762, columns 2079, modular nullity 86, selected columns 564, rational rank 478`, `i parameter point
  verified`, `rows 4812, columns 4427, modular nullity 578, selected columns 1391, rational rank 813`, `ii-a parameter
  point verified` (verdicts 5, 7).
- Step 4: `RESULT rank bound 813 verified (clean run)`: the same bound by a second engine.
- A traceback or a nonzero exit in step 1 or 4 (a zero pivot, a nonzero residual row, a rank other than 813): the
  (ii-a) claim is not confirmed; it stays a CLAIM of the experiment and M112's verdicts 4-5 are void. A time-out or an
  out-of-memory stop is unfinished, not a result.

Return: the log (with each step's `[time]` line: wall time and peak memory), the commit, the node.
