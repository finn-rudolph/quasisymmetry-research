Last updated 2026-11-22 15:39 by the prior-art checker of M73 (Claude Opus 5.5)

# M73 prior-art check: stage 10 along an E_T branch (R10 IDEAS I41)

The question (the orchestrator and the user, 22 Nov): compose the five stage-10 functionals F1..F5 of M63 (fact
f306189d) with M70's Newton branches of E_T through (23, 26, 11) mod 43 and (1, 3, 39) mod 53, and read their t-adic
valuations: which functionals vanish to which order, whether one alone already excludes a branch, whether the pattern
is the same at both points. A common zero of all five along a branch would be a counterexample candidate. Extend if
cheap (more F_p-points of E_T, higher precision).

## Answer in brief

1. **The first test answers the question: every valuation is 0, on both branches.** At the E_T jet where each
   branch starts, all five F_i are non-zero (M40's engine; M63's formulas): F = (35, 8, 40, 33, 6) mod 43 and
   (31, 10, 5, 6, 11) mod 53. CORE10's five informative rows (core[5], core[6], core[8], core[9], core[17]) are
   non-zero at the same jets (second engine).
   The pattern is the same at both points and the same as at M65's certified real E_T jet (fact 13aaadad: the five
   rows non-zero, certified signs). No F_i vanishes at any of the 536 jets of either slice. Controls pass (below).
2. **What the valuations can say.** For a regular function on a curve, the valuation at a smooth point is 0 iff the
   function is non-zero there, and infinite iff it vanishes on the whole component. So the branch test carries one bit
   per functional beyond the value at the point, and here it reads: **none of F1..F5 vanishes identically on the two
   components of E_T through the known points** (each of degree >= 126, fact 29d8475f). That each functional "alone
   excludes the branch" holds only for a formal neighbourhood of each point, and it holds for every function that is
   not identically zero on the component: it is the generic case and singles out no subsystem. More precision, or
   more branches at points where no F_i vanishes, cannot change this.
3. **The subsystem question, correctly posed.** Since no F_i vanishes identically on these components,
   Z_i = E_T ∩ {F_i = 0} is finite on them for every i, and a stage-10 jet (a counterexample to (i)) can lie over such
   a component only at a point of Z_i where the other four vanish too. The pair (F_i, F_j) alone excludes E_T (with the
   container lemma dd5bb762, (i) in the chart) iff E_T ∩ {F_i = F_j = 0} is empty: the generic
   expectation (two conditions on a curve), invisible to a branch through a point where no F_i vanishes. Deciding it is
   an elimination on E_T over all three parameters, behind K63's wall (E_T died on a line at 3 GB; ET_LINES pending).
4. **Extension (new): where stage 10 comes closest, E_T is not.** At all 17 triple hits of M67's census (three of the
   four constant-coefficient functionals vanish at a jet; 11 primes 31-113) the triple jet is transversally rigid
   (dim Pi = 0): none is on H, none on E_T, and no jet at those 17 parameter points is on H at all (CLAIM, mod p,
   17 points; under independence about 0.3 of them would lie on H, so this is no surprise either way).
5. **Recommendation: do not launch.** Nothing of I41 is left that a lane can do locally at a useful price (see
   Recommendation). What remains belongs to M70's pending cluster work (ET_PLANES, ET_LINES).

## Closest earlier attempts

- **M70** (round 10; `swarm/M70/result.md` Sec. 2.2, 6, 8 I-c; `REVIEW.md` verdicts 6, 8): the two Newton branches
  (smooth points, transversal to h = const, components of degree >= 126; fact 29d8475f); its own assessment (Sec. 6):
  "stage 10 along a branch ... tests only a neighbourhood, not the curve". I41 is its idea I-c, not run.
