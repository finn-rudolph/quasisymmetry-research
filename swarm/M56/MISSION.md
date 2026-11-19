Last updated 2026-11-19 10:28 by the orchestrator (Claude Opus 5.5)

# M56: probe: does det S vanish on REAL invariant stage-9 jets of (AX)(i)? Time box 2 h (round 8)

You are lane M56 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`. This is a short probe the user asked for (panel
ideas Opus 3 / Fable 5, `rounds/R8/panel/answer_opus.md` Sec. 3, `answer_fable.md` Sec. 5); no separate prior-art check:
spend your first 15 minutes on M40 Sec. 6 and M37's real-jet work, which are the prior art. Read `swarm/M40/result.md`
(Sec. 4-6: the mechanism, (R), the real scan), `theorem.md`, `REVIEW.md`, `NOTES.md`, `t17_exact_point.py`,
`t18_real_scan.py`, `t19_rankC.py`, `runs/real_scan.*`; M37 (`swarm/M37/result.md`, `a4_tr.py`); M36 (`jetlib.py`,
`runs/symtype.npz`); M32 (`gx7_export_sym.py`, `gx10_lin.py`); `KNOWLEDGE.md` K8, K24, K25, K33.

## Question

M40 (Theorem 2, ACCEPTED): (AX)(i) holds wherever the invariant stage-9 jets are transversally rigid (R): rank M = 28
= rank C + 2, equivalently det S != 0 for the 2 x 2 Schur complement S of M over C. (R) fails at exceptional
parameters found mod p / over C. Theorem A only needs REAL fields, hence real jets at real parameters. If det S never
vanishes on real invariant stage-9 jets with g s != 0, then (i) holds for all real parameters by stage-9 data and
M40's mechanism, with no stage-10 elimination: a sign statement instead of the Q != 0 wall (K63). Known (M40 Sec. 6):
all 55 real jets at (1, 6, 1) and 66 at (1, 6, 3/5) are rigid (mod-p rank, exact); float64 failed (cancellation:
rank C = 27 instead of 26; spurious sign changes); the sign of the 28-column determinant D says nothing (D = det C_I
det S). M40's prescription: a predictor-corrector in >= 50 digits on the Q-lifted polynomials, following det S and
det C_I separately along real branches.

## What to do (2 h)

1. Build that tracker (mpmath or flint arb at >= 50 digits on M40's model over Q): follow the real invariant stage-9
   jets along a few real segments in (h0, g0, s0) from (1, 6, 1) and (1, 6, 3/5) (and one segment that moves h0 and
   g0); record det S (normalised sensibly, e.g. by the scale of C_I) and det C_I along each branch; detect real
   discriminant points (branches merging) and stop a branch there.
2. A sign change of det S on a branch (with det C_I bounded away from 0): locate it, confirm exactly (M40's exact
   point tools / mod-p rank at a rational point near it). That is a real point of H_R: the route is closed (report the
   parameter point and stop).
3. No sign change on all branches tested: report the coverage honestly (number of branches, parameter range, the
   discriminant points met) and what a proof would need (a sign statement on which variety).
4. Calibrate the tracker first on a known non-rigid point if one exists over R; otherwise on a planted perturbation.

## Deliverable and stop

`swarm/M56/result.md`: alive / dead / undecided for the real-jet route, with the evidence and its level. Stop after
2 h, at the first confirmed real zero of det S, or when your context is nearly used up.

## Practical

Model: Opus, effort max (Fable usage limit until 22 Nov). Cores 8-11; 3 GB per run; one heavy run at a time. Write only
inside `swarm/M56/`. msolve only through `qslib.msolve` or `swarm/sw run`. No cluster request expected.
