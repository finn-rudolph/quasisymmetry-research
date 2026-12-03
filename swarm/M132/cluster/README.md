Last updated 2026-12-03 08:06 by M132 (Claude Opus 5.5); before that 2026-12-02 13:20

# M132 cluster requests

**Outcomes (3 Dec; details and the census table in `../result.md` items 9-10, `../lane/census_table.txt`).**
C29, C29t, C37, C37t, C41, C41t, C53, C61: complete, Killing control True in each, the only non-Killing survivors of
all orders <= 30 are the predicted helical ones (C41: 4, C53: 2, others 0). R1, R2: `rab` = [1] at both primes
(R2: 5.2 h / 268 GB and 7.7 h / 290 GB). R3, R4, R5: **not submitted**: by R1 -> R2 growth (time x 155-330, memory
x 78) R3 needs about 20 TB. C53t, C61t: timed out at 12 h (51/64, 32/128 slices); rerun with 24 h on 3 Dec 07:50
(31463542; 31463544/46/48), after the lane's end; expected C53t 2 helical, C61t 0.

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

## R1: ladder rung 1 of the symmetric (R4) (k = 1 chart, constants on a random line), mod two primes

**What.** `lane/gen_rung.py --d 1 --seed 7`: the symmetric constants on the random integer line c = a + t b (the same
integers at both primes), unknowns gam, bet, rho, t (k = 1 by the dilation), equations N_2..N_12 (K = 2d + 10),
guard gam*bet, Rabinowitsch target T = sum c_i KC_i, guard and target at weight 4 (as Job S). Inputs are committed
in `cluster/in/` (375 KB each; sha256 in `cluster/SHA256SUMS_rung1.txt`). Controls on the workstation (65537):
`kill` and `ctl` give the same basis, vdim 56 (weighted; 14 Killing points). The decisive `rab` was killed at the
2.6 GB cap after 284 s on 4 threads: it needs the cluster. Size: 4 unknowns + guard + target, degrees <= 32 (Job S:
4 unknowns, degrees up to 47; it took 5 min, 13 GB on 32 cores), so plausibly Job S's order.

**Commands** (two jobs, one per prime):

```bash
mkdir -p ../out/M132/R1 && for P in 65537 65521; do sbatch -p mit_preemptable -c 32 --mem=380G -t 24:00:00 -J M132r1_$P -o ../out/M132/R1/slurm_$P.out swarm/ORCH/cluster/shell_job.sbatch M132 "cd swarm/M132/cluster/in && sha256sum -c --ignore-missing ../SHA256SUMS_rung1.txt && cd ../../../.. && bash qslib/cluster/gen_solve.sh -G g2 -l 2 -t 3600 -o ../out/M132/R1 -- swarm/M132/cluster/in/rung1_s7_p${P}_K12_g4_kill.ms swarm/M132/cluster/in/rung1_s7_p${P}_K12_g4_ctl.ms && bash qslib/cluster/gen_solve.sh -G g1 -l 44 -t 80000 -o ../out/M132/R1 -- swarm/M132/cluster/in/rung1_s7_p${P}_K12_g4_rab.ms"; done
```

**Expected answers.** Controls: `kill` and `ctl` the same leading ideal (positive control; 65537: vdim 56 weighted).
`rab`: `[1]` at both primes = on this line every point of V is Killing: no non-Killing component of V whose image in
the 5-dimensional constant space (k = 1 chart) has codimension <= 1 (CLAIM: two primes). The known helical points
have codimension 5 and are not on the line. A non-unit answer at both primes = a non-Killing component over a
hypersurface of constants (then the lane or a referee runs `main` exactly and reads it out). Cost of the next rung
(d = 2: one more unknown, K = 14, degrees about 36): not measured; by Job S -> rung 1 scaling, expect one to two
orders of magnitude more.

## R2, R3, R4: ladder rungs 2, 3, 4 (R1 took 84-121 s and 4 GB: submit R2 now; R3, R4 after R2)

`cluster/rung.sh D P OUTDIR`: the same as R1 on a random integer D-plane of constants (seed 7), K = 2D + 10:
unknowns gam, bet, rho, t1..tD (D + 3 in all), N_2..N_K. The job generates the inputs (R2: 2.7 MB each, sha256 in
`cluster/SHA256SUMS_rung2.txt`, checked; R3, R4: generated only on the node, sha256 printed in the log). R2 sizes:
N_14 has 43,673 terms, degree 36. The symbolic prolongation needs about 1.5 GB at K = 14 and more than 3 GB at 16
(killed on the workstation); 18 is not measured (expect 10-30 GB).

