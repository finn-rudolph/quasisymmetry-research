Last updated 2026-11-22 12:29 by the prior-art checker of M70 (Claude Opus 5.5)

# M70 prior-art check: E_T as the container of Z

Question (orchestrator and the user, 22 Nov): (1) is M68's container reading of M40 Theorem 2 right; (2) the dimension
of E_T and of pi(E_T); (3) is pi(E_T) computable (degree, components, equations, mod p and over Q); (4) is (i) along it
a one-parameter problem (K65, or a census of its F_p-points), and what would make it exact over Q?

Measured on cores 4-7, `ulimit -v` 3 GB per process, except ONE msolve run at 6 GB (T4, as allowed). M40's engine
(`swarm/M40/m40_engine.py`, python-flint 0.9, msolve 0.11). Scripts and logs in `prior/` (each `.txt` is the log of
the script of the same stem; commands in the docstrings). Evidence words as in `rules/COMMON.md`; everything measured
here is CLAIM (exact mod p, one engine, unrefereed) unless said otherwise. About 55 min of work, 11:38-12:32.

## Answer in brief

- **(1) The reading is right, restated.** Theorem 2 (ACCEPTED) gives, for every (h, g, s) with g s != 0: an invariant
  stage-10 jet over (h, g, s) truncates to a jet of E_T. So the TRUE failure set F of (i) (the parameters with g s != 0
  over which an invariant stage-10 jet exists; (i) says F is empty) lies in pi(E_T). This is M40's own "reduction of
  the support" (`theorem.md` Sec. 5, last paragraph; `result.md` Sec. 5). It is not a statement about generic
  validity's Z, which is any proper closed set off which (i) is proved and is not explicit: what holds is that (i)
  holds off closure(pi(E_T)) ∪ {g s = 0} by Theorem 2 alone, so Z may be replaced by Z ∩ closure(pi(E_T)). Theorem 2
  has no hypothesis h != 0: the container covers the guard locus h0 = 0 too. The one gap of the reading, K45 (the
  five free coordinates of levels 7-8 enter M, so E_T might be larger than its zero section), is closed mod p here
  (T1). (i) is equivalent to: no jet of E_T extends to stage 10.
- **(2) A curve, by every test; not proved.** Local: M65's certified regular zero of the square E_T system at h = 1
  (exact, ACCEPTED: E_T(R) is a smooth real curve there). Census (T2): E_T points per plane are O(1) while H points
  (a surface, the control) are about p: h = 1 mod 37: 0 E_T, 15 H in 600 points; 2h + 3g + 5s = 7 mod 43: 1 E_T, 9 H in
  372 points; M40's h = 1 mod 53: 1 E_T, 18 H in 746 points. A surface component with F_p-points would give about
  16, 9, 14 E_T points in these runs. Blind spots: components without F_p-points at these primes (K54), components
  inside special planes.
