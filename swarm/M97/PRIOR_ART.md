Last updated 2026-11-26 10:56 by the prior-art checker of M97 (Claude Opus 5.5)

# M97 prior art: Z_0, F1..F4 on (AX0)'s stage-9 jets (R11 I82)

The question (R11 I82, agreed with the user on 26 Nov): is **Z_0**, "M63's F1..F4 have no common zero on (AX0)'s
stage-9 jets with s != 0", the right finite statement for the edge g -> 0 of (AX)(i)? Does it hold, at least mod p?
What would it give for (i) and for the edge? Evidence words as in `rules/COMMON.md`; nothing here is refereed. Scripts
and logs of the first test: `swarm/M97/prior/` (commands in each script's docstring; every run through
`swarm/sw run M97`, cores 8-11).

## Closest earlier attempts

- **M94** (exploration, refereed 26 Nov): explained the wall g = 0 of E_T(R) (68342c39, 0d44ccda, b5b9aa4b, 9c93afb9)
  and proposed Z_0 as its I-a (`swarm/M94/result.md` Sec. 4, 8 item 1). Evidence for Z_0: F1..F4 non-zero at 16
  distinct class-1 ends and at the two certified real (AX0) jets (numerical, jetF.py). No mod-p or ideal-level run;
  the referee graded the reduction "heuristic, a plausible programme" (`swarm/M94/REVIEW.md` verdict 11).
- **M48** ((AX0)(i) at stage 10, round 8): model J (X29's exporter), g_1 promoted to a parameter, stage-10 core in 3
  unknowns. The stage-9 exceptional curve was seen only as census points (14 points in 16 rows mod 101; lines s = 1,
  2, 3 mod 101, 103: `swarm/M48/runs/census9_planes.txt`, `hunt9.txt`), never as an ideal. Stage 10: lines s = 1, 2,
  h = 1, the plane h = 0, chart Q = 0 for all (h, s, g_1) `[1]` at 65521 and 65519; chart Q != 0 (AN) **no answer at
  84000 s, 46 GB on the cluster** (ea4faafd; `knowledge/attempts.md`, (AX0)(i)). F1..F4 never appear in M48.
- **M67** (09dced9c): census of the quadruple core[5, 6, 8, 9] (span F1..F4) on CORE10's cover at 21 primes 29-113,
  h0 g0 s0 != 0 only: no common zero. CORE10's rows carry the factor g (9c93afb9), so CORE10 cannot see the wall:
  Z_0 is 09dced9c moved to g0 = 0 in the jet normalisation.
- **M63** (f306189d, c6e4bc52): F1..F5 defined and checked for h g s != 0 and at s = 0. **Not evaluated at g = 0**
  before this check, except numerically by M94.
- **M96** (running): the stratified Cramer rule S v = L F (bulletin 09:09, 09:40; unrefereed). Its N1: read at g = 0,
  it would force q + 4hs = 0 at any common zero of F1..F4 off H (`swarm/M96/result.md` Sec. 0). At the wall g s -> 0,
  so the rigid layer g s = sum nu_i F_i no longer excludes anything: Z_0 is exactly what it leaves open there.
- **M34** (`swarm/M34/theorem.md` Sec. 3): (AX0)'s normal form (0, h, 1, h, 2s - h), hypothesis g_1 != 0.

Answers to the brief's two search questions: (AX0)'s exceptional curve was never computed beyond census points and
the two certified real points; F1..F4 were never evaluated at g = 0 except numerically along M94's arcs.

## What is new

- The question itself (M94's I-a); and, from the first test, the curve as an explicit ideal mod p and the exact
  behaviour of F1..F4 at g = 0 (below).
- An implication nobody has used: **Z_0 empty (mod p, all h s g_1 != 0) implies (AX0)(i) at stage 10 (mod p, same
  locus) in M40's model.** Reason: at g = 0, F1..F4 do not depend on the free coordinates (e7_1 = the chain direction
  k0 included) or on the level-9 coordinates (exact mod p, first test, item 1), i.e. l1..l4 annihilate every
  stage-10 fibre column; so the stage-9 truncation of any (AX0) stage-10 jet has F1 = .. = F4 = 0. So a Z_0 `[1]`
  would also close M48's open chart AN (ea4faafd), from a second model. The converse fails ((AX0)(i) also has F5 and
  possibly further functionals at g = 0), so Z_0 is strictly stronger.

