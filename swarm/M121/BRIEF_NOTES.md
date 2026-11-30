Last updated 2026-11-30 00:25 by M121's brief writer (Claude Opus 5.5)

# M121 brief notes: (AX)(i) by pure-degree certificates on M119's raw Cauchy system

**No brief was written.** The first test already did the lane's step 1, and it trips the stop rule agreed with the
user ("if the line degree is not below 18, the lane says so and stops"). On all three of M120's (i) lines, M119's raw
stage-10 system has no pure identity kappa^a t^c up to degree 22. The stage-11 system has none up to 22 on the first
line. M120 found its line certificates at degree 18 (19 on ILINE7's line). The result also holds in cost terms:
at the matrix size where M120 found E7, the Cauchy system has no identity in either of the two weightings tried. A
launched lane would stop within its first hour. All probes are mod one prime, so they are CLAIM.

## Closest earlier work

- **M120** (`swarm/M120/result.md` E7, E8, P4; `REVIEW.md`). Exact (i) certificates on three lines at stage 17, in
  M112's selected-equation presentation: (0,2s,s) and (0,2s,-s/2) at degree 18, (-s,2s,-s/2) (ILINE7) at degree
  19. All three are ACCEPTED. M120's tools (`lane/luprobe.py`, `maccert.py`) are used here unchanged.
- **M119** (`swarm/M119/lane/AX_COMPUTATION.md`, `ZERO_H_SAMPLE.md`; `REVIEW.md` verdicts 1, 6). The Cauchy
  presentation: stage 10 is 22 rows in 18 unknowns after the top-mode pivots, with guards h g s. M119 also has
  exact point certificates, including (0,1,1).
- **Assessment D1** (`rounds/R13/astra_ultra_assessment.md` Sec. 4). Its questions Q1 and Q2 are the ones measured
  here.
- **Graph.** (i) over Q is open everywhere except: generic validity [fc3ae9bc] with Z not explicit; two exact points;
  M120's lines (not yet merged). Mod p: [73f54d5f] (census), [d8c90967] and [0ff527cf] (stage 11), [344bb284]
  (stage 10 on h0 = 0).

## What is new

The problem itself: the raw Cauchy system had never been fed to the pure-degree machinery. What is new here is the
measurement below.

## First test (about 1 h 15 min of work; every run on cores 0-7 and under 5 GB; scripts and commands in `brief/first_test.sh`)

**Export.**
- `brief/gen_raw.py` runs M119's `alg_jets.py L --raw-residuals` through `qslib.singular.run`.
  - Stage 10: 22 rows (3, 3, 8, 8 at stages 7-10) in 18 unknowns (a30, a31, then a_k0..a_k2 for k = 4..8, and a92).
  - Stage 11: 37 rows in 21 unknowns.
  - Each export takes seconds.
- `brief/to_json.py` writes M120's json format.
  - It clears 1/g row by row; the largest power at stage 10 is (1/g)^5.
  - Weights are the dilation weights: a_kj -> k - 1; h, g, s, kappa -> 1.
  - The z-parity (z -> -z) is exact: h, g, s are odd, and a_kj has the parity of n - j. Every row has a single
    parity.
- The lattice of true gradings is trivial (rank 21 of 21), so kappa is needed. Generator degrees: 6..18 (dilation
  weights), against 4..14 for M120's E7 line system.

**Controls** (Singular std mod 32003, `brief/point_unit.py`).
- The stage-10 system is the unit ideal at (h0, g0, s0) = (0, 2, 1) (25 s).
- It is not the unit ideal at (0, 2, 0) or (1, 3, 0) (dimensions 7 and 6).

**Probes** (`luprobe.py --mult 1 --zero r2`, mod 2^31 - 1, both z-parities). K_D = 0 at D implies K_D' = 0 for
every D' < D.

| system | line (h0, g0, s0) ~ t (.,.,.) | weights | first pure degree | columns per parity at the last D checked |
|---|---|---|---|---|
| stage 10 | (0, 2, 1) (E7) | dilation | > 22 | 56k |
| stage 10 | (0, 2, -1/2) (E8) | dilation | > 22 | 56k |
| stage 10 | (-1, 2, -1/2) (ILINE7) | dilation | > 22 | 56k |
| stage 11 | (0, 2, 1) | dilation | > 22 | 63k |
| stage 10 | (0, 2, 1) | LP weights (minimal kappa spread, `brief/lp_weights.py`) | > 19 | 78k |
| M120 E7: stage 17, M112's equations | (0, 2, 1) | M120's | 18 (exact) | 72k |

- **Speed.** Each probe takes 15-35 s per parity on 8 cores. The dense block is 4.1 GB in 64-bit storage (2 GB in
  32-bit).
- **Positive control of the pipeline.** With a30 = a31 = a40 = a41 = a42 = 0 added, kappa^a t^c appears at degree
  10.
- **Rows.** At equal column counts the Cauchy matrices have 2-3 times fewer rows than M112's (22 generators of high
  degree against 47 of low degree).

