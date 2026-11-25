Last updated 2026-11-25 11:40 by the orchestrator (Claude Opus 5.5); written by the prior-art checker of M87 and M88

# M88: (AX)(i) on planes by weighted F4 on the cluster (re-scoped: the price of a plane, a check of 97c10cc1, ET0)

**Why re-scoped.** The agreed question (`rounds/R11/LANES.md`, M88) let Route C choose the planes. The prior-art check
(`swarm/M88/PRIOR_ART.md`, `swarm/M87/PRIOR_ART.md`) finds Route C walled at the edges for now. So this brief runs the
plane whose answer is known, h0 = 3, for its price and as a cross-check, and the guard plane h0 = 0 (ET0) for its own
value. M87 was dropped (the user, 25 Nov), so the transverse planes are not part of this lane. Read PRIOR_ART first.
Orchestrator's changes at launch: msolve master is the only solver (`rules/CLUSTER.md`: no 0.11.0 runs); both
primes are requested at once; T3 removed.

## The question

1. **T1. What does a weighted-F4 plane of (AX)(i) cost on the cluster, and does it confirm the one decided plane?**
   The plane is h0 = 3 at stage 11. It is decided by certificates mod two 31-bit primes (97c10cc1) and has never been
   run by F4.
2. **T2. Can ET0, E_T on the guard plane h0 = 0, be decided?** It needs a formulation found locally first, then master
   and checkpoints on the cluster (R11 I39). A `[1]` gives (AX)(i) at stage 10 on h0 = 0 (344bb284), by M40 Theorem 2
   (dd5bb762).

## Scope added 25 Nov (the user): the three-parameter run (Route D at stage 11)

T1 closed the plane h0 = 3 at both primes in 3-6 min and under 5 GB (OUT rows 11-25 11:38); the line-to-plane factor
of (i) is about 50-85, not (ii-a)'s 290-470. So:
3. **T3. (AX)(i) at stage 11 on all (h0, g0, s0) with h0 g0 s0 != 0, mod p.**
   - Step 1: a second plane in another direction, s0 = 2 (M60 prepared it), both primes, as T1: does the plane cost
     hold away from h0 = 3?
   - Step 2: M60's core with h0, g0, s0 all symbolic (guards h0 g0 s0), weighted, msolve master under the
     checkpointing driver with OMP_WAIT_POLICY=PASSIVE, both primes at once; a calibration (a line and a plane of
     the same formulation) beside it. Submit step 1 and step 2 together: step 1 prices, it does not gate.
   - Resources: as large as the run needs (380 GB nodes, larger nodes up to about 1.5 TB on request); several 48 h
     segments on one CPU type are allowed.
   - Stop: step 2 decided at both primes (with guards stated), or no answer after three segments per prime with the
     profile recorded; then the price and what a fourth parameter direction or stage 12 would cost.
   - What it gives: (AX)(i) at stage 11 mod p wherever the core holds (CLAIM, two primes); with T2 (h0 = 0) the whole
     of what Theorem 1 needs from (i) mod p, except s0 = 0 (outside (i)) and g0 = 0. Not exactness (Route D has no
     route to Q).

## What is known (pointers)

- **The core and its tools** (`swarm/M60/`):
  - M60's stage-11 core: `exp60.py` (raw export, qexp), `core60.py --order lin` (50 rows on a plane, guards = the
    plane's parameters), `ms60.py --wsub ... --write-only 1` (Kummer-substituted input, K70).
  - The plane h0 = 3 hit M60's 3 GB cap at weighted degree 17-19, with about 30k pairs pending.
- **The first test** (`swarm/M88/prior/line_calibration.txt`). The in-plane generic line (3, 2t - 7, 2 + 11t) gives
  `[1]` in 15.8 s at 0.16 GB with weights (s1v, nr2, nr3, ni2, ni3) = (2,1,3,2,5), 65521, 4 threads, 0.11.0. Doubling
  or tripling the weights is not faster (I75 tested; keep x1).
- **The template.** M61/IIA10W (`swarm/M61/cluster/README.md`, `gen.sh`) with M84's DMTCP driver
  (`swarm/M84/cluster/msolve_ckpt.sbatch`, K82):
  - (ii-a)'s plane of the same shape took 23-37 h at 111 GB with 0.11.0, and 6-7 h at 183-185 GB with master;
  - its calibration line took 256-285 s at 1.9-2.0 GB;
  - msolve master is the build for every run and needs no 0.11.0 run (`rules/CLUSTER.md`, K81).
- **ET0** (`swarm/M70/cluster/README.md` ET_H0, `swarm/M70/cluster/gen_targets.sh`):
  - 24 equations in 23 unknowns, expected inconsistent;
  - DRL with 0.11.0 gave no answer in 22 h (F4 degree 10-12, 74-130 GB, 175-237k pairs in the list);
  - the h = 0 even core has jets only over the curve C0 (841e645a; "curve" by count, heuristic), so on a line of h = 0 it has finitely many points:
    a positive control.

## What is wanted