## Soundness of the reduction (what it uses, what it misses)

The reduction (M94 Sec. 4): near-failures y_n of (i) with g_n -> 0, h s -> h* s* != 0, bounded levels 3-5; F5 -> 0
excludes a pole of F5, so the end is class 1; there F1..F4 are continuous, so they vanish at the (AX0) jet y0.
- **Exact now:** at g = 0, F1..F4 are independent of e7_1 (k0) and of the other free and level-9 coordinates (first
  test). So F_i(y0) is well defined on (AX0)'s jets and does not depend on c' = lim g e7_1.
- **Still numerical:** continuity along class-1 sequences needs dF_i . k(g) = o(g) (k(g) = k0 - (30g/kappa_6) k1 + ..,
  y_hi ~ (c'/g) k(g)); finiteness on class 2 needs O(g^2). This is U35 (F1..F4 blind to the chain), observed on
  five arcs. One exact identity on M56's Q-model would settle it (cheap).
- **Still numerical: F5's pole on every class-2 end** (U36: residue proportional to the defect delta). Without it the
  class-2 piece D2 = S0 \ Gamma_1 (M94 Sec. 1.5, a surface) needs its own statement: "F1..F4 and the residue of F5
  have no common zero on D2", or the stronger and simpler "F1..F4 have no common zero on S0" (4 conditions on a
  surface). Both need the flat limit at g = 0, i.e. I83's chain chart; Z_0 is only the Gamma_1 part.
- **Proposition P's converse** (an (AX0) limit with delta ~ g^a, 1 < a < 2): open (M94 REVIEW Errors 3). Heuristically
  F5 ~ delta/g then blows up, so such ends are not near-failures; not shown.
- **kappa_6 -> 0 ends** (double zero of W at the wall): outside Proposition P and outside Z_0. New from the first test:
  at g = 0, e5_1 and e6_2 enter the reduced system only linearly with coefficient (monomial in h, s) x kappa_6, and
  on kappa_6 = 0 the stage-9 fibres at g = 0 are positive-dimensional at every (h, s) tested (exact mod 101, item 2).
  So near kappa_6 = 0 the limit set is not a curve (K45's "a point can be a family"). **Hypothesis:** M94's class-3
  end (e5_1 ~ 1/g) and its five "e5_1 not clean" ends are ends where kappa_6 -> 0 (e5_1 is undetermined there).
  Support, from M94's own data (`swarm/M94/classify2_70.txt`, column sigma_13/sigma_1 of A(g = 0); numerical): these
  six half-arcs have 4.5e-5 .. 1.3e-4, against >= 8.0e-4 on all 28 class-2 half-arcs and >= 1.4e-3 on the 19 resolved
  class-1 half-arcs (the two below, 45067- and 42487-, are the referee's stalled "unresolved" ones). A_0 k1 =
  kappa_6 e_(9,(4,0,1)) (68342c39), so kappa_6 = 0 drops rank A_0 to 12: small sigma_13 is what a near-zero kappa_6
  gives. kappa_6 itself at those ends was not computed (minutes with M94's tools).
- **Not covered at all:** the 28 stretches whose kernel-form point grows (unbounded low jet); the 20 unresolved
  half-arcs (class unknown); corners h* = 0 (my core needs h != 0; h = 0 is a separate small run) and s* -> 0 (I84);
  real vs complex is no issue (Z_0 over the closure is stronger).
- **Scope of the conclusion.** Z_0 closes one non-compact edge of a Route-B bound (bounded low jet, h s kappa_6 away
  from 0). It decides (i) at no point of D_ell. As an algebraic statement it is one boundary piece of the
  compactification that the lifting route (I67, M93's boundary list) needs, at g0 = 0.

So Z_0 is the right statement for the class-1 part of the edge, with kappa_6 != 0 as an essential hypothesis (not a
convenience); together with U35, U36 it gives the edge for bounded low jets; it does not replace them.

## Expected failure mode

- **Size at the ideal level.** The (AX0) stage-9 curve has about 2311 points over a generic h-line (mod 101), and the
  functions have degree 19-28 on the 5-unknown core. Every two-parameter run (F1 + F2, q + 4hs = 0, the curve on a
  line) exceeded the local 3 GB within 85 s. Since a Z_0 `[1]` implies M48's open chart AN, the ideal-level run may be
  as hard as C10SYM (no answer at 84000 s). Fallbacks: h-lines over F_p(h) (M48's suggestion; K58), or h-line censuses.
- **Census power.** A census sees an orbit of Z_0 only at primes where one of its points has h in F_p (K54); a
  negative needs 15-25 primes or the ideal.
- **Soundness, not truth, is the likelier weak point:** class 2 (U36), kappa_6 -> 0 ends, unbounded low jets.

## Cheapest decisive first test (run, 10:01-10:56)

Engine: M40's model (`swarm/M40/m40_engine.py`) at g = 0 with (h, s) as polynomial parameters, mod p; M63's F1..F4
from the stage-10 rows exactly as in `swarm/M63/e4_functions.py`, composed symbolically (`prior/z0_build.py`); no
division by g anywhere. Core (`prior/z0lib.py`): constant pivots, then pivots constant x h^a s^b, then e5_1, e6_2 with
pivots (monomial) x kappa_6 on the chart kappa_6 != 0.

| # | what | result | level |
|---|---|---|---|
| 1 | Stage-9 even system at g = 0, (h, s) symbolic | 19 equations in 19 unknowns after 9 constant pivots; free at g = 0: e7_1, e8_0, e8_2, e8_5, e8_6, and e7_4 drops out of the core (six fibre directions: M56's five and k0). **F1..F4 involve none of them and no level-9 coordinate** (at 65521, 65519, 101 and four primes near 2^26) | exact mod p |
| 2 | The core | 8 equations in e3_1, e3_2, e3_3, e4_2, e4_4, e5_1, e6_2 (11 monomial pivots); e5_1, e6_2 enter linearly with coefficient monomial x kappa_6; on h s kappa_6 != 0: **6 equations in e3_1, e3_2, e3_3, e4_2, e4_4** (degrees 11-25). Without the guard kappa_6 the fibre is positive-dimensional at (4, 8) and (91, 1) mod 101; with it (4, 8) is empty and (91, 1) has one jet | exact mod 101 |
| 3 | Second model for the curve: M48's 14 stage-9 census hits mod 101 (model J) and 14 non-hits | **each hit has exactly one (AX0) jet in M40's model, each non-hit none**; at the 14 jets F2 = 0 once ((50, 16)), F3 = 0 once ((90, 15)), no pair | CLAIM mod 101 (two models) |
| 3b | At the same 14 jets (the orchestrator's request): q + 4hs and Pi (`prior/z0_pi.py`) | q + 4hs != 0 at all 14; rank C = 26, rank M = 28, dim Pi = 0, so **(1, -1) is not in Pi** at any of them, also at a random point of the free family (e7_1 included) | CLAIM mod 101 |
| 4 | Second engine for F1..F4 at g = 0: F1..F4 over Q (CRT of three primes near 2^26, all coefficients confirmed at a fourth), evaluated at M94's certified real (AX0) jet (52560-, h = 0.52681, s = -0.11304) | **agree with M94's jetF (definition-based) to 1e-9** (its print precision); kappa_6 = 6.21970 (referee: 6.2197038175) | numerical, two engines |
| 5 | h-line census mod 101: core at h = h0 for h0 = 1..25, s over the closure, guards s, kappa_6; F1..F4, q + 4hs at every jet | **57,645 jets in 236 Galois orbits** (2305-2311 per line; 22 F_p-rational); **no jet with two of F1..F4 zero**; F3 = 0 at two F_p-rational jets (h = 11, 23), the expected rate; q + 4hs != 0 at every jet (`z0_lines_p101_tally.txt`) | CLAIM mod 101 (census) |
| 6 | Ideal level, (h, s) symbolic, mod 65521: core + F1 + F2; core + (q + 4hs); core + line | **unfinished**: each exceeded the 3 GB cap within 85 s (OOM-killed); so did an h-line on the 8-equation core without the kappa_6 guard (5 GB); inputs written for the cluster (`prior/z0_ideal_inputs.txt`, sha256) | - |

Reading.
- The first test does **not** settle Z_0 at the level a lane would reach (ideal level, two primes). It shows that
  the statement is computable and well posed in M40's engine at g = 0, that the engine sees the same curve as M48's
  model J, that its F_i are right at a real (AX0) jet, and that on a census of 57,645 jets F1..F4 never vanish
  together (not even two of them), while single zeros occur at the expected rate (positive control: 2 of 22
  F_p-rational jets on the lines, 2 of the 14 of item 3).
- Census coverage: h = 1..25 directly, with every s over the closure; h = -1..-25 too if the core is symmetric under
  (h, s) -> (-h, -s), as M48's model J is: observed, not checked (the lines h = 10 and 91 = -10 have identical orbit
  structure, and the F3 zero at M48's (90, 15) reappears at h = 11 = -90). A Galois orbit of Z_0 is missed if none of
  its points has such an h (K54). Line h = 12 exceeded 3 GB once and passed at 4 GB; every line ran in its own sw run.
- **M96's identity at the wall** (6cde18ab, now ACCEPTED for g != 0; `swarm/M96/REVIEW.md`, "For the orchestrator";
  I85). At g = 0, v = (q + 4hs)(1, -1). If S v = L F extends to g = 0 (N1, open), F1 = .. = F4 = 0 at an (AX0) jet
  forces q + 4hs = 0 or (1, -1) in Pi(y): Z_0 would lie in two finite subsets of the curve, V = {q + 4hs = 0} and
  P = {(1, -1) in Pi}, each a zero-dimensional computation. Data: at the 14 F_p-rational jets mod 101 (item 3b)
  neither holds and, as N1 would predict, F1..F4 do not all vanish; on the census lines q + 4hs = 0 at none of the
  57,645 jets (V's points have h outside F_101 there). The weaker form without N1 ("a bounded end of E_T at the wall
  has q + 4hs = 0 or (1, -1) in Pi") does not apply to class-1 ends: their jet is unbounded (e7_1 ~ c'/g); at the
  (AX0) jets ending 52560- and 29225+, S has rank 2 for every e7_1 in [0, 1e6] (M94's `ax0_odd.txt`, numerical) and
  q + 4hs = 0.0117 at the first (U37), so (1, -1) is not in Pi there. Not followed further (M96's question).

Files: `prior/z0_build.py`, `prior/z0lib.py`, `prior/z0_points.py` (-> `z0_points_m48hits_p101.txt`),
`prior/z0_qcheck.py` (-> `z0_qcheck.txt`), `prior/z0_lines.py` (-> `z0_lines_p101_h*.txt`), `prior/z0_ideal.py`
(-> `z0_ideal_inputs.txt`), `prior/z0_tally.py` (-> `z0_lines_p101_tally.txt`), `prior/z0_pi.py`
(-> `z0_pi_m48hits_p101.txt`), `prior/z0_vpoints.py` (unfinished, OOM at 3 GB). Pickles and msolve files in
`swarm/M97/scratch/` (git-ignored; z0_build.py regenerates a pickle in about 35 s).

## Required reading

- Facts (`swarm/sw facts show <id>`): 0d44ccda, 68342c39, b5b9aa4b, 9c93afb9, 6aa2ca0d, f306189d, c6e4bc52,
  09dced9c, ea4faafd, 176699ef; topic `swarm/sw facts render --topic` for (AX0) and Q2 E_T.
- `swarm/M94/result.md` Sec. 1.3-1.5, 3-4, `theorem.md`, `REVIEW.md` verdicts 4-11, Errors 3; U35-U37, I82-I84 in
  `rounds/R11/IDEAS.md`; K91, K54, K45, K7, K58, K81-K82 and the M48 K-entries (promote a parameter; msolve on
  dense cores).
- `swarm/M48/theorem.md` (Lemmas 2-5), `REVIEW.md` verdicts 1, 8-10 and the Addendum (C10SYM no answer).
- `swarm/M63/result.md` Sec. 5, `e4_functions.py`, `m63lib.py`; `swarm/M40/m40_red.py`.
- Fact 6cde18ab and `swarm/M96/REVIEW.md`, "For the orchestrator" (N1 at g = 0: a pointer, not an input).
- This file's `prior/` scripts.

## Recommendation

**Launch a target lane, on Opus** (a computation-and-pipeline lane: `rules/ORCH.md`, "Models"), with a small
explanatory part. Deliverable: Z_0 decided mod 65521 and 65519 for all (h, s) with h s kappa_6 != 0, plus h = 0,
or a common zero found. Stop criterion: `[1]` at both primes (or a point of Z_0 with its F_i, verified in a second
engine), or the cluster route exhausted (Z0 and F1F2 inputs no answer at 24 h, the F_p(h) route tried).
- Why a lane: the first test makes Z_0 computable and checked in two models and two engines, but the decisive run
  is a two-parameter ideal beyond the workstation. A `[1]` is worth more than the edge: it implies (AX0)(i) at stage
  10 mod p on h s g_1 != 0 (M48's open chart AN, a Theorem A0 input) in a second model.
- Why not exploration: the question has a yes/no answer mod p and a clear method; the soundness items are bounded.
- Why Opus: pipeline, cluster jobs, censuses, exact identities. If the user prefers the soundness part (U35, U36,
  kappa_6 -> 0, the S0 version) as the main question, that is an explanatory lane for Fable instead.

**What the brief changed against the question.**
- **kappa_6 != 0 is part of Z_0** (g_1 != 0): on kappa_6 = 0 the stage-9 fibres at g = 0 are positive-dimensional,
  so without the guard Z_0 is not four conditions on a curve. The kappa_6 -> 0 ends become a named gap (with the
  class-3 hypothesis), not part of the deliverable.
- **The real-curve programme of I82 (certify more class-1 ends, follow the real curve by Newton with F1..F4) is
  dropped as a main item**: four functions without a common zero on a real curve cannot be shown by sampling, the
  sample is already 18 ends, and the complex statement mod p is stronger. Keep one certified end per real component
  only if a component is found that the 21 class-1 half-arcs miss.
- **Added:** the implication to (AX0)(i) at stage 10; the h = 0 piece; the exact form of U35 (continuity) as the
  soundness item that is cheap; the piece Z_0 ∩ {q + 4hs = 0} as a cheap cluster run related to M96's N1.
- **Not in scope:** M96's identity at g = 0 (M96's question: only use its N1 as a pointer); M93's lifting; the class-2
  surface statement on S0 (needs I83's chart; a follow-up, named in the brief as what Z_0 does not cover).

**Overlap.** M96 (refereed: 6cde18ab) owns the Cramer rule; its N1 is the bridge: if S v = L F holds at g = 0,
Z_0 lies in the two finite sets V = {q + 4hs = 0} and P = {(1, -1) in Pi} of the curve, and the lane can compute
them (zero-dimensional) and evaluate F1..F4 there. The lane must not prove or test N1. M93's cluster gate: no
overlap. M99 (U36, F5's pole) is the class-2 half of the reduction: no overlap in method; its outcome decides whether
Z_0 alone suffices for bounded low jets.

**Usage of this check:** 10:01-11:00 wall. Computation through `swarm/sw run M97` on cores 8-11, at most two runs
at a time (one census process stopped by me at 10:27 when the workstation ran out of free memory): symbolic builds
(7 x 35 s), the census (25 h-lines, about 60 s and 2-4 GB each, 26 min), point tests, the Pi records and the
reconstruction (seconds), five two-parameter or line msolve attempts stopped by the 3-5 GB caps (each under 2.5 min).
No cluster jobs.
