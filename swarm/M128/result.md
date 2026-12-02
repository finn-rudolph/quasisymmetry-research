Last updated 2026-12-02 08:20 by M128 (Claude Opus 5.5)

# M128 result: Job S prepared as a cluster request (nothing submitted)

Job S = the stellarator-symmetric form of (R4) [da2ce361] at a symmetric constant point with W free (X64 referee,
`swarm/X64/REVIEW.md`). The request is `swarm/M128/cluster/README.md`, section JOBS, registered with `swarm/sw ask`.
**No job was submitted.** Lane time 07:26-08:20.

## What was built (all exact or format checks; nothing about (R4) itself was decided here)

1. **Generator** `gen_jobS.py` (from `swarm/X64/review/sym_fix.py`, same reduction; it imports
   `swarm/X64/lane/r4_mod.py` read-only and refuses to run if its sha256 changes). Changes: the symmetric constants
   are random nonzero integers (h_F < 0), so both primes reduce the same rational point; inputs are written by
   `qslib.msolve.write_input` and linted; guard k*gam*bet and the Rabinowitsch variable at weight 4; kinds `main`,
   `rab`, `ctl`, `kill` (+ test kinds `ctlrab`, `kill3rab`). The odd prolongations N_1, ..., N_11 vanish on Fix
   (asserted at every run). N_2..N_12 have 195-5,732 terms, degrees 17-47; KC1..KC4 degrees 3, 3, 5, 8.
2. **A new reduction: the sign group of order 4** (exact, elementary; checked by the controls). Every N_k and every
   KC_i has monomials k^e gam^a bet^b rho^r with (e, a, b) mod 2 in one coset of {000, 111} (all N_k: {100, 011}).
   So V_sigma is invariant under {(e_k, e_g, e_b): e_k = e_g e_b}, and on the torus k gam bet != 0 the map
   (k, gam, bet) -> (X, B, Z) = (k^2, bet^2, k gam bet) is onto the torus with the orbits as fibres. Each polynomial is
   a unit times a polynomial in (X, B, Z, rho) (`gen_jobS.py --chart xbz`): degrees 14-39 instead of 17-47, 5 Killing
   orbits instead of 20 points. Same Rabinowitsch question, same answer. Not yet refereed.
3. **Inputs**: 4 configurations (seeds 7, 13 x primes 65537, 65521) x 2 charts x 4 kinds = 32 files, all lint OK,
   sha256 in `cluster/SHA256SUMS.txt` (files in `cluster/in/`, gitignored: regenerable, about 300 KB each).
4. **Read-out** `readout.py DIR TAG...`: positive control (vdim(ctl) == vdim(kill) > 0, both zero-dimensional: then
   the ideals are equal, so every symmetric Killing point lies on V_sigma), verdict from `rab` ([1] -> ALL KILLING;
   otherwise NON-KILLING CANDIDATE, not sound under -l 44), optional cross-check with the exact `main` run
   (zero-dimensional, vdim >= Killing count; positive-dimensional with rab = [1] flagged as inconsistent). Exit 0
   verdict, 1 control failed or inconsistent, 3 no answer.
5. **Stage-1 script** `cluster/jobS_prep.sh OUT`: generator (both charts), sha256 check (exit 4), controls via
   `qslib/cluster/gen_solve.sh -G g2 -l 2`, control read-out (exit 0 only with 8 of 8 OK).

## Tests on the workstation (cores 0-7, at most 5 GB; files in `ws/`)

Commands (repository root):

```bash
# inputs (each about 16 s, < 1 GB)
SW_CORES=0-7 SW_MEM_GB=1 swarm/sw run M128 swarm/M128/gen_jobS.py --seed 7 --p 65537 --K 12 --gw 4 [--chart xbz] --kinds main,rab,ctl,kill,ctlrab,kill3rab --out swarm/M128/cluster/in
# one control or test input
SW_CORES=0-7 SW_MEM_GB=1 swarm/sw run M128 -m qslib.msolve run swarm/M128/cluster/in/TAG_KIND.ms --timeout 200 --mode g2 --linalg 2 --threads 2 --out swarm/M128/ws/TAG_KIND.answer
# read-out (known answers: --rab ctlrab, --rab kill3rab; --main ctl, --main kill3rab for the cross-checks)
SW_CORES=0-7 SW_MEM_GB=1 swarm/sw run M128 swarm/M128/readout.py swarm/M128/ws s7_p65537_K12_g4 --rab ctlrab
# stage 1 end to end
PYTHON=$PWD/.venv/bin/python SW_CORES=0-7 SW_MEM_GB=2 swarm/sw run M128 -c "import subprocess, sys; sys.exit(subprocess.call(['bash', 'swarm/M128/cluster/jobS_prep.sh', 'OUTDIR']))"
# smoke runs
SW_CORES=0-7 SW_MEM_GB=5 SW_TIMEOUT=660 swarm/sw run M128 -m qslib.msolve run swarm/M128/cluster/in/s7_p65537_K12_g4_rab.ms --timeout 600 --mode g1 --linalg 44 --threads 7 --verbose 2 --log LOG --out OUT
```

- **Positive control, all eight TAGs** (exact): kill and ctl equal; vdim 80 = 20 Killing points x weight 4 in chart
  (1) (the referee found length 20 at his constants too), vdim 20 = 5 orbits x 4 in chart (2). 0.1 s each.