1. **A generator and requests** (`swarm/M88/cluster/gen.sh`, `swarm/M88/cluster/README.md`, following M61's).
   - `gen.sh P OUT` writes two inputs: the plane h0 = 3 (`w11h3_P.ms`) and its in-plane line (`w11h3l_P.ms`).
   - It lints them and prints their sha256.
   - Reproduce the line target locally at 65521 before any request.
2. **T1 at 65521 and 65519 at once, with master under the checkpointing driver.**
   - Report the answer and the F4 profile: degree, pairs, largest matrix, peak memory, wall time per segment.
   - If `[1]` at both primes: the orchestrator's cluster-result check can add a second-solver entry to 97c10cc1. The
     exporter is still qexp (not a second exporter, K57).
   - If no answer: the profile is the price.
3. **The price, in `result.md`.**
   - The plane's time and memory against the in-plane line (the line-to-plane factor of (i)), compared with (ii-a)'s.
   - The extrapolation to three parameters (Route D), stated as heuristic. If the factor for the third parameter is
     like the second, give the order of magnitude of a full (i) run mod p.
4. **The T2 gate, locally.**
   - ET0 restricted to one or two lines of the h = 0 plane (say s = 2, and a generic line): DRL against a weighted
     order (K70 weight search; I75), with the even core alone on the same line as the positive control (solve mode:
     finitely many points).
   - Also try a reduced formulation, if one suggests itself: C0's equation by elimination, or ET0 over C0.
   - If a line closes in minutes, request the plane at 65521 and 65519 at once.

## Cluster requests (for pricing; the orchestrator submits, the brief does not ration them)

All requests are on `mit_preemptable`, `MSOLVE_VER=master` unless said otherwise, through
`swarm/M84/cluster/msolve_ckpt.sbatch` with one `<tag>` per input, prime and build. Checkpoint interval 3600 s. Options
`-g 2 -l 44 -m 300`. The checkpoint images are as large as msolve's memory: delete `<tag>.ckpt/` after the run.
Restores run on the same CPU type only.

| Request | Input | Resources | Expected (heuristic) | When |
|---|---|---|---|---|
| M88/GEN | `gen.sh 65521 OUT` and `gen.sh 65519 OUT` (exp60 about 50 s, core60 about 30 s, ms60 seconds; under 2 GB) | shell_job, 4 cores, 8 GB, 30 min | two inputs per prime, sha256 printed | first |
| M88/W11H3 line | `w11h3l_65521.ms`, `w11h3l_65519.ms` | 16 cores, 16 GB, 1 h, without the driver (gen_solve) | `[1]` in under 1 min: the node's speed | with the plane |
| M88/W11H3 | `w11h3_65521.ms` and `w11h3_65519.ms` (plane h0 = 3, stage 11, weights (2,1,3,2,5); guard g0 s0) | 16 cores, 380 GB, 48 h, the driver | 1-10 h, 10-60 GB (line x 300-500, memory x 58, +65 % for master); unknown by a factor of 10 | at once |
| M88/ET0W | the T2 formulation found locally, 65521 and 65519 at once | 16 cores, 380 GB, 48 h segments, up to three | unknown | after the local gate |

Worst case for T1: two jobs of at most 768 core-h each per 48 h segment. Likely far less: one node-day or under.
ET0: up to 2300 core-h per prime.

## Stop criterion

- **T1:** decided at both primes, or no answer after three 48 h segments with the profile recorded.
- **T2:** the local gate answered. If it is positive, the plane is decided or given up after three segments.
- Then write `result.md`, with the price for Route D.

## What we learn

- **If T1 closes.** We have the price of a plane of (i) (Route D can then be decided by the user) and a second solver
  for the one decided plane, the base of any plane argument.
- **If T1 does not close.** The plane wall moves from 3 GB to a measured profile at 380 GB, and K63 is closed for
  weighted planes too.
- **If T2 gives `[1]`.** (i) holds at stage 10 on the guard plane h0 = 0 (CLAIM). That is the only plane inside D_ell
  that generic validity cannot exclude, and it is Route C's stratum B5.
- **If T2's gate fails.** ET0 needs a structural reduction first (K18), and the lane says which.

## Kind, model, cores, limits

- **Kind:** a target pipeline lane, with deliverables 1-4 above and the stop criterion.
- **Model:** Opus, effort xhigh.
- **Cores:** 4-7.
- **Local runs** follow `rules/COMMON.md` (3 GB by default, `SW_MEM_GB` up to the free RAM; the plane does not fit
  locally). No time limit. Cluster requests go through `rules/LANE.md`.

## Standards

- `rules/COMMON.md`, `rules/LANE.md`, `rules/CLUSTER.md`.
- Inputs are written by M60's tools and `qslib.msolve.write_input`, linted, and hashed.
- Every answer is read with `python -m qslib.msolve answer`.
- A no-answer is unfinished, never a result.
- Everything mod p is a CLAIM.
- No user names or home paths in committed logs.
- State each answer's domain: the guard loci (g0 s0 = 0 on T1) are separate statements.

## Required reading

- `swarm/M88/PRIOR_ART.md` and `swarm/M88/prior/line_calibration.txt`.
- `swarm/M60/result.md` and `swarm/M60/NOTES.md`.
- `swarm/M61/cluster/README.md` and `swarm/M61/cluster/gen.sh`.
- `swarm/M84/REVIEW.md` (addenda).
- `swarm/M70/cluster/README.md`.
- `rules/CLUSTER.md`.
- K70, K63, K18, K60, K81, K82, K39, K57, K64.
- Facts 97c10cc1, 344bb284, 841e645a, dd5bb762, fc3ae9bc.
- R11 I39, I75, U32.