- **M70's prior-art check, T3** (`swarm/M70/prior/ext10_check_p43.txt`) and **M40** (fact c9108d5f): stage 10
  excludes all 536 jets at (23, 26, 11) mod 43 and at (1, 3, 39) mod 53 (M40's rank test rank [A | b] > rank A). So
  "no common zero at the branch points" was known; which functionals vanish there was not recorded.
- **M65** (fact 13aaadad; `swarm/M65/REVIEW.md` verdict 5): at the real E_T jet the five informative CORE10 rows are
  non-zero (certified). Ledger U14: their relative sizes there are 1e-7.5 to 1e-11 (median on the real cover 1e-5 to
  1e-7), numerical, along M65's uncertified arc: the only "closeness" signal on record; a mod-p test cannot see it.
- **M63** (fact f306189d; `swarm/M63/e4_functions.py`, `result.md` Sec. 5-6): the five functionals as explicit
  functions on the stage-9 cover; no F_i vanishes at any jet of its three test slices; CORE10's rows span the same
  functions (fact c6e4bc52, CLAIM).
- **M67** (fact 09dced9c; `swarm/M67/REVIEW.md` verdicts 5, 8; R10 IDEAS U19): census of F1..F4 at every F_p-point
  of the cover at 21 primes: no common zero; the pair F1 = F2 = 0 is a curve (about p/2 hits per prime, half space);
  17 isolated triple hits, the triple (8, 5, 6) mostly over the escape locus D. The census covers E_T's F_p-points.
- **I28** (R10 IDEAS): on H, which contains E_T, one combination of F1..F5 (with the left null vector of M_0 as
  coefficients) vanishes identically; on E_T "three scalar conditions are left" (heuristic count). Not tested here.

## What is new

The per-functional values at both branch points in two engines (the t-adic framing reduces to them); the reading of
what branch valuations can and cannot say (Answer 2-3); the rigidity of all 17 census triple jets (Answer 4). Nothing
in the proposal goes beyond a neighbourhood of the two known points, which M70 Sec. 6 had already said.

## Expected failure mode (confirmed)

The valuation of a function at a point of a curve is decided by its value there unless it vanishes there. At an E_T
point that stage 10 already excludes (both known points; M40, M70 T3), some F_i is non-zero, so the "minimum
valuation" is 0 before any series is computed; the only non-generic outcome would have been individual F_i vanishing
at a known E_T point (probability about 1/p each by chance). It did not happen for any i at either point. The global
question (where on E_T the functionals vanish, and whether two of them vanish together) needs E_T globally: degree
>= 126 per component, every local F4 form walled (K63).

## Cheapest decisive first test (run 22 Nov 15:18-15:36, cores 4-7, `ulimit -v` 3 GB)

All runs in a scratch copy (`git archive` of HEAD 08401087 of the directories the scripts read), so nothing was written
into the repository. Scripts and logs in `swarm/M73/prior/`.

- **T0, the branches from git** (`regen_branches.sh`; log `regen_branches.txt`; about 4 min): M70's pipeline
  (Q-model canonical sha256 88ab5152..., EC9 a9099964..., composed N 88922cc7..., all as M70 recorded) and
  `et_newton.py` at both points to t^8192 (Jacobian rank 11, residual 0, 32 s and 36 s). The two pickles are
  byte-identical (sha256) to earlier copies found in the session's scratch space.
- **T1, F1..F5 at every orbit of both slices, M40's engine** (`t1_points.py`, M63's formulas copied unchanged; log
  `t1_points.txt`; about 60 s per slice). The branch's t = 0 jet is matched to an orbit through
  nr2 = q/2 = -e3_3 - 2hs, ni2 = -r/2 = -e3_1 (M70 REVIEW verdict 3): exactly one orbit matches at each point (the
  only degree-1 orbit, the non-rigid one of M70 T3 and M40).

  | point | E_T jet (nr2, ni2) | F1 | F2 | F3 | F4 | F5 | Omega | rank A, rank [A\|b] | F_i zero at the 536 jets |
  |---|---|---|---|---|---|---|---|---|---|
  | (23, 26, 11) mod 43 | (23, 7) | 35 | 8 | 40 | 33 | 6 | 23 | 7, 8 | none, for every i |
  | (1, 3, 39) mod 53 | (49, 4) | 31 | 10 | 5 | 6 | 11 | 7 | 7, 8 | none, for every i |

  Valuations along both branches: (0, 0, 0, 0, 0). Since F_i is a polynomial in the stage-9 jet and (h, g, s), and the
  branch's full jet is a power series (EC9's pivots are monomials in h, g, s, units at these points), F_i along the
  branch is a power series whose constant term is the value in the table; no series arithmetic is needed.
  - Control (known zeros, from CORE10's census; K64-type): at M67's pair hit (2, 26, 17) mod 43 exactly one jet has
    F1 = F2 = 0 (pattern ZZ...), and at the tripB hit (12, 2, 2) mod 43 exactly one jet has F1 = F2 = F3 = 0 (ZZZ..),
    each the jet that CORE10 finds there (same nr2, ni2). The evaluator sees zeros where another engine puts them.
- **T2, second engine: CORE10's rows** (`t2_core10.py`; log `t2_core10.txt`; under a second each). CORE10's stage-9
  core with nr2, ni2 fixed has exactly one solution at each point (F_p-rational). Rows 5, 6, 8, 9, 17 (CORE10's five
  informative rows, M65, M67) are non-zero at both E_T jets: (29, 28, 18, 24, 41) mod 43, (26, 30, 7, 1, 32) mod 53.
  Controls: rows 5, 8 vanish at the pair jet, rows 5, 8, 9 at the tripB jet, as the census says. (Observed at all four
  points, not used: rows 7, 10, 11, 13, 14, 16, 18 are 0 and rows 12, 15 equal rows 5, 6.)
- **T3, extension: are the census triple jets on H or E_T?** (`t3_triples.py`; log `t3_triples.txt`; 4 min.) At each
  of M67's 17 triple hits (tripA (8, 5, 6): 7; tripB (8, 5, 9): 10; primes 31, 37, 41, 43, 47, 67, 71, 97, 103, 107,
  113): CORE10 gives the triple jet (one, F_p-rational, at every point), M40's `m40_slice.orbit_record` (unchanged)
  gives rank C, rank M, dim Pi, "v in Pi" at the M40 orbit with the same nr2, ni2. Result: every triple jet has rank C
  = 26, rank M = 28, dim Pi = 0 (rigid); no jet over any of the 17 points is on H. Controls: the two known E_T jets come
  out with dim Pi = 1, v in Pi. (M40's jet counts at (29, 33, 50) mod 71 and (45, 52, 8) mod 107 are one less than
  the census's stage-9 vdim, 535 against 536 and 533 against 534; M40 counts the points of msolve's parametrisation,
  the census counts vdim with multiplicity: presumably a double point; not examined, the triple jet is found in both.)
  Reading: by M40 Theorem 2 every stage-10 jet is non-rigid; the census's near-misses are all rigid, i.e. at least
  two conditions (H and E_T) away from a counterexample, on top of the fourth functional. Evidence only (17 points);
  it adds a data point to U19 (the triples sit over the escape locus D, not on H).

