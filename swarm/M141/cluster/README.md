# M141 cluster requests

All commands run from the repository root of a checkout of branch `swarm` at a commit that contains this file (conda
env `qs`: python-flint, sympy, numpy). Outputs go to `../out/M141/<REQ>/`. No msolve, no Singular.

**What.** `lane/census.py` is the stellarator-symmetric pressure census of level <= 4 at all nine symmetric constants
in M23's chart (P-coordinates; see the docstrings of `lane/census.py` and `lane/jets.py`): every F_p-point
(k0, P1, T0; nu, b20, b02, I2, pp, c30, c12, j2, I4) with k0 T0 nu != 0 satisfying N_0 = N_2 = ... = 0, with no
constant fixed. Stage 1 enumerates the 9 grid coordinates (k0, T0, nu, P1, P3, b20, b02, I2, pp), solves the affine
system N_0, C_0, N_2, C_2 for (c30, c12, j2, I4, P5), imposes N_4 on every F_p-point of the solution set, then N_6
and N_8 symbolically; the non-Killing survivors are then followed by Hurwitz series to order K = 40 with progressive
filtering and consistency asserts between the two code paths. Positive control in every slice: all Killing points
(counted independently by the Hurwitz code) survive. `cluster/census.sh` runs one single-threaded process per
(k0, B-range) slice (`xargs -P`) and merges (`lane/merge.py`: totals, Killing control, survivors with X31 membership
and orbit shape).

**Why p >= 13 (lane finding, 4 Dec).** In characteristic p the conditions N_n of order n >= about 2p are not
independent at the survivors (mod-7 Jacobian rank of N_0..N_30 is 7 = p at every survivor, also at X31's points whose
true dimension is 3; at p = 11, 13 X31's points reach rank 9). With 12 coordinates the census needs at least 12
independent conditions, so p = 7 (and probably 11) leave a positive-dimensional characteristic-p artefact; p = 13 is
the first prime that can decide, p = 17 the first with margin. The p = 7 census (workstation) shows 5-dimensional
artefacts (about 200 non-Killing survivors of all orders <= 30 per (b20, b02) slice).

## Resubmission (4 Dec 15:5x): C13b, C17b, C11b

The first runs (C13, C17, C11) failed with exit 3: in `census.sh` the slice file names were single-quoted inside the
`sh -c` string, so `$0`/`$1` never expanded and every slice overwrote one file `k$0_s$1.json`. Fixed (variables
exported, the `sh -c` body single-quoted and its names double-quoted); also `census.py` now writes its JSON
atomically (a preempted slice leaves no partial file) and `merge.py` reads only slice files `k<k0>_s<n>.json`.
Workstation test (`lane/test_census_sh.py`: p = 7, k0 = 3, 7 B-ranges, 2 processes, a stray `k$0_s$1.json`
planted): files `k3_s0.json` ... `k3_s6.json` and logs written, the stray file ignored by the merge, the rerun skips
finished slices, exit 0; Killing control 100,842 = 100,842. New output directories (`C13b`, `C17b`, `C11b`), so that
the old literal file cannot enter a merge. Commands, resources and expected answers as below.

## C13: p = 13 (primary)

Smoke test on the workstation: p = 7, 11 of 49 slices and one k0-slice (`--k0 3`): the Killing control exact in every
slice (87,808 Killing points expected and found), the two code paths agree (asserts), the merge runs (`lane/merge.py`).
Cost (measured at p = 7, 11): stage 1 about 2.5e5 grid points/s/core, Hurwitz about 1.4e3 points/s/core. p = 13: grid
8.4e9, 48 slices (12 k0 x 4 B-ranges) of about 25 min each; about 1.5 GB per process.

```bash
mkdir -p ../out/M141/C13b && sbatch -p mit_preemptable -c 32 --mem=96G -t 06:00:00 -J M141c13 -o ../out/M141/C13b/slurm.out swarm/ORCH/cluster/shell_job.sbatch M141 'bash swarm/M141/cluster/census.sh 13 4 ../out/M141/C13b 32 40'
```

## C17: p = 17 (primary, larger)

Grid 9.9e10: 256 slices (16 k0 x 16 B-ranges) of about 45 min each, about 2.5 GB per process; about 6 h on 32
cores.

```bash
mkdir -p ../out/M141/C17b && sbatch -p mit_preemptable -c 32 --mem=128G -t 12:00:00 -J M141c17 -o ../out/M141/C17b/slurm.out swarm/ORCH/cluster/shell_job.sbatch M141 'bash swarm/M141/cluster/census.sh 17 16 ../out/M141/C17b 32 40'
```

## C11: p = 11 (secondary; documents the characteristic-p artefact at the prime below the threshold)

```bash
mkdir -p ../out/M141/C11b && sbatch -p mit_preemptable -c 32 --mem=64G -t 04:00:00 -J M141c11 -o ../out/M141/C11b/slurm.out swarm/ORCH/cluster/shell_job.sbatch M141 'bash swarm/M141/cluster/census.sh 11 2 ../out/M141/C11b 32 40'
```

**Read-out.** The last lines of `slurm.out` (the merge) and `merged.json`; return `merged.json`, `slurm.out` and the
`*.log` files (small). A job exits 0 only if every slice wrote its JSON (exit 3 otherwise: rerun the same command,
finished slices are skipped).

**Expected answers and what they mean.**
- Every slice: `positive control: ... found by the census ...: True` (else the census is wrong: stop).
- C13, C17: the non-Killing survivors of all orders <= 40 are X31's points (merge: class `X31`; their number equals
  the direct enumeration of X31's F_p-points printed by the merge) and the reductions of P* on the vacuum slice
  I2 = pp = I4 = 0 where F_p-rational, and nothing else (random survivors: about 1/p per remaining condition,
  so a handful at most). Any survivor of class `notX31` that is not on the vacuum slice is a NEW candidate: the lane
  or a referee classifies it (Jacobian rank, lift, level 5). Survivors of class `kappa-const` are non-Killing
  germs with a helical axis (the pressure analogue of P*); off the vacuum slice they are new and go to level 5.
- C11: expected a positive-dimensional set of `notX31` survivors (characteristic-11 artefacts), like p = 7.
