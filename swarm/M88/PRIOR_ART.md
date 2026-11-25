Last updated 2026-11-25 08:25 by the prior-art checker of M87 and M88 (Claude Opus 5.5)

# M88 prior art: (AX)(i) on planes by weighted F4 on the cluster

The question is in `rounds/R11/LANES.md` ("Planned lanes", M88), with K63's trigger, R11 I39 and Route D's pricing
step in `rounds/R10/STRATEGY_i.md`. M88 got a combined check with M87 (`swarm/M87/PRIOR_ART.md`), and M88's planes
were to follow from what Route C needs. Nothing here has been refereed. The first test's record is
`swarm/M88/prior/line_calibration.txt`.

## Closest earlier attempts

- **M60 (round 8).** It built the stage-11 core (52 rows in s1v, nr2, nr3, ni2, ni3; guards h0 g0 s0 only).
  - Weighted F4 decided lines in 2-19 s.
  - Eight plane formulations stopped at the local 3 GB cap after 4-14 min, at weighted degree 17-19 with about 30k
    pairs pending. Among them: h0 = 3 at (2,1,3,2,5), s0 = 2 at (2,1,3,2,4), the CORE10 order, and the chart s0 = 1
    with and without parity.
  - The in-plane generic line closes at the same degree in seconds.
  - M60's suggested calibration: the plane h0 = 3 at (2,1,3,2,5) on a node with 64-128 GB.
  - No cluster run was made, because the brief's gate was local (`swarm/M60/result.md` Sec. 3, 5).
- **M61/IIA10W and M84 (rounds 9-11).** (ii-a)'s chart-AN plane, with the same shape as here (5 unknowns, 2
  parameters), weighted (4,8,2,2,4):
  - msolve 0.11.0 gave `[1]` at 65521 in 23 h and at 65519 in 37 h, at 111 GB;
  - msolve master took 6-7 h at 183-185 GB;
  - the DMTCP checkpointing driver is `swarm/M84/cluster/msolve_ckpt.sbatch` (K81, K82, K70).

  This is the one closed weighted plane, and the template here.
- **X38 (round 9).** It decided the plane h0 = 3 at stage 11 by certificates, mod two 31-bit primes (97c10cc1, CLAIM,
  about 100 core-h). The fact's missing items include a second exporter and "other planes".
- **M70/ET_H0 (round 10).** ET0 (E_T at h = 0, 24 equations in 23 unknowns) was run in DRL (0.11.0, -m 2000, g1) at
  65521, at 65519 and on the control. All three gave no answer at the 80000 s limit, at F4 degree 10-12, 74-130 GB,
  with 175-237k pairs in the list (`rounds/R10/JOBS.md`, 11-23). I39 is the carried idea to rerun it with master and
  checkpoints.
- **Earlier no-answer runs.** Round 7's unsplit symbolic runs (M25 AX, M27 AXP1, AXh0) gave no answer in 22-24 h. K18
  and K63 say: "do not brief a cluster run of the full system or of a plane calibration in DRL".
- **X41's sigma11 planes.** These are a different system, the linearisation along L, run in DRL. They timed out at F4
  degree 12, 25-30 GB, after 23 h (`rounds/R11/JOBS.md`, 11-24 19:34 and 11-25 07:27). The rows there say that a
  weighted order under M88 is the better route.
- **Route D's price** (`rounds/R10/STRATEGY_i.md`, heuristic): a plane about 10 h at 11 GB; three parameters about
  200 days at 600 GB. **R11 I75 and U32:** doubling the unknown weights against the parameters halved (ii-a)'s line.

## What is new

Nothing, as a method. Under these exact conditions it is new: a weighted plane of (i) on the cluster has never been
run (K63, "Not tried"), and neither has ET0 with master and checkpoints.

What the check changes:
- **Route C does not choose the planes now.** The M87 check finds Route C walled at the edges, so the transverse
  planes g0 = c and s0 = c are premature.
