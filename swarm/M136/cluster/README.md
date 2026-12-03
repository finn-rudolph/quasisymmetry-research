# M136 cluster requests

All commands from the repository root of a checkout of branch `swarm` at a commit that contains this file (conda env
`qs`: python-flint, sympy; the node's admitted msolve master). Outputs to `../out/M136/<REQ>/`.

**What every request runs.** `cluster/l5.sh MODE P OUT`: generates on the node (seconds, < 1 GB) the msolve inputs of
the stellarator-symmetric level-5 system at Fix, k = 1 chart (`lane/build_l5.py`, the brief writer's generator with
a `--top` option; `lane/quot.py` for the sign-group chart): unknowns gam, bet, rho and the constants (on a random
d-plane, seed 7, as M132's ladder; or all five at the top), equations N_2, N_4, N_6 (X^j Xi_4 at Fix) and
W_2..W_7 (the level-5 W conditions: 3x3 determinants of the rows 0, 1, n of L5_W12 in (m_FFF, m_FGG, 1)), guard
gam*bet, Rabinowitsch target T = sum c_i KC_i (guard and target weight 4). It checks the sha256 of the inputs against
`cluster/SHA256SUMS.txt` (exit 4 on a difference), runs the controls `kill` and `ctl` exactly (g2, -l 2; seconds) and
then the decisive `rab` (g1, -l 44).

**Expected answers and what they mean (every request).**
- Controls: `kill` and `ctl` give the same reduced basis (the Killing locus satisfies every equation; checked on the
  workstation for top and topq at both primes: equal, 31 resp. 16 elements).
- `rab` = `[1]`: every point of V5 on the plane (rung d) or at all constants (top) is Killing; at the top this is
  (R5_sigma) at all symmetric constants, for gam bet != 0, k != 0 at the symmetry point (CLAIM per prime; two primes
  needed). A non-unit `rab` at both primes is a candidate non-Killing component of V5: the lane or a referee reads it
  out (`main`, exactly) and checks it against the full consistency (the W_n are necessary conditions only).
- NO ANSWER (memory or time): the size of the rung; report peak memory and time.

## L2: rung 2 (constants on a random 2-plane), two primes (now)

The brief writer's rung-2 input (`rab` sha256 ccc4e284... at 65537, same as here) was killed at 2.6 GB on the
workstation after 70-105 s. At level 4 rung 2 took 5.2-7.7 h and 268-290 GB.

```bash
mkdir -p ../out/M136/L2 && for P in 65537 65521; do sbatch -p mit_preemptable -c 32 --mem=380G -t 48:00:00 -J M136l2_$P -o ../out/M136/L2/slurm_$P.out swarm/ORCH/cluster/shell_job.sbatch M136 "bash swarm/M136/cluster/l5.sh d2 $P ../out/M136/L2/p$P"; done
```

## LT: the top rung (all five constants as unknowns, 8 unknowns), two primes (now)

The decision itself. Inputs: 9 equations of degree 12-27 (N_6: 5,810 terms; W_7: 25,256 terms). No measured
growth yet: submitted in parallel with L2 so that the answer, or its size, is known as early as possible.

```bash
mkdir -p ../out/M136/LT && for P in 65537 65521; do sbatch -p mit_preemptable -c 32 --mem=380G -t 48:00:00 -J M136lt_$P -o ../out/M136/LT/slurm_$P.out swarm/ORCH/cluster/shell_job.sbatch M136 "bash swarm/M136/cluster/l5.sh top $P ../out/M136/LT/p$P"; done
```

## LTQ: the top rung in the chart of the sign group, two primes (now)

The only sign symmetry common to all equations is (gam, bet) -> (-gam, -bet) (`lane/structure.py`). In the chart
v = gam/bet, B = bet^2 (bet != 0 is guarded) the system is the quotient by it: the same decision, a different (possibly
much cheaper) F4 run. Same expected answers.

```bash
mkdir -p ../out/M136/LTQ && for P in 65537 65521; do sbatch -p mit_preemptable -c 32 --mem=380G -t 48:00:00 -J M136ltq_$P -o ../out/M136/LTQ/slurm_$P.out swarm/ORCH/cluster/shell_job.sbatch M136 "bash swarm/M136/cluster/l5.sh topq $P ../out/M136/LTQ/p$P"; done
```

## L3: rung 3, two primes (now; the fallback measurement if the top stays out of reach)

```bash
mkdir -p ../out/M136/L3 && for P in 65537 65521; do sbatch -p mit_preemptable -c 32 --mem=380G -t 48:00:00 -J M136l3_$P -o ../out/M136/L3/slurm_$P.out swarm/ORCH/cluster/shell_job.sbatch M136 "bash swarm/M136/cluster/l5.sh d3 $P ../out/M136/L3/p$P"; done
```

**Read-out (all).** The last lines of each `slurm_*.out` (gen_solve prints per target: sha256, command, exit status,
wall time, peak memory, head of the answer) and the `*.answer` files of `kill`, `ctl`, `rab`.

---

# 3 Dec 09:15: L2's non-unit is an artefact; LT, LTQ, L3 should be cancelled; the exact stratified requests

**Why.** The W_n of L2, LT, LTQ, L3 are det(rows 0, 1, n) of the m-system. Exact identities mod p
(`lane/degenerate.py`, `lane/chain.py`): the 2x2 coefficient minor of rows 0, 1 is c * KC1 * gam^3 * bet^16, and on
KC1 = 0 the coefficient parts of rows 0 and 1 are proportional, so W_n = E1 * mu_n there (E1 the m-free combination).
Hence {KC1 = 0, E1 = 0} (codimension 2) lies in V(W_2, ..., W_n) whatever n: with N_2, N_4, N_6 it is 0-dimensional
at rung 2 (L2 at 65521: non-unit, 1,692 elements) and 3-dimensional at the top (LT, LTQ cannot give [1]; L3 neither).
The W_n stay necessary conditions; they are not sufficient on KC1 = 0.

**The exact formulation** (`lane/stratum.py`): the pivot minors peel off the Killing conditions one by one. On the
stratum S_j = {KC1 = ... = KC_(j-1) = 0} rows 1..j-1 are proportional to row 0 (pure conditions E_1..E_(j-1)) and the
minor of rows 0, j is KC_j times a unit (gam, bet powers; checked in the generator for every input). So on
S_j minus {KC_j = 0} the consistency of rows 0..7 is equivalent to E_1..E_(j-1) = 0 and det(rows 0, j, n) = 0
(n = j+1..7), and V5 minus Killing is the union of these four strata. KC_1..KC_(j-1) are imposed by substitution
(hF, rho, hFF, lGG: each affine with a unit coefficient), so S_j has 9 - j unknowns; target KC_j, guard gam*bet,
both weight 4 (line check `qslib.calibrate` on S1: g = 4 uses 4.1x less CPU than g = 1).
**S4 is already [1] at both primes on the workstation** (0.1 s; controls kill = ctl). S3 was killed at 2.6 GB.

**Expected answers (each ST request).** Controls (top strata): kill and ctl equal reduced bases (the stratum's
equations vanish on its Killing points). rab = [1] at both primes for S1, S2, S3 (with S4 done): every point of V5
with gam bet != 0 (k = 1 chart) is Killing, at all symmetric constants (CLAIM, two primes). A non-unit rab at both
primes on a stratum is a candidate non-Killing point of V5 (no longer an artefact: the equations are exact on the
stratum for rows 0..7): the lane reads it out (main, exactly) and checks it against more rows and the H-equation.

## ST1, ST2, ST3: strata 1, 2, 3 at the top (all five constants unknown), two primes each (now)

```bash
for J in 1 2 3; do mkdir -p ../out/M136/ST$J && for P in 65537 65521; do sbatch -p mit_preemptable -c 32 --mem=380G -t 48:00:00 -J M136st${J}_$P -o ../out/M136/ST$J/slurm_$P.out swarm/ORCH/cluster/shell_job.sbatch M136 "bash swarm/M136/cluster/strat.sh S$J $P ../out/M136/ST$J/p$P"; done; done
```

## S1R2: stratum 1 on rung 2 (M132's 2-plane), two primes (now; the sound rung-2 answer for stratum 1, and its cost)

```bash
mkdir -p ../out/M136/S1R2 && for P in 65537 65521; do sbatch -p mit_preemptable -c 32 --mem=128G -t 12:00:00 -J M136s1r2_$P -o ../out/M136/S1R2/slurm_$P.out swarm/ORCH/cluster/shell_job.sbatch M136 "TMO=40000 bash swarm/M136/cluster/strat.sh S1d2 $P ../out/M136/S1R2/p$P"; done
```

# 3 Dec 09:40: ladder rungs of the two hard strata (fallback measurements if ST1, ST2 stay out of reach)

ST3 (top, stratum 3) at 65537: [1] in 358 s, 24 GB; S1R2 at 65537: [1] in 556 s, 23 GB. Strata 1 and 2 at the top
(8 and 7 unknowns) may be out of reach (workstation slices: S2 with 5 unknowns and S1 with 5 unknowns exceed 2.6 GB).
`strat.sh S<j>p<d>` puts the free constants of stratum j on a random integer d-plane (seed 7; `stratum.py --plane`):
for j = 1 the free constants are all five (the same plane and byte-identical input as `build_l5.py --d d --tgt KC1`,
checked at d = 1), for j = 2 they are hFF, omF, lFF, lGG (hF = 4 bet gam - gam^2 on KC1 = 0). [1] at rung d excludes
every non-Killing component of V5 in that stratum whose image in the space of the free constants has codimension
<= d. Same controls and expected answers as above (rab = [1]).

```bash
# S2R2 (stratum 2, 2-plane; 6 unknowns with guard and target)
mkdir -p ../out/M136/S2R2 && for P in 65537 65521; do sbatch -p mit_preemptable -c 32 --mem=128G -t 12:00:00 -J M136s2r2_$P -o ../out/M136/S2R2/slurm_$P.out swarm/ORCH/cluster/shell_job.sbatch M136 "TMO=40000 bash swarm/M136/cluster/strat.sh S2p2 $P ../out/M136/S2R2/p$P"; done
# S2R3 (stratum 2, 3-plane)
mkdir -p ../out/M136/S2R3 && for P in 65537 65521; do sbatch -p mit_preemptable -c 32 --mem=380G -t 48:00:00 -J M136s2r3_$P -o ../out/M136/S2R3/slurm_$P.out swarm/ORCH/cluster/shell_job.sbatch M136 "bash swarm/M136/cluster/strat.sh S2p3 $P ../out/M136/S2R3/p$P"; done
# S1R3 (stratum 1, 3-plane; by the growth S1R2 -> ST3 it may need more than 380 GB: then report its peak and time)
mkdir -p ../out/M136/S1R3 && for P in 65537 65521; do sbatch -p mit_preemptable -c 32 --mem=380G -t 48:00:00 -J M136s1r3_$P -o ../out/M136/S1R3/slurm_$P.out swarm/ORCH/cluster/shell_job.sbatch M136 "bash swarm/M136/cluster/strat.sh S1p3 $P ../out/M136/S1R3/p$P"; done
```

# 3 Dec 10:00: EQX, does a longer equation list make the expensive runs cheaper? (one prime, two short jobs)

At rung 1 the equation list makes no difference (7-10 s for N_2..N_4 with D up to 5 as for N_2..N_10 with D up to 9).
Whether more equations lower the degree of regularity matters only for the expensive runs. Two known runs repeated
with N_2..N_8 and rows 0..9 (`KX=8 NM=9`), 65537 only: ST3 (was 358 s, 23.7 GB) and S1R2 (was 556 s, 23 GB).
Expected: rab = [1] again; the read-out is the time and the peak memory against the X6_R7 runs. If clearly cheaper,
the same lists are worth using for strata 1 and 2 at the top.

```bash
mkdir -p ../out/M136/EQX && sbatch -p mit_preemptable -c 32 --mem=128G -t 12:00:00 -J M136eqx_st3 -o ../out/M136/EQX/slurm_st3.out swarm/ORCH/cluster/shell_job.sbatch M136 "KX=8 NM=9 TMO=40000 bash swarm/M136/cluster/strat.sh S3 65537 ../out/M136/EQX/st3"
sbatch -p mit_preemptable -c 32 --mem=128G -t 12:00:00 -J M136eqx_s1r2 -o ../out/M136/EQX/slurm_s1r2.out swarm/ORCH/cluster/shell_job.sbatch M136 "KX=8 NM=9 TMO=40000 bash swarm/M136/cluster/strat.sh S1p2 65537 ../out/M136/EQX/s1r2"
```

# 3 Dec 10:00: S2C, the coordinate slices of stratum 2 (no positive-dimensional component), two primes

If ST2 (stratum 2 at the top, 7 unknowns) stays out of reach, this is the next-best statement for stratum 2. For each
of its 7 unknowns x (gam, bet, rho, hFF, omF, lFF, lGG) the slice x := a random value (sparse inputs, 6 unknowns each,
7 targets run one after the other in one job). A positive-dimensional component C of V5 in stratum 2 has some
coordinate non-constant on C, so a random value of it meets C (outside finitely many values). [1] on all 7 slices
at both primes: every non-Killing point of V5 in stratum 2 is an isolated point of V5 (CLAIM). Expected cost per
slice: between S2R2 (9 GB) and ST3 (24 GB).

```bash
mkdir -p ../out/M136/S2C && for P in 65537 65521; do sbatch -p mit_preemptable -c 32 --mem=380G -t 48:00:00 -J M136s2c_$P -o ../out/M136/S2C/slurm_$P.out swarm/ORCH/cluster/shell_job.sbatch M136 "TMO=20000 bash swarm/M136/cluster/strat.sh S2c $P ../out/M136/S2C/p$P"; done
```