- **(3) The odd sector has a core, like CORE10 (new, T1); pi(E_T) itself is not yet computed (T4).** 22 of the 26
  pivots of C are a constant times a monomial in (h, s); after them four columns of C vanish identically (rank C <= 26
  as an identity, mod p) and a 6 x 6 matrix N remains on the columns (o3_0, o3_2, o3_3, o4_2, P, u11), jet-dependent.
  So det C_I is NOT a monomial on the cover: it is a monomial times a 4 x 4 jet-dependent minor, and E_T is the locus
  where the 6 x 5 matrix [C' | v_P c'_P + v_u c'_u] has rank <= rank C' (two conditions). At slices N has <= 190
  terms per entry, degree <= 9, in the 5 unknowns of the even core (5 equations, <= 187 terms, degree <= 9). On the
  plane h = 1, E_T is a square system of 11 equations in 11 unknowns (5 even, g, s, 4 kernel coordinates; <= 2e4 terms,
  degree <= 21): msolve crashed at 3 GB (mod 53) and at 6 GB (mod 65521, after 671 s); on lines (11 equations in 10
  unknowns, degree <= 16) it crashed at 3 GB too, both through a known E_T point mod 43 and on a generic line mod
  65521 (T4). So the odd sector is small, but E_T in this kernel form is walled already over one parameter, where
  stage 10 itself is cheap; its degree d over a plane is unknown. pi(E_T) is not computable by direct F4 locally;
  reformulations (CORE10's monomial-pivot even core, chart pivots or determinants for w, weighted F4) and the cluster
  are untried.
- **(4) Not yet a one-parameter problem in practice.** A census of pi(E_T)'s F_p-points adds nothing for (i): M41's
  F_p^3 census already tests stage 10 at every F_p-point. K65's line certificates do not apply as they stand (on E_T
  the "line" has 11 unknowns of degree about 20, not 5). What E_T does give, if it can be computed on a plane: all of
  E_T's points over F_p-bar on that plane (not a census), hence (i) on the plane mod p by pointwise stage-10 tests;
  with h symbolic, (i) for all parameters mod p as one F4 run on a one-dimensional system. Exact over Q would need the
  curve's univariate representation over Q(h) by multimodular interpolation (size d x h-degree, unknown) and resultants
  of the stage-10 functionals along it; for Theorem 1 alone, a certified one-parameter real enclosure of
  E_T(R) ∩ D_ell (completeness of the real branches and their ends at s -> 0 and at infinity are the hard part).

## Closest earlier attempts

| Lane | What it did | What came out | Files |
|---|---|---|---|
| M40 (R8) | Theorem 2 (re-centring), (R), censuses; E_T and E_det as sets | the container ("a counterexample to (i) at stage 10 lies over E_T", `theorem.md` Sec. 5); E_T a curve by count; one E_T point (1, 3, 39) mod 53, stage 10 excludes it; det M degree 32-34 and 5e4 terms at a slice; the kernel form (57 polynomials, 61 variables, AT A SLICE) crashed msolve at 2.1 GB; E_det on a line by norm interpolation proposed, degree ~1e4, not run | `swarm/M40/theorem.md` Sec. 2, 5; `result.md` Sec. 4-5, 7; `t10_kerform.py` |
| M40's referee | verdicts 2, 3, 7, 8 | Theorem 2 ACCEPTED; K45 quantifier gap (free coordinates enter M) checked at a few orbits, not proved; "an E_T point at a second prime" asked | `swarm/M40/REVIEW.md` |
| M56 (R8) | real det S | det S changes sign over R; ker S = Pi needs rank C = 26 (computed identity, "one kernel vector would prove it"; o8_0 a zero column) | `swarm/M56/REVIEW.md` verdicts 1-2 |
| M60's prior-art check (R8) | "equations of E_T" as lead 1 | judged "a two-parameter elimination larger than the stage-10 plane"; recommended dropping the census-for-dimension test ("a curve is already indicated") | `swarm/M60/PRIOR_ART.md` |
| M63 (R9) | stage 10 at invariant jets: five functionals, the free directions G, SH, SB, K, X0 | the stage-10 obstruction does not depend on the free coordinates (exact); nothing on Pi | `swarm/M63/result.md` Sec. 4-5 |
| M65 (R9) | E_T(R): square system (y, w, g, s) at h = 1, 56 x 56 | a certified real E_T point in D_ell, stage 10 excludes it; a numerical walk along E_T(R), h in [0.405, 1.807]; I28: on H four collinearity conditions, on E_T three (heuristic counts) | `swarm/M65/result.md` Sec. 4; `REVIEW.md` verdicts 4-7 |
| M41 (R8), M67 (R9) | F_p^3 censuses of stage 10 / of F1..F4 | no stage-10 jet at any F_p-point, 11 primes (CLAIM) | `swarm/M41/REVIEW.md`; `swarm/M67/PRIOR_ART.md` |
| M68 (R10, prior art) | stage-9 cover | S_536; H not in the ramification locus; pointed to E_T | `swarm/M68/PRIOR_ART.md` |

Not on record before this check: the odd sector's monomial-pivot structure (the odd core N), rank C <= 26 as an
identity, the K45 gap for Pi, E_T on a plane as a zero-dimensional system, an E_T point at a second prime.

## What is new

T1-T4 below. Nothing in the question repeats an earlier attempt: M60's check named "equations of E_T" but measured
nothing on it; M40's kernel form (`t10_kerform.py`) was an unreduced test of (R_A) AT A SLICE, aimed at a unit
ideal: all even kernel coordinates (free ones included) and all 30 odd columns (the four that enter nothing included),
57 equations in 61 variables; it is not a plane system and used neither reduction.

## Cheapest decisive first test (run)

**T1. The odd core** (`prior/odd_structure.py`, `odd_core.py`, `odd_core_slice.py`; logs `*_p65521.txt`,
`odd_core_slice_p53.txt`; 3 min symbolic, 10 s per slice).
- M40's linearised odd matrix M = [C | c_P | c_u] (28 x 32), (h, g, s) symbolic, mod 65521. Pattern: per stage, the
  top-level odd columns have constant or (h, g, s)-only entries, the lower ones jet-dependent entries (log, part 1).
- Greedy elimination with pivots that are a constant times a monomial in (h, g, s): 22 pivots (o3_1: 4; o4_1; o4_3:
  3072 h; o4_0: 8640 h s; ... o8_1: c h^6 s^4; only h and s occur). Left: rows 12, 16, 18 (stage 8), 21, 22, 27
  (stage 9); the C columns o7_4, o8_0, o8_4, o8_5 are identically zero on them (so rank C <= 26 identically: a
  polynomial identity mod 65521 in the jet and in (h, g, s), off h s = 0), and the C columns o3_0, o3_2, o3_3, o4_2
  have only jet-dependent entries. The odd core is N = these 6 rows x (o3_0, o3_2, o3_3, o4_2, P, u11). The same
  pivots (columns and monomials; other constants), rows, core columns and zero columns mod 65519
  (`odd_core_p65519.txt`).
  Mod 53 the pivot of o5_3 vanishes (the plane run below then has a 7 x 7 core): 53 is a bad prime for this reduction.
- Consequences: rank C = 22 + rank C' (C' the 6 x 4 part); Pi(y) = (dP, du11)(ker N(y)); v in Pi iff
  rank [C' | v_P N_P + v_u N_u] = rank C'; H = {det N = 0} where rank C' = 4. det C_I = monomial x a 4 x 4 minor of
  C': not a monomial on the cover (answer to M68's question).
