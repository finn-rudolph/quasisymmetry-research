Last updated 2026-12-02 13:20 by M132 (Claude Opus 5.5)

# M132 cluster requests

All commands run from the repository root of a checkout of branch `swarm` at a commit that contains this file (conda
env `qs`: python-flint, sympy, numpy). Outputs go to `../out/M132/<REQ>/`. No msolve.

## C29, C41 (and C37): the F_p census of the stellarator-symmetric (R4) at ALL constants and all W

**What.** `lane/census_slice.py` is the brief writer's census (`brief/census.py`) cut into slices of the constant
index range: every F_p-point (gam, bet, rho; hF, hFF, omF, lFF, lGG) of the chart k = 1 with gam bet != 0 (this covers
every constant and every W = 4 k gam, by the dilation), filtered by the symbolic N_2..N_12 (exact mod p), then
X^j Xi_4 to order 30 by Hurwitz series at every non-Killing survivor, then a helical test (|K|^2 constant to order 12
along the orbit) at every survivor of all orders. Positive control: all Killing grid points must survive N_2..N_12.
`cluster/census.sh` prepares the polynomials once, runs the slices with one single-threaded process per core
(`xargs -P`), and merges (`lane/census_merge.py`). Smoke test on the workstation: p = 13 in 4 slices reproduces the
full census exactly (24,336 Killing points all survive; 130 non-Killing after N_12; 116/10/2 fail at 14/16/18; 2
survive to 30, both helical = the known candidate). One slice of 1/1000 at p = 29: 66 s, 2.7 GB.

**Why.** The lane found that the p = 13 candidate is an exact real non-Killing point of V with a helical axis, and
that the helical-axis non-Killing solutions at all constants are exactly its two Galois-conjugate orbits over
Q(sqrt D), D = 71*593*1015356247. Open: is every point of V Killing or helical (no other non-Killing point)? The census
has no exceptional set in the constants or W; it sees F_p-rational points only. p = 13, 17 are done (brief).

**Two charts per prime (added 13:20).** The k = 1 chart sees only the F_p-rational orbits that have an F_p-point with
k = 1; about half of them do not (gam^2 a non-square: at p = 13 the second conjugate of the candidate). `TWIST=1`
runs the twisted chart gam = sqrt(nu) g, bet = sqrt(nu) b (nu the least non-square; the Hurwitz check uses the
F_p-rational state obtained by the complexified rotation 1/sqrt(nu) and the dilation sqrt(nu), `lane/twist_test.py`).
Both charts together see every F_p-rational orbit with gam bet != 0. Smoke test: p = 13 twisted, 4 slices: 24,336
Killing points all survive; 2 non-Killing survivors to order 30, both helical (the second conjugate). Each command
below is run twice: as written, and with `TWIST=1` and the output directory `<REQ>t` (same resources).

### C29 (primary; about 30-60 min per chart)

```bash
mkdir -p ../out/M132/C29 && sbatch -p mit_preemptable -c 32 --mem=128G -t 04:00:00 -J M132c29 -o ../out/M132/C29/slurm.out swarm/ORCH/cluster/shell_job.sbatch M132 'bash swarm/M132/cluster/census.sh 29 64 0 63 ../out/M132/C29 32'
```

### C41 (primary; two jobs per chart, about 3 h each; the second may start before the first has written the cache: harmless)

```bash
mkdir -p ../out/M132/C41 && for h in 0 1; do sbatch -p mit_preemptable -c 32 --mem=256G -t 12:00:00 -J M132c41_$h -o ../out/M132/C41/slurm_$h.out swarm/ORCH/cluster/shell_job.sbatch M132 "CHUNK=2048 bash swarm/M132/cluster/census.sh 41 128 $((64*h)) $((64*h+63)) ../out/M132/C41 32"; done
```

### C37 (secondary; about 2-3 h)

```bash
mkdir -p ../out/M132/C37 && sbatch -p mit_preemptable -c 32 --mem=192G -t 12:00:00 -J M132c37 -o ../out/M132/C37/slurm.out swarm/ORCH/cluster/shell_job.sbatch M132 'CHUNK=2048 bash swarm/M132/cluster/census.sh 37 64 0 63 ../out/M132/C37 32'
```

Twisted charts (the same three requests with `TWIST=1`):

```bash
mkdir -p ../out/M132/C29t && sbatch -p mit_preemptable -c 32 --mem=128G -t 04:00:00 -J M132c29t -o ../out/M132/C29t/slurm.out swarm/ORCH/cluster/shell_job.sbatch M132 'TWIST=1 bash swarm/M132/cluster/census.sh 29 64 0 63 ../out/M132/C29t 32'
mkdir -p ../out/M132/C41t && for h in 0 1; do sbatch -p mit_preemptable -c 32 --mem=256G -t 12:00:00 -J M132c41t_$h -o ../out/M132/C41t/slurm_$h.out swarm/ORCH/cluster/shell_job.sbatch M132 "TWIST=1 CHUNK=2048 bash swarm/M132/cluster/census.sh 41 128 $((64*h)) $((64*h+63)) ../out/M132/C41t 32"; done
mkdir -p ../out/M132/C37t && sbatch -p mit_preemptable -c 32 --mem=192G -t 12:00:00 -J M132c37t -o ../out/M132/C37t/slurm.out swarm/ORCH/cluster/shell_job.sbatch M132 'TWIST=1 CHUNK=2048 bash swarm/M132/cluster/census.sh 37 64 0 63 ../out/M132/C37t 32'
```

**Read-out.** The last lines of each `slurm*.out` (or `python swarm/M132/lane/census_merge.py ../out/M132/<REQ> <NS>`).
A job exits 0 only if all its slices wrote their JSON (exit 3 otherwise: rerun the same command, finished slices are
skipped). Return the merge output and the `slice_*.json` files (small).

**Expected answers and what they mean.**
- Every run: `all survive N_2..N_12: True` (else the census is wrong: stop).
- C29: `NON-KILLING SURVIVORS OF ALL ORDERS <= 30: 0`. D is a non-residue mod 29, so the helical points are not
  F_29-rational. Any survivor is a NEW candidate (non-helical if `helical: False`): the lane or a referee lifts it.
- C41: exactly 4 survivors in the k = 1 chart, all `helical: True` (D and gam^2 are squares mod 41 in both
  embeddings: the two conjugate orbits, 2 points each); 0 in the twisted chart. Fewer means the reduction of the
  known point was predicted wrongly; more, or any `helical: False`, is a new candidate.
- C37: 0 survivors in both charts (the candidate reduces with bet = 0 mod 37, outside the guard).
- C29t: 0 survivors.
- Random survivors: after N_12 about p^8/p^6 non-Killing (p = 29: 784, p = 41: about 1,600); all must fail by order
  about 20 (the random model; at p = 13, 17 all did by 18).