```bash
# R2 (now)
mkdir -p ../out/M132/R2 && for P in 65537 65521; do sbatch -p mit_preemptable -c 32 --mem=380G -t 48:00:00 -J M132r2_$P -o ../out/M132/R2/slurm_$P.out swarm/ORCH/cluster/shell_job.sbatch M132 "bash swarm/M132/cluster/rung.sh 2 $P ../out/M132/R2/p$P"; done
# R3 (after R2 finishes; if R2 took over 6 h, ask the lane or the orchestrator's judgement first)
mkdir -p ../out/M132/R3 && for P in 65537 65521; do sbatch -p mit_preemptable -c 32 --mem=380G -t 48:00:00 -J M132r3_$P -o ../out/M132/R3/slurm_$P.out swarm/ORCH/cluster/shell_job.sbatch M132 "bash swarm/M132/cluster/rung.sh 3 $P ../out/M132/R3/p$P"; done
# R4 (after R3)
mkdir -p ../out/M132/R4 && for P in 65537 65521; do sbatch -p mit_preemptable -c 32 --mem=760G -t 48:00:00 -J M132r4_$P -o ../out/M132/R4/slurm_$P.out swarm/ORCH/cluster/shell_job.sbatch M132 "bash swarm/M132/cluster/rung.sh 4 $P ../out/M132/R4/p$P"; done
```

**Expected answers and meaning.** Controls: `kill` and `ctl` give the same leading ideal. `rab` `[1]` at both primes
at rung D = no non-Killing component of V whose image in the 5-dimensional constant space (k = 1 chart) has
codimension <= D (CLAIM). The helical points (codimension 5) stay invisible up to D = 4, so `[1]` is expected at
D = 2, 3, 4. A `[1]` at D = 4 leaves only non-Killing points over isolated constant values (like the helical ones):
the census and a top-rung run with the helical points guarded (guard 378254065877 omF^2 - 2889266257719 omF +
5509756883844) would then remain. A non-unit `rab` at both primes is a non-Killing family over a constant set of
codimension D: run `main` exactly and read it out. Over 12 h: use the checkpointing driver.

## C53, C53t, C61, C61t: the census at p = 53, 61 with the fast phase 1 (FAST=1)

`census_slice.py --fast` solves N_2 (degree <= 2 in l_GG) for l_GG instead of enumerating l_GG, and evaluates N_4, N_6
and the Killing conditions at the roots; slices run over the p^4 points (h_F, h_FF, omega_F, l_FF). Check on the
workstation: p = 13 in 2 slices gives exactly the full census (340,186 survivors after N_2+N_4+N_6, 24,336 Killing all
surviving, 130 non-Killing after N_12, failures 116/10/2 at 14/16/18, the 2 helical survivors); p = 29, one slice of
1/1000: phase 1 3.6 s instead of 22 s, Killing control 0 s instead of 15 s. Estimated: p = 53 about 70 core-hours per
chart, p = 61 about 200.

```bash
mkdir -p ../out/M132/C53 ../out/M132/C53t && for T in "" t; do sbatch -p mit_preemptable -c 32 --mem=256G -t 12:00:00 -J M132c53$T -o ../out/M132/C53$T/slurm.out swarm/ORCH/cluster/shell_job.sbatch M132 "FAST=1 CHUNK=128 ${T:+TWIST=1} bash swarm/M132/cluster/census.sh 53 64 0 63 ../out/M132/C53$T 32"; done
mkdir -p ../out/M132/C61 ../out/M132/C61t && for T in "" t; do for h in 0 1; do sbatch -p mit_preemptable -c 32 --mem=256G -t 12:00:00 -J M132c61${T}_$h -o ../out/M132/C61$T/slurm_$h.out swarm/ORCH/cluster/shell_job.sbatch M132 "FAST=1 CHUNK=128 ${T:+TWIST=1} bash swarm/M132/cluster/census.sh 61 128 $((64*h)) $((64*h+63)) ../out/M132/C61$T 32"; done; done
```

Expected: all Killing points survive (control) in every run. C53: exactly 2 non-Killing survivors to order 30, helical
(the sigma- conjugate; gam^2 is a square mod 53 there); C53t: exactly 2, helical (sigma+). C61, C61t: 0 (D is a
non-residue mod 61). Anything else is a new candidate.

## R5: the top rung (only if R2-R4 show a growth that makes it plausible)

`cluster/rung.sh 5 P OUTDIR`: D = 5 is an affine chart of the whole constant space (k = 1), K = 20. The helical
points lie on it and are non-Killing points of V, so the script adds the guard
f(omega_F) = 378254065877 omega_F^2 - 2889266257719 omega_F + 5509756883844 != 0 (`gen_rung.py --helguard`; tag
suffix `_hel`). A `[1]` at both primes then says: every point of V with f(omega_F) != 0 is Killing (CLAIM). The slice
f(omega_F) = 0 needs a second run (f(omega_F) = 0 as an equation and a guard on another coordinate of the helical
points), which the lane or a successor writes if the first one finishes. Symbolic prolongation to K = 20 with five
symbolic constants: not measured (more than 3 GB at K = 16).

```bash
mkdir -p ../out/M132/R5 && for P in 65537 65521; do sbatch -p mit_preemptable -c 32 --mem=1400G -t 48:00:00 -J M132r5_$P -o ../out/M132/R5/slurm_$P.out swarm/ORCH/cluster/shell_job.sbatch M132 "bash swarm/M132/cluster/rung.sh 5 $P ../out/M132/R5/p$P"; done
```
