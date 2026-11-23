Last updated 2026-11-23 09:41 by the prior-art checker of M79 (Claude Opus 5.5)

# M79 prior-art check: how many points does a plane section of E_T have? (I44, U20, I40)

Question as agreed (orchestrator and user, 23 Nov; the round-10 panel's route #3 re-aimed: `rounds/R10/panel/SHORTLIST.md`
R1, R2, #3; `rounds/R10/IDEAS.md` I44, I40, U20; `rounds/R10/panel/answer_opus.md` Sec. 1-2, `answer_fable.md` Sec. 0):
D_T, the number of points of E_T over a plane of (h, g, s), or firm bounds or its order of magnitude, by a method that
needs no plane Gröbner basis. E_T is the proved container of (AX)(i)'s failure set (dd5bb762): a curve on the
536-sheeted stage-9 cover X9 cut by two rank conditions (odd core N, e5f61417; even core EC9, 176699ef). Known: the
components through the F_p-points (23, 26, 11) mod 43 and (1, 3, 39) mod 53 have degree >= 126 (29d8475f, exact mod p,
CLAIM over C). Opus's route 1 assumes D_T = 126-500; Fable's Porteous count says 1e5-1e6 (heuristic). The panel's kill
line is D_T > ~5000 (more than ~1500 core-h for route 1). Evidence words of `rules/COMMON.md`.

## Closest earlier attempts

- **M70** (round 10; `swarm/M70/result.md` Sec. 0-2, `REVIEW.md` verdicts 2-3, 6-7): the exact cores (EC9: 5
  equations in (e3_1, e3_2, e3_3, e4_2, e4_4); N: 6 x 6, composed with EC9) and E_T's square kernel form, 11 equations
  in X = (5 jets, w0..w3, g, s) over h (`et_newton.py`). Every F4 form of E_T died at 3 GB on a line or a plane
  (F4 degree 12-14). Newton branches mod 43, 53 to t^8192 and a dense relation finder: no relation of total degree
  <= 125 between h and g + 7s (K73); for the pencil h = c only Dh + Dl >= 126 and max(Dh, Dl) >= 45 (Dl = the
  number of points over h = c is not bounded separately). The dense rank is the limit (n about 8000 in 3 GB).
- **M70's cluster jobs** (`rounds/R10/JOBS.md`): ET_PLANES P43 (plane h = 23 mod 43, -e 10) OUT_OF_MEMORY at 398 GB in
  F4 degree 36 (matrix 4.2 M x 21 M); P31 (plane h = 1 mod 2^31 - 1, solve mode) preempted four times, restarted from
  scratch at 11-23 02:00; ET_LINES, ET_H0 pending. P31's answer, if it comes, gives D_h at h = 1 for all components.
- **M65** (round 9; `swarm/M65/result.md` Sec. 4.1, 4.5): the certified real E_T jet at (1, 2.98762..., 1.15386...)
  in D_ell (Krawczyk on the 56 x 56 system 'ET', 3600 bits; 45dd7b17) and an uncertified real walk along E_T(R) at
  400 bits for h in [0.405, 1.807], turning back in h at h = 0.405 (a real branch point of E_T -> h-line). Real arc
  only; no complex continuation, no count.
- **M31** (round 7; `swarm/M31/NOTES.md` 09:06, `hc_i_slice.jl`, `hc_mv.jl`): HomotopyContinuation.jl (Julia) on one
  slice of the stage-9 cover: the polyhedral start (2080 paths) found only 396 of 535 points (norms up to 1e6, badly
  scaled); mixed volumes of square subsystems 332-838, never 535. Lesson then: for those systems exact slices were
  cheaper than homotopy continuation. Not E_T, and not monodromy from a known point.
- **M68** (round 10 check; fact 13abce5a): the stage-9 cover's monodromy is S_536, by Frobenius cycle types of
  fibres mod p. A method for X9 (whose fibres msolve solves in seconds), not for E_T (whose fibres are the walled
  plane problem).
- **M73** (check; I41) and **M74** (check; I42): F1..F5 and the odd stage-10 system along E_T's two Newton branches
  (values only; an add-on for a section). They need a section, they do not size it.
- **X41 / K75**: an exact count (1612) of a two-parameter finite fibre by Galois transport of a p-adic root: a
  zero-dimensional object with a small proper model; E_T's plane section has no such model yet.
- **The panel**: Opus (`answer_opus.md` Sec. 1) prices route 1 at 7-30 core-min per section point at a 31-bit prime
  [measured]; its "numerical monodromy until the count reaches D_T" (Sec. 2) presupposes D_T. Fable (`answer_fable.md`
  Sec. 0): 15 d^2 x 536 with d = 4-11 "zeros on a line per sheet" (heuristic; no actual degrees, no excess).
- Knowledge: K73 (Newton branches, lower bound only), K63 (planes are the F4 wall), K54 (censuses: an F_p-point count
  sees about one point per F_p-irreducible component per plane whatever D_T is, so point counts mod p cannot size a
  section), K47 (follow a root across several scales). `knowledge/attempts.md`, (AX)(i), the M70 line.
- Tools on the workstation: no Bertini, PHCpack, Macaulay2. Julia 1.12.1 with HomotopyContinuation.jl in the default
  environment (M31's), not among the pinned packages (`pyproject.toml`): using it needs the orchestrator's yes. The
  test below uses only numpy and scipy.

Nobody has continued E_T over C, counted points of an E_T fibre, or bounded D_T from above.

## What is new

Numerical monodromy of the projection E_T -> h-line over C, from M65's certified real jet, in M70's 11 x 11 kernel
form (not M65's 56 x 56 system), with capture-recapture statistics of loop endpoints as the size estimate and the
distinct verified endpoints as a lower bound. No Gröbner basis, no prime: it sizes the component through the real
point directly. It measures D_h (points over h = c), which is what route 1 needs (it lifts along t = h - 1 from the
section h = 1); D_T for a general plane is >= D_h and can be measured the same way with a general pencil.

## Cheapest decisive first test (run; about 70 min, cores 8-11, < 0.5 GB)

Scripts in `prior/` (logs `prior/*.txt`); the cores rebuilt from git into scratch by M70's pipeline (`qmodel.py 15 4`,
`oddcore_q.py`, `evencore_q.py`, `evencore_q.py --compose`; 2 min). Commands, from the repository root, with TMP the
directory holding `evencore_q.pkl` and `Ncore_q.pkl`: `prior/start.py TMP` (writes TMP/start_ET1.npy);
`prior/sanity.py TMP`, `prior/sanity2.py TMP`; `prior/monodromy.py TMP TMP/start_ET1.npy RUN.jsonl 24 4 7` (24 min,
4 workers, seed 7; writes RUN_known.npy; the points are in `prior/mono_run1_known.json`); `prior/reverse.py TMP
RUN.jsonl 4`; `prior/known_summary.py RUN_known.npy`. Loops run in parallel and starts are drawn from the known set, so
a rerun with the same seed is not identical (the statistics, not the indices, are what reproduce). Caution:
`swarm/M70/oddcore_q.py` rewrites `swarm/M70/runs/oddcore_q.json` (only its "seconds" field); I restored it with
`git checkout`.

1. **Float64 is enough for the kernel form** (`prior/etsys.py`, `prior/start.py`, `prior/start.txt`). The 41 base
   polynomials (EC9, N_ij; 130 727 terms, coefficients < 2^53, hence exact in float64) are one sparse matrix in
   (jet monomial, parameter monomial) form: F, the 11 x 11 Jacobian and dF/dh in 1.1-1.4 ms per evaluation. M65's
   certified jet, mapped to (e3_1, e3_2, e3_3, e4_2, e4_4, w, g, s), has residual 1e-17 relative to the sum of
   |terms|; Newton stays within 3e-11 of the certified (g, s). The raw Jacobian has condition 5.6e14 (row scales of N
   up to 1e17), after row and column scaling far less; along complex paths the scaled condition reaches 1e8-1e10,
   so Newton updates stall at a noise floor of 1e-8 relative: the corrector's tolerance has to follow 1e-15 x cond
   (without that every long loop failed).
2. **The tracker reproduces M65's real arc and finds new fibre points** (`prior/monodromy.py`: RK4 predictor in h,
   Newton corrector with a contraction test, adaptive step; `prior/sanity.txt`, `prior/sanity2.txt`). Tracked along
   the real axis from h = 1 to h = 1.49926 it gives (g, s) = (5.06898, 1.47252), M65's walk (5.06900, 1.47253) at
   its 5-digit h. A small loop returns to the start (residual 3e-17). A loop around M65's turning point h = 0.405
   (1 -> 0.405 + 0.1i -> 0.3 -> 0.405 - 0.1i -> 1) lands on a new point of the fibre over h = 1, complex,
   (g, s) = (1.812 + 4.447i, 2.014 + 0.548i), residual 6e-17. The square loop with corners 3 +- 3i, -3 +- 3i
   returns to the start (76 s, 10948 steps); the loop 1 -> 2i -> -2 -> -2i -> 1 failed after 119 s (the step size
   fell below 1e-10). Four random triangles all return to the start.
3. **The measurement itself** (`prior/monodromy.py`, 24 min on 4 workers, seed 7; `prior/mono_run1.txt`,
   `prior/mono_run1.jsonl`): random triangles 1 -> p1 -> p2 -> 1, |p - 1| log-uniform in [0.2, 2], start chosen at
   random among the known points. 128 loops: 12 failed (9 %), 93 returned to their start (73 %), 23 moved (18 %):
   22 new points and 1 hit. **23 distinct points of the fibre over h = 1** (accepted at residual < 1e-12 relative to
   the term scale after Newton, printed values 2e-17 to 6e-17; smallest pairwise scaled distance 0.33;
   `prior/known_summary.txt`); with the loop around the turning point (item 2), 24. The system is real at real h, so
   the fibre is closed under complex conjugation: besides M65's real point the 23 non-real points found form 22
   conjugate classes (13 and 16 are a pair), so the fibre has **at least 1 + 2 x 22 = 45 points** of this component
   (numerical lower bound; far below M70's 126). The single hit (point 6 -> 3) and the conjugate pair (13 -> 16)
   are both returns along the edge that created them (6 came from 3 by a loop through the same region; the loop
   13 -> 16 encloses a real segment of h in (1, 1.7), where the two conjugate sheets meet): no informative
   collision, so the run cannot yet tell D_h = 500 from D_h = 1e5. Reversed loops return to their start at all four
   tested moves (`prior/reverse.txt`). Speed: 4.96 loops per minute on four cores (mean 39 s, median 27 s,
   at most 224 s; median 2046 steps per loop); 0.89 moving loops per minute.

## Expected failure mode

- **Locality of loops, hence slow statistics.** Most loops return to their start (73 %): a loop moves a sheet
  only if it encloses a branch point of that sheet, and the moving loops all passed through Re h in (0, 1), the
  region of M65's turning point and of h = 0 (where the chart's pivots h^a vanish). So the known set grows by about
  0.9 points per minute on four cores. Capture-recapture needs about m^2 / 2 >= 4.6 D_h, i.e. about 215
  moving loops, before zero hits says D_h > 5000 at 99 % (Poisson, uniform landing); at the measured rate that is
  about 4 h on four cores: a 150-minute lane must first make the tracker 2-3 times faster and the loops
  more often moving, or use the cluster (the tracker is numpy only and embarrassingly parallel).
- **Bias.** Loops reuse the same few branch points (the same transposition sends a point back: the run's only hit
  and its only conjugate pair are such returns), so hits are more frequent than under uniform landing and the
  estimate of D_h is biased low; loops confined to one region of the h-plane generate a subgroup whose orbit may be
  smaller than the fibre. Both make "no hits" a conservative reading (D_h is at least as large as estimated) and
  "many hits" an underestimate that has to be confirmed by completing the fibre and a trace test.
- **Tracking failures** (9 % of loops: the step size fell to 1e-10 where the scaled Jacobian is nearly
  singular, or a coordinate exceeded 1e9): if failures concentrate on some sheets the estimate is for the
  trackable part. Path jumping is not excluded by the contraction test alone; reversed loops must return.
- **Scope.** Monodromy sees only the component of E_T through M65's real jet. Other components (for instance those
  through the mod-43 and mod-53 points, if they differ over C) need their own start points; none is known over C.
  D_h <= D_T; equality fails if E_T has points at infinity over finite h.