- **If Route C is revived, the planes are s0 = 2 and g0 = -7 at stage 11.** M60 prepared s0 = 2. Both contain lines
  that M60 decided in seconds, which serve as calibrations. Stages may mix: the result holds at the highest stage
  used. Each plane must also be decided across h0 = 0: either the points of C0 on it, or ET0.
- **ET0 is the one plane target with standalone value.**
  - h0 = 0 is the only guard plane of the core inside D_ell, and generic validity cannot exclude it (fc3ae9bc's Z
    contains it).
  - (i) there is an open part of the graph (344bb284).
  - It is also Route C's stratum B5.

## Expected failure mode

- **The plane h0 = 3.** Pair growth at weighted degree 19 or more, as in M60's local runs, could push memory past
  380 GB or time past several 48 h segments. Both rough extrapolations come from one calibration pair taken from
  another system:
  - the (ii-a) line-to-plane factors give 1-3 h and about 10-20 GB (0.11.0);
  - M60's 3 GB wall at 11 min is consistent with that, but it does not bound it.
- **ET0.** It is far larger: 23 unknowns, and DRL was still at degree 10-12 after 22 h. Without a weighted or reduced
  formulation, master and DMTCP buy only a factor of 3-6 in time (K18: formulation first).

## Cheapest decisive first test (run)

The in-plane generic line of h0 = 3, (3, 2t - 7, 2 + 11t), at stage 11 mod 65521, weighted, run locally on 4 threads.
Record: `swarm/M88/prior/line_calibration.txt`.

| Weights | Answer | Time | Memory |
|---|---|---|---|
| (2,1,3,2,5) | `[1]` | 15.8 s | 0.16 GB |
| doubled | `[1]` | 17.2 s | 0.15 GB |
| tripled | `[1]` | 22.7 s | 0.19 GB |

So I75's scaling does not help here, and the weights (2,1,3,2,5) stay. The input is 18 times faster and 12 times
smaller than (ii-a)'s calibration line (285 s, 1.9 GB). That makes a weighted plane of (i) plausible within one 48 h
segment, heuristically. It is not a decision: only the cluster run decides. An ET0 line gate was not run: it needs a
formulation step, which is the lane's first local task.

## Required reading

- K70, K63, K18, K60, K81, K82, K39, K57, K64.
- `swarm/M60/result.md` and `swarm/M60/NOTES.md`; the tools `swarm/M60/exp60.py`, `core60.py`, `ms60.py`.
- `swarm/M61/cluster/README.md` and `gen.sh` (the template of a plane request).
- `swarm/M84/REVIEW.md` (the addenda: how a master `[1]` is checked).
- `rules/CLUSTER.md`.
- `swarm/M70/cluster/README.md` (ET_H0) and `swarm/M70/result.md` Sec. on h = 0.
- Facts 97c10cc1, 344bb284, 841e645a, fc3ae9bc.
- R11 I39, I75, U32.
- `swarm/M87/PRIOR_ART.md`, items 1-2 of "What is new".

## Recommendation

**Launch M88 as an Opus pipeline lane, re-scoped:**
- **T1, the plane h0 = 3.** This is the price of a weighted plane of (i) for Route D, and a second-solver check of
  97c10cc1 at a third and a fourth prime. It is submittable as soon as the lane has written and tested the generator.
- **T2, ET0 on h0 = 0.** The lane first tests a formulation locally on lines of h = 0, then runs the plane on the
  cluster. Its value stands alone: 344bb284, inside D_ell.
- **T3, the transverse planes.** Only if the user revives Route C.

**What changed against the agreed question:**
- the planes no longer follow Route C, which is walled;
- CORE10 at stage 10 is replaced by M60's stage-11 core: K63 and STRATEGY_i agree that stage 11 is cheaper, and X38's
  plane is at stage 11;
- ET0 moves from an alternative to the target with standalone value.

**If the user does not want Route D priced and finds the check of 97c10cc1 not worth a node-day, run T2 alone.**