**Sizes beyond the test** (stage 10, dilation weights; 64-bit dense block per parity).

| problem | D = 18 | D = 20 | D = 22 | larger D |
|---|---|---|---|---|
| line | | | | 23: 9 GB; 24: 20 GB; 25: 42 GB; 26: 89 GB |
| plane h0 = 0 | 0.9 GB | 5.8 GB | 34 GB | |
| universal (h0, g0, s0) | 5.3 GB | 39 GB | 256 GB | |

The universal degree is at least the line degree, so it is at least 23.

**Caveats.**
- One prime.
- Two weightings out of infinitely many.
- Stages 10 and 11 only. Stage 12 was not tried.
- The true first line degree is unknown beyond "> 22". It is 9 GB or more to find.

## Likely failure point (already reached)

The Cauchy presentation buys a low stage with 1/g pivots. Clearing the 1/g raises the generator degrees (up to 18
at stage 10), and the system has few generators. So the first pure degree on a line is high (> 22). At degree 23 or
more, the universal problem is about 600 GB per parity or more. With M120's gap of 3 between line and universal degree, it
is several TB. The plane h0 = 0 would be hundreds of GB with no known endpoint. That is the same kind of job as M120's
open question 3, which uses M112's plane at stage 17.

## Recommendation

**Do not launch M121.** The user's own rule decides it, and the test covers it in degree and in cost.

Options for the user:
- **D2, family pricing** (assessment Sec. 4; M120 referee next step 2). It is not affected by this result and is
  the remaining (i) route of the assessment. It is held as a separate lane.
- **M120's LUPROBE21B, now M122's restart.** It tells whether a two-parameter pure identity exists at degree 21 in
  M112's presentation. Wait for it before paying for any plane (i) job.
- **A short measurement lane** (2-3 h, workstation first), only if the loophole should be closed: other weightings,
  stage 12, and the true line degree on the cluster (D = 23-26: 9-89 GB). In my judgement the odds of beating
  M120's line cost are about 10%.

## Found outside the task

- **`maccert.line_generators` (M120) always adds the variable r2**, even to a system that has none, as in every
  non-M112 system. The certificate stays sound, but the matrices are inflated: 12.5 GB instead of 4.1 GB at D = 22
  here. Pass `--zero r2`. This matters for M122 (luprobe resumability) and for anyone reusing the tools on other
  exporters.
- **M60's stage-11 plane core** [d8c90967] is the second engine suggested for h0 = 0. It has no grading either.
  Even in light weights its generators have degrees 6..24 and kappa spreads up to 17 (`brief/m60_grading.py`), worse
  than the Cauchy system. So the M120 referee's next step 4, run with M60's core as input, is unlikely to be cheap.
- **A missing rule.** `rules/BRIEF_REPO.md` lists solved, badly posed and needs research as the reasons to write
  no brief. It does not cover "the first test already trips the lane's agreed stop rule". I treated that case as
  answered. The rule could say so.