- K45: after M40's even substitution N contains none of the free coordinates (e7_4, e8_0, e8_2, e8_5, e8_6 at slices;
  e8_* and e7_4 symbolically), at the slices (1, 3, 39), (1, 2, 16), (3, 5, 7), (2, -4, 1) mod 53 and (3, 5, 7),
  (1, 6, 1), (2, -3, 5) mod 65521. Row operations with constant pivots keep ker N, so Pi is the same on each
  5-dimensional free family: E_T is a union of whole families, and its dimension is read on the zero section.
- Check against M40's full M at every Galois orbit of those 7 slices (46 orbits, 3749 jets): rank C = 22 + rank C',
  rank M - rank C = rank N - rank C', "v in Pi" equal. This includes the E_T point (1, 3, 39) mod 53 (rank C' = 4,
  rank N = 5, v in Pi) and the H point (1, 2, 16) mod 53 (v not in Pi).
- Sizes at slices: the even core is 5 equations in (e3_1, e3_2, e3_3, e4_2, e4_4), 40-187 terms, degree 5-9 (the
  analogue of CORE10's core[0..4]); N's 36 entries have 2-190 terms, degree 1-9, in the same 5 unknowns.
  Symbolic in (h, g, s) with only M40's constant-pivot even reduction (19 equations in 20 unknowns) the entries have up
  to 11 000 terms; a monomial-pivot even reduction (CORE10's) was not done here. Row 18's o4_2 entry is affine in e3_3
  (= -q/2 - 2s), e.g. 12 (2 e3_3 - 1) at (1, 6, 1) (`core_small.py`): a chart pivot that removes one kernel coordinate.

**T2. Census of E_T and H on planes** (`prior/census_et.py`, `census_report.py`; logs `census_c37_h1_*.{jsonl,txt}`,
`census_c43_pl_*.{jsonl,txt}`; M40's slice test at every Galois orbit, about 2-6 s per point; at every H orbit
repeated at two random values of the free coordinates).
- Plane h = 1 mod 37 (600 of 1296 points, g = 1..17; stopped to free memory for T4): 0 E_T points, 15 H points;
  plane 2h + 3g + 5s = 7 mod 43 (372 of 1764 points; stopped to free a core for T4): 1 E_T point, 9 H points
  (`census_report_p37.txt`, `census_report_p43.txt`). With M40's h = 1 mod 53 (746 points: 1 E_T, 18 H): if pi(E_T)
  had a surface component with F_p-points, about pts/p = 16, 9, 14 E_T points were expected; seen 0, 1, 1 (Poisson
  probabilities 1e-7, 2e-3, 1e-5). H, a surface, gives 15, 9, 18 against the same 16, 9, 14. Every H hit is an
  F_p-rational jet with rank C = 26, rank M = 27 (dim Pi = 1); the free-coordinate repeats never changed rank C,
  rank M, dim Pi or "v in Pi".
- Reading: H meets a plane in a curve (about p F_p-points per plane: 0.9-1.1 per p points sampled, as M40's 18 in 746
  mod 53); E_T meets it in O(1) points: no E_T component of dimension 2 with F_p-points at 37, 43 (or 53, M40).
- The row h = 0 of the plane mod 43 (41 points) has no invariant stage-9 jet at all ('empty'), as M64's count says
  for generic points of h0 = 0.

**T3. The E_T point mod 43** (`prior/ext10_check.py`, log `ext10_check_p43.txt`). At (23, 26, 11) mod 43 M40's own
slice test (m40_slice) reports FAIL: one F_43-rational jet with rank C = 26, rank M = 27, v in Pi; M40's pointwise
stage-10 test: none of the 536 jets extends (rank A = 7, rank [A | b] = 8 at all five orbits). This is the "E_T point
at a second prime" that M40's referee asked for (verdict 8); with M65's real point, E_T is non-empty in characteristic
0 anyway (45dd7b17).

**T4. E_T on the plane h = 1 as a zero-dimensional system** (`prior/et_plane.py`, logs `et_plane_h1_p53.txt`,
`et_plane_h1_p65521*.txt`). Unknowns: the even core, g, s, w (the kernel coordinates of C'); equations: the
invariant stage-9 conditions (M40's reduce_ff with constant and parameter pivots) and the six kernel equations
N (w, v) = 0; guards g s (Rabinowitsch). A solution is an E_T jet over the plane; w is unique where rank C' = 4.
- mod 53 (a bad prime for the odd core: one pivot vanishes, the core is 7 x 7): 12 equations in 12 unknowns, up to
  22 702 terms, degree <= 21; msolve SIGSEGV at the 3 GB cap after 377 s (the log ends with a JSON-printing error of
  the script, fixed before the later runs; `odd_structure_p65521.txt` shows unstripped pivot powers, `odd_core.py`
  divides them out).
- mod 65521 (core 6 x 6): 11 equations in 11 unknowns, terms 432-19 686, degree 10-21 (guards g, s only); msolve
  (2 threads) at the 6 GB cap (the one large run of this check): SIGSEGV after 671 s, 5.4 GB at 11 min
  (`et_plane_h1_p65521.txt`; the build alone: `et_plane_h1_p65521_build.txt`).
- Lines (`prior/et_line.py`, derived from `et_plane.py`): the s-line (23, 26, t) mod 43 through the E_T point of T3
  (22 pivots, all monomials in t, at this prime; 11 equations in 10 unknowns, terms 178-3704, degree 8-16; expected:
  the point t = 11, a control): msolve SIGSEGV at 1.5 GB after 45 s (`et_line_23_26_t_p43.txt`) and at 3 GB after
  403 s (`et_line_23_26_t_p43_3gb.txt`). A generic s-line (3, 7, t) mod 65521 (same sizes; expected: empty): SIGSEGV
  at 3 GB after 341 s (`et_line_3_7_t_p65521.txt`). So in this kernel form E_T does not fit 3 GB even on a line,
  where stage 10 itself takes 5-71 s (K63); the formulation, not only the second parameter, is too heavy.
  The control was therefore not reached: the plane and line systems are unvalidated beyond T1's pointwise agreement
  of N with M.

## Reading against the question

1. **The container.** Right, with three precisions. (a) It is a statement about the true failure set F, not about
   generic validity's Z: F ⊂ pi(E_T) (all of it, not only its closure), and (i) holds at every (h, g, s) with
   g s != 0 outside pi(E_T), by Theorem 2 and Corollary 2.1 (a) alone. (b) E_T must contain every member of the
   5-dimensional free families (K45); T1 shows Pi does not depend on them, so E_T is computed on the zero section.
   (c) Theorem 2 needs no h != 0, so h0 = 0 is inside the container; but the odd core's pivots (3072 h, 8640 h s, ...)
   vanish there, so h0 = 0 needs its own chart (on generic points of h0 = 0 there is no invariant stage-9 jet at all:
   T2's row h = 0 mod 43, M64's count, I23). Implication directions (K33): stage-10 jet => its truncation in E_T
   (proved); E_T jet => nothing (M40, M65, T3: stage 10 excludes every E_T jet tested). So (i) <=> no E_T jet extends.
2. **Dimension.** E_T is cut by two conditions on the cover (rank [C' | N v] <= rank C'); a curve by count, locally by
   M65's certificate, and by the plane censuses (T2: surface components with F_p-points ruled out at 37, 43, 53 at
   Poisson probabilities 1e-7, 2e-3, 1e-5). Not proved: components with no F_p-point at these primes (K54), components in
   the guard planes (h s = 0, the parameter pivots), and the dimension over Q-bar.
3. **Computability.** The odd sector is not the wall: at a slice its core is a 6 x 6 matrix of small polynomials
   (T1). The wall is E_T over parameters: the even core plus six kernel equations of degree 14-21, a square system
   that msolve does not finish in 6 GB on a plane, and not in 3 GB even on a line (T4). M60's check predicted "larger
   than the stage-10 plane"; measured, it is worse: heavier than stage 10 on a line. Untried:
   CORE10's monomial-pivot even core instead of reduce_ff's, chart pivots for the kernel coordinates (row 18), weighted
   F4 (K70), the cluster.
4. **One parameter.** Answer in brief, (4).

## Expected failure mode

The lane's item 1 (the exact odd core) is low-risk: T1 already shows its structure at two primes. Items 2-3 meet
T4's wall: the kernel form of E_T does not fit 3 GB even on a line, and on a plane it carries the whole stage-9 cover
over two parameters plus six equations of degree about 20, with d points (d unknown; M40 estimated the degree of det M
on a line at about 1e4, so d may be in the thousands). The most likely outcome is K63 again: a better line form, no
plane in 3-6 GB, one cluster run that either answers (then d, the plane's E_T points and stage 10 at them) or not.
If d is large, the curve's exact form (item 4) is out of reach, and E_T stays useful mod p and as a container.

## Required reading (for the lane)

- `swarm/M40/theorem.md` (all), `result.md` Sec. 3-7, `REVIEW.md` verdicts 2, 3, 7, 8 and Open ends; the engine
  files named in `MISSION.md`.
- `swarm/M65/result.md` Sec. 4 (E_T(R), the square system, the walk, Sec. 4.4 = I28) and `REVIEW.md` verdicts 4-7;
  `swarm/M56/REVIEW.md` verdicts 1-2; `swarm/M60/PRIOR_ART.md` (lead 1 and the plane wall); `swarm/M68/PRIOR_ART.md`
  (Answer in brief); this file and `prior/`.
- Facts: ae63ff29, 0e3b3ff8, accd84a5, 45dd7b17, 13aaadad, c9108d5f, 388e24d8, f306189d, 73f54d5f, fc3ae9bc, 6394de0d,
  73a41666.
- Knowledge: K7, K19, K20, K28, K42, K45, K54, K57, K58, K63, K64, K65, K70, K71 in full; `knowledge/attempts.md`,
  section (AX)(i).
- `rounds/R10/IDEAS.md`: I23, I28, U2, U5, U14, U15.

## Recommendation

**Launch changed and narrowed**: a short exploration lane, Opus at maximum effort (computation-led: the structural
reduction the question asked for was found by T1; what remains is exact symbolic work and measured formulations),
with the required structural item 1 and a two-step gate (a line, then a plane) for the computation of E_T.
Fable is not needed for the bottleneck; the optional question why exactly o3_0, o3_2, o3_3, o4_2 survive (the odd
analogue of CORE10's five unknowns, and its link to M66's odd functionals) is the one structural item. Do not launch
if the user wants only routes with a likely decision: T4 makes the computational half a gamble on reformulation or on
one cluster run.

What the brief changes against the question, and why:
1. The container is restated for the true failure set F, not for generic validity's Z ((i) <=> no E_T jet extends;
   h0 = 0 included, on its own chart). M40 Sec. 5 already states the support reduction; M68's reading is right in
   substance.
2. Sub-question (c) is answered (det C_I is not a monomial; the odd core N is 6 x 6 and small at slices), and its
   exact version becomes the lane's required item 1: a lasting structural fact (rank C <= 26 identically, K45 closed,
   E_T as an explicit 6 x 5 rank condition), whatever happens to E_T's computation.
3. The dimension census is not repeated: T2 with M40's census and M65's local certificate suffice as a working
   hypothesis; more primes would not prove it, and no census at more primes (so no cluster census) is needed.
4. "Is pi(E_T) a computable curve" becomes a two-step gate: E_T on a line through a known E_T point in 3 GB (the
   control the check could not reach), then on one plane mod p, with the formulations to try in order and at most one
   cluster request after they are measured. The direct kernel form is walled locally on both (T4).
5. Sub-question (4) is reduced to an assessment: a census of pi(E_T)'s F_p-points adds nothing over M41; K65 does not
   apply as it stands; exactness over Q depends on d, which is unknown.

For the orchestrator (not this check's to do): the E_T point (23, 26, 11) mod 43 with stage 10 excluding it (T3) is
the second-prime point that M40's referee asked for (facts c9108d5f, accd84a5); T1's identities (rank C <= 26, Pi
independent of the free coordinates; mod p, one engine) bear on K45 and on the gap of fact b7c9bea6 (M56 REVIEW verdict
2: ker S = Pi needs rank C = 26).