Evidence levels: T1-T3 are exact mod p at the named points relative to M40's engine and CORE10 (CLAIM as statements
about E_T: two points, one prime each).

## Required reading (if any part is taken up)

- Facts (`swarm/sw facts show <id>`): f306189d (the five functionals), c6e4bc52 (CORE10's rows as functionals),
  dd5bb762 (the container), 29d8475f (E_T's branches and degree), 13aaadad (the real E_T jet), 09dced9c (M67's census),
  c9108d5f.
- Knowledge: K63 (walls, E_T forms included), K71 (the five functionals: meaning, not a route), K73 (Newton branches),
  K54 (censuses), K64 (controls); `knowledge/attempts.md`, (AX)(i) section (M70, M67 lines).
- Files: `swarm/M70/result.md` Sec. 2.2, 3, 6; `swarm/M70/cluster/README.md` (ET_LINES, ET_PLANES); `swarm/M63/result.md`
  Sec. 5-6; `swarm/M67/REVIEW.md` verdicts 5, 8; this directory's `prior/`.

## Recommendation

**Do not launch.** The question is answered by the first test, and what is left of it is either not cheap, not
informative, or already planned elsewhere:
- Higher t-adic precision: no information (all valuations are fixed by the constant terms).
- More E_T F_p-points by local census: about one per plane of p^2 parameter points (M70's census: 0 at 600 points of
  h = 1 mod 37, 1 at 372 points of a plane mod 43; 6 s per point), i.e. hours per point, and each would almost surely
  repeat the generic outcome; M67's census already covers E_T's F_p-points for F1..F4 at 21 primes.
- E_T points from the cluster (ET_PLANES: all E_T points of h = 23 mod 43 and h = 1 mod 2^31 - 1): M70 Sec. 3 already
  plans the stage-10 test at every orbit; the only I41 addition is to record F1..F5 per functional at each orbit
  (the same b vector; `t1_points.py` shows how) and to use CORE10's rows as the second engine. On a plane section
  (finitely many points) no F_i is expected to vanish anywhere, so this decides (i) on the plane and says nothing new
  about subsystems.
- The subsystem question proper (Answer 3) as an elimination: Z_1 = E_T ∩ {F1 = 0} over all three parameters is a
  square system (EC9, N [w; v] = 0, F1, guard: 13 equations in 13 unknowns), zero-dimensional where F1 vanishes
  identically on no component, and (i) in the chart h g s != 0, rank C' = 4, follows if F2..F5 do not all vanish at any
  of its points. It needs F1 written in M70's core coordinates (stage-10 rows with (h, g, s) symbolic composed with
  EC9's substitution: never built; M70's Q-model stops at stage 9), and its F4 cost is at least that of E_T on a line,
  which died at 3 GB (K63) and is on the cluster now (ET_LINES). Not before ET_LINES answers; if L43 finishes with room
  to spare, Z_1 is the formulation to measure next (one cluster request), not a local lane.
- Not I41, for the user's decision only: U14's small rows at the real E_T jet are the one "closeness" signal; following
  F1..F5 along M65's real arc with certified numerics is an I29-type evidence lane (it cannot reach the ends of the
  arc nor prove the arcs complete; K66). Not recommended now.

What changed against the question: the valuations were read from the constant terms (no series composition, since
none vanish; the control is pointwise, at two known zeros of F1, F2, F3 from M67's census); the extension asked for
(more E_T points) was replaced by a cheaper test of the same idea from the other side (are the census's near-misses on
E_T); the "small subsystem" reading was corrected (finite valuation at a point is generic and singles out nothing).

For the orchestrator (files outside `swarm/M73/`, not edited by me): R10 IDEAS I41, state "tried by M73's prior-art
check: answered (valuations all 0 at both points; no functional vanishes identically on either component); no lane";
U19 gains the T3 data point (all 17 triple jets rigid, none on H); `knowledge/attempts.md`, (AX)(i): one line for M73.