- **No upper bound.** No method here bounds D_T from above. A Porteous count with the actual degrees is heuristic
  (excess intersection at rank C' < 4 and at infinity is not controlled); a mixed volume of the 11 x 11 system would
  bound isolated solutions in the torus, but multihomogeneous Bezout is about 1e9 and BKK is expected far above the
  truth (M31: 628 > 536 already for X9).

## Required reading

- Facts: `swarm/sw facts show` dd5bb762, e5f61417, 176699ef, 29d8475f, 45dd7b17, 13abce5a.
- `swarm/M70/result.md` Sec. 0, 1.2, 2; `swarm/M70/REVIEW.md` verdicts 6-7, Errors 3, 7, Open ends; `swarm/M70/et_newton.py`
  (the same system, exact mod p).
- `swarm/M65/result.md` Sec. 4.1 (the certified point), 4.5 (the real walk, the turning point at h = 0.405).
- K73, K63, K54 (`knowledge/methods.md`, `mathematics.md`); `swarm/M31/NOTES.md` 09:06 (HC.jl on X9).
- `rounds/R10/panel/SHORTLIST.md` (#3 and its kill line), `answer_opus.md` Sec. 1-2, `answer_fable.md` Sec. 0;
  `rounds/R10/IDEAS.md` I44, I40, U20.
- This file and `prior/` (the tracker to start from).

## Recommendation

**Launch M79 as briefed in `MISSION.md`** (measurement lane, Opus max, cores 8-11, 3 GB, 150 min, local; a cluster
request allowed). Reasons: the test shows that the measurement is technically open with the pinned packages
(float64 is enough for M70's kernel form, the tracker reproduces M65's arc, reversed loops return, new fibre points
come out at residual 1e-17), and it is the only route to D_T that does not wait for P31 or for a plane Gröbner basis.
But the test did not measure D_T: it found 24 points of the fibre over h = 1 (>= 45 with conjugates; numerical) and no
informative collision, because three loops in four return to their start and the moving ones reuse the same branch
points. The lane's job is therefore the statistics, and first the speed: at the test's rate a 150-minute lane
separates D_h <~ 1000 from D_h >~ 1e4; the panel's line at 5000 needs a tracker 2-3 times faster with more often
moving loops, or a cluster run (numpy only, every loop independent; 64 cores for 2 h give about 15 times the local
rate). Both outcomes decide something: D_h <~ 1000 prices route 1 (D_h x 7-30 core-min) without P31, D_h > 5000
prices it out and makes E_T a pointwise filter.

What the brief gave up or changed against the question:
- **D_h, not D_T, first.** The h-pencil fibre is what route 1 lifts; D_T of a general plane (>= D_h) only if the fibre
  is completed (item 3, trace test on a general pencil).
- **One component only.** Monodromy sees the component of E_T through M65's real jet. The F_p-points mod 43 and 53
  cannot be "lifted" to C (they give p-adic, not complex, points), and no other complex E_T point is known; whether
  their components are the same over C is not decidable this way.
- **No upper bound.** A Porteous count with the actual degrees stays heuristic (excess at rank C' < 4 and at
  infinity), and a mixed volume of the 11 x 11 system is expected far above the truth (multihomogeneous Bezout about
  1e9; M31's BKK was 628 > 536 for X9 alone); neither can decide the 5000 line.
- **No Hermite-Padé lane (I40).** A structured solver could push M70's bound from 125 to perhaps 250 at the cost of a
  new solver; it stays a lower bound far below the kill line, so it decides nothing here.
- **No point counts mod p.** An F_p-point count of a section sees about one point per F_p-irreducible component
  whatever D_T is (Chebotarev); only Frobenius cycle types of a solved fibre size it, and solving the fibre is the
  walled problem.
- **HomotopyContinuation.jl** is installed with Julia (M31 used it) but is not pinned; the brief leaves it to the
  orchestrator. Its monodromy solver and certified tracking would likely be faster than the numpy tracker; M31's bad
  experience was with a polyhedral start on badly scaled coordinates, not with monodromy from a known point.
- If P31 answers first, its vdim is D_h at h = 1 mod 2^31 - 1 for all components, and the lane's measurement becomes
  a cross-check (the lane's count must not exceed it).