- **Stage 1 end to end**: 50 s, all 32 sha256 OK, 8 of 8 controls OK, exit 0 (`ws/prep_test.txt`).
- **Read-out, known answers**: `ctlrab` -> [1] -> ALL KILLING; `kill3rab` (Fix with KC1-KC3 only, a curve) -> not
  [1], dimension 1 -> NON-KILLING CANDIDATE; empty answer -> exit 3; failed control -> exit 1; `--main ctl` ->
  zero-dimensional, mean multiplicity 1; `--main kill3rab` with rab = [1] -> INCONSISTENT. Both `-g 2 -l 2` and
  `-g 1 -l 44` answers parse (`ws/l44test/`). In chart (2) the same tests pass (`ws/xbz/`).
- **Smoke, decisive input, chart (1)** `s7_p65537_K12_g4_rab.ms`, `-g 1 -l 44`, 7 threads: no answer at the 600 s
  timeout; peak 5.1 GB; F4 max degree 32 (largest matrix 93,683 x 185,430), then degrees 23-30, mostly zero
  reductions (`ws/smoke_rab_g4_l44.*`).
- **Smoke, chart (2)** `s7_p65537_K12_xbz_g4_rab.ms`, same: killed at 5 GB after 374 s of F4; max degree 29
  (84,450 x 137,869), then degrees 18-27 (`ws/xbz/smoke_xbz_rab_g4_l44.*`).
- **Smoke, exact main** `s7_p65537_K12_g4_main.ms`, `-g 2 -l 2 -m 2000`: degree 35 after 90 s at 1.6 GB (stopped).
- **Guard weight, chart (2) rab** (`ws/cal/`): g = 1 over 5 GB after 5.5 s of F4 (twice); g = 4 after 374 s; g = 16
  at 3.8 GB after 150 s with as many new basis elements as g = 4 after 374 s. g = 1 is out; g = 16 vs g = 4 is not
  decided by this (counts of different weightings are not comparable). g = 16 input sha256
  2087bcd718ffed297fd26fde9589703d5b1bc0ea5841a9ef0968b7f624f0ef0b.

## The request (README JOBS)

- Stage 1 (`shell_job.sbatch` + `jobS_prep.sh`, 4 cores, 8 GB, 1 h): inputs, sha256, controls.
- Stage 2, after stage 1 exits 0: `rab` with `-g 1 -l 44` through the checkpointing driver
  `swarm/M84/cluster/msolve_ckpt.sbatch` (images every 3 h), 32 cores, 256 GB, 48 h, `mit_preemptable`: the four
  chart-(2) TAGs (primary) and the two seed-7 chart-(1) TAGs (cross-check of the reduction): 6 jobs.
- Stage 3, optional: the exact `main` run (`-g 2 -l 2 -m 2000`, 380 GB) at a TAG whose `rab` is not [1].
- Expected: controls OK, `rab` = [1] everywhere: ALL KILLING at both constant points, mod both primes (CLAIM):
  at these symmetric constants no non-Killing stellarator-symmetric germ through level 4 with K, Q != 0 at a symmetry
  point and W != 0; (N_sigma) at these constants for such axes; heuristic evidence for generic symmetric constants.
  Scope: Q = 0 at both symmetry points, W = 0, the exceptional symmetric constants and non-symmetric germs stay
  outside.

## What the orchestrator must know before submitting

1. **Resources are a guess.** Neither chart finished on the workstation; the referee's 64-256 GB / at most a day is
   not narrowed. Six jobs at 256 GB are 1.5 TB of the 4 TB share; the four chart-(2) jobs alone answer the question.
2. **Checkpoint images and the 1 TB scratch quota**: six runs, two images each, reach the quota if the runs grow past
   about 80 GB. I suggest `CKPT_ONE=1`, and deleting `ans/TAG_rab.ckpt/` after each run.
3. **The generator was run only on the workstation** (python 3.12, python-flint 0.9.0, sympy 1.14). It needs
   `nmod_mpoly_ctx.get` and `compose(..., ctx=)` (python-flint >= 0.7); qslib uses the same API on the cluster.
   Stage 1 prints the versions and refuses (exit 4) if any input differs from the tested sha256.
4. **Chart (2) is new and not refereed.** Its correctness rests on the parity structure (checked on every polynomial
   by an assertion in `gen_jobS.py`) and on the map (X, B, Z); the controls (5 orbits = 20/4) and the chart-(1)
   cross-check runs test it. A referee should read `gen_jobS.py`, function `to_xbz`.
5. **The random combination T** of the four Killing conditions makes one run decide "all four vanish"; it misses a
   non-Killing component only if the integer vector c lies in a proper subspace mod p: probability <= (number of
   components)/p per prime, and a miss at both primes needs that mod both. Stated in the reading table.
6. The X64 referee's `sym_fix.py --run` uses `/usr/bin/msolve` (0.11.0); everything here uses the admitted master
   build through qslib and the drivers.

## Structure (heuristic)

V_sigma carries a free action of (Z/2)^2 (signs of k, gam, bet with e_k = e_g e_b), in addition to the
(a, c, u) -> -(a, c, u) symmetry the referee found in the (t, a, c, u) chart (the same group seen there). Both
formulations still need the collapse phase of a zero-dimensional F4 run with thousands of new low-degree elements;
memory, not matrix size, is the limit on the workstation.

## Ideas not pursued

- Combine chart (2) with g = 16 (looked faster in the first 150 s); untested beyond 150 s.
- A triangular-set or resultant route on four variables (N_2, N_4 resultants in rho) might decide V_sigma without F4;
  untested (about 2 h of work to try).
