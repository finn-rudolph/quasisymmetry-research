Last updated 2026-11-22 11:09 by the prior-art checker of M68 (Claude Opus 5.5)

# M68 prior-art check: the geometry of the stage-9 cover of (AX)(i)

Question (orchestrator and the user, 22 Nov): the stage-9 cover X -> A^3 (invariant stage-9 jets over (h0, g0, s0),
CORE10's core[0..4], finite of degree 536 generically): (1) is it irreducible, what is its monodromy group;
(2) where is it branched or degenerate, and is that U8; (3) what this says about Z, about the zero sets of the five
functionals, about U5 and U2.

Measured on cores 4-7, `ulimit -v` 3 GB, msolve 0.11 (`-g 1`; `-P 1` for eliminants and parametrisations), python-flint
0.9. Scripts and outputs: `prior/` (every `.txt` and `.jsonl` there is a log of the script of the same stem; commands
in the scripts' docstrings). About 45 min of computing (wall clock, 4 cores) in all. Evidence words as in `rules/COMMON.md`.

## Answer in brief

- **(1) Answered by the first test: the monodromy group is the full symmetric group S_536**, arithmetic and geometric
  (CLAIM: exact computations mod p, read by a standard argument that a referee should check; below). The cover is
  irreducible, primitive, has no intermediate cover, no rational sheet and no deck transformation. There is nothing
  to split. The premise "K55 suggests a block structure" is mis-posed: the sign symmetry maps the fibre over P to the
  fibre over -P, it is not a deck transformation, and primitivity excludes any block system.
- **(2) Answered at census level.** U8 is two loci. (a) The escape locus D (vdim < 536: sheets go to infinity) is a
  **cone** in (h0, g0, s0), about 14/p of all F_p-points: six rational planes (M31's four, and two new ones, 5g0 = 12h0
  with drop 3 and 5g0 = 12s0 with drop 1), a seventh plane-like component not identified, and about 7-8
  components' worth of non-linear cone points. (b) The branch locus B (non-reduced fibres) is **not** a cone, about
  0.8/p of the points (about one component). On a random line mod 65521, D has degree about 187 (T4); the degree of B
  on a line was not measured (3 GB).
  Why D is a cone (also the orchestrator's question from M69): the B-weighted top forms of the stage-9 core, the system
  at infinity of M42/M46, are quasi-homogeneous under a hidden grading (exact): weights (3, 1, 4, 2, 3) on
  (s1v, s2v, nr2, nr3, ni2) and 5 on each of h0, g0, s0. The full rows have no grading (M64), the top two layers have
  none either; so loci decided by the top forms alone are cones, loci of the finite part (B) are not.
- **(3) Mis-posed.** Nothing in the cover's geometry carries Z. Z's known container is π(E_T), the parameters of the
  non-rigid jets with v in Pi (M40 Theorem 2, ACCEPTED: every stage-10 jet's truncation lies in E_T; E_T is a curve by
  the count and by M65's square system at h = 1). E_T lies in the odd degeneracy H (rank M = 27), and H is **not** in
  the ramification locus of X: 17 of the 18 H-points of M40's census mod 53, the E_T point (1, 3, 39) among them, have
  a reduced stage-9 fibre. U5 concerns the Galois action on the finite set π(E_10) of parameter points, not the
  monodromy of X, which says nothing about it. U2 (stage-9 criteria failing on curves) is about E_T and E_q, not about
  D or B.
- **Recommendation: do not launch M68 as posed.** What it would study is now known to the level that matters for (i).
  The question's aim, "make Z explicit", points to E_T (Z ∩ {g0 s0 != 0} ⊂ π(E_T), expected a curve), a different question
  with known walls (R8): if the user wants it, it needs its own prior-art check (Recommendation).

## Closest earlier attempts (by substance)

| Lane | What it did | What came out | Files |
|---|---|---|---|
| M31 (R7) | exact stage-9 slices of (i) | degree 536 at 142 of 150 points, drops on four planes (h0 = s0, 4h0 + 5g0 = 0 by 1; g0 = 2h0, 2h0 + s0 = 0 by 2); at (1, 6, 1) (on h0 = s0) the 535-point eliminant over Q is irreducible, "one Galois orbit, no decomposition to exploit". The only earlier irreducibility statement: one point on a drop plane; it leaves open a 1 + 535 split (the escaping sheet) and imprimitivity | `swarm/M31/theorem.md` l. 185-193, `NOTES.md` l. 114-121, `param_factor.py` |
| M42, M46 (R8) | the stage-9 and stage-10 systems at infinity in P(1, B), B = (2, 4, 1, 3, 2) | six persistent boundary components over p0, special points z5, z6, O*, C3, C4 with rank-drop minors in (h0, g0, s0), all homogeneous (16h0 + g0, 96h0 - 11g0, 4h0 - g0, 3h0 - 52s0, ... and sextics); the h0 = s0 escape goes to the cusp z5. Nobody computed the escape locus as a whole; M46's minors are not in it (T2) | `swarm/M42/result.md` rows 4-5, 10; `swarm/M46/theorem.md` Prop. 4, `result.md` Open 3, 5 |
| M40 (R8) | (R) mechanism; census of h0 = 1 mod 53 (746 points) with the Galois orbits of the jets at every point | E_det (rank drops) a surface, E_T a curve; the orbit degrees are Frobenius cycle types that nobody read as monodromy (read here, T1) | `swarm/M40/result.md` Sec. 4-5, 7; `runs/census_planeI_h1_p53.jsonl` |
| M63, M67 (R9) | censuses mod 29-47 | U8: about a third of the points degenerate; generic vdim 535 mod 29, 41 (bad primes) | `swarm/M63/result.md` Sec. 8; `swarm/M67/prior/s9_vdim_sample_p*.txt` |
| X40 (R9) | smoothness of the crossing fibres | five sampled fibres reduced, the family smooth over a0 | `swarm/X40/REVIEW.md` v1-2 |
| M65 (R9) | E_T(R), I28 | E_T(R) a real curve through a certified jet in D_ell; on H one combination of F1..F5 vanishes identically (heuristic counts); U14 (non-rigid jets near folds, two examples) | `swarm/M65/result.md` Sec. 4 |
| M60's prior-art check (R8) | E_T explicit | judged "a two-parameter elimination larger than the stage-10 plane": det M of degree 32-34 with 5e4 terms at a slice, the kernel form crashed msolve at 2.1 GB at a slice | `swarm/M60/PRIOR_ART.md` |
| M69 (R10, prior art, parallel) | X38's conic | the residual is the quadric cone 48 g s = (g - 8h)(g + 14h), an artefact of two certificate orders; stage-9 fibres on it reduced of degree 536 | `swarm/M69/PRIOR_ART.md`, `prior/s9_fibre_p65521.txt` |

Not on record before this check: the monodromy group of any (AX) cover; the escape locus beyond M31's four planes; the
branch locus; the relation of H to the ramification of X.

## What is new

Everything in T1-T4 below. Not answered by the first test: the equations over Q of D's non-planar components and of
its seventh plane-like component, B's components and its degree on a line.

## First test (run): what it measured

**T1. Frobenius cycle types (`prior/frob.py`, `frob_analyse.py`, `frob_analyse_lib.py`).** At 200 random points of
F_p^3 with h0 g0 s0 != 0 per prime: vdim of the fibre and the eliminant of a random linear form u (msolve `-P 1`, u
the last variable; msolve's separating form checked to be u), its squarefreeness and factor degrees (flint). A point counts if
vdim = degree = 536 and the eliminant is squarefree (reduced fibre, u separating): its factor degrees are the cycle
type of the Frobenius at that point.

| p | usable points | transitive (subset-sum test) | elements with a prime cycle q in (268, 533] | even / odd | share with a fixed point (S_n: 0.632) | mean #cycles (S_n: 6.86) |
|---|---|---|---|---|---|---|
| 65521 | 199 | yes | 24 | 100 / 99 | 0.673 | 6.79 |
| 65519 | 200 | yes | 20 | 108 / 92 | 0.625 | 6.99 |
| 1009 | 194 | yes | 23 | 95 / 99 | 0.701 | 6.94 |
| 47 | 129 | yes | 18 | 70 / 59 | 0.659 | 7.05 |
| 43 | 126 | yes | 18 | 66 / 60 | 0.651 | 6.97 |
| 53, second engine | 457 | yes (one full 536-cycle) | 48 | 218 / 239 | 0.650 | 6.99 |

Second engine (`prior/m40_census_cycles.py`, `.txt`): M40's census of the plane h0 = 1 mod 53, written with M40's own
model (M32's jet model, not qexp/CORE10), at the 457 points with 536 simple jets. Shared: msolve.

Reading. At each prime the Frobenius elements generate S_536: an orbit of size a < 536 would be a sum of cycle
lengths of every element, and no a is (transitive); a cycle of prime length q with 268 < q <= 533 gives, raised to the
product of the other lengths, a q-cycle; a transitive group with a q-cycle, q > n/2, is primitive, and a primitive
group with a prime cycle of length <= n - 3 contains A_n (Jordan); odd elements give S_n. Both signs at one prime
exclude a discriminant equal to a constant times a square, so the geometric group (normal in the arithmetic one, with
cyclic quotient) is S_536 too. The Galois group of the reduction at a good prime is a subgroup of the group over
Q(h0, g0, s0), so that group is S_536 as well. Statistics match random elements of S_536. **CLAIM** (exact mod p at
five primes plus an independent model mod 53; the argument is standard: Dedekind/Frobenius at étale points, Jordan's
theorem, specialisation of Galois groups; not refereed).
Consequences: geometrically irreducible; primitive (no block system: no intermediate cover X -> X' -> A^3, no
fibrewise involution; no deck transformation, as the centraliser of S_536 is trivial); no rational sheet (most Frobenius elements have no fixed point, so the 536 is not 1 + 535 with
the escaping sheet on h0 = s0 as a section). Any statement about "which sheets" must be symmetric in all 536.

**T2. The degeneracy loci (`prior/scaling_check.py`, `plane_map.py`, `plane_analyse.py`, `plane_candidates.py`,
`plane_search.py`).**
- D is a cone: along the rays lam P (eight values of lam) through three escape points mod 1009 the vdim stays below 536
  (535; 534 where a second component passes); B is not: at the non-reduced point (632, 45, 269) mod 1009 the fibre is
  reduced for lam != +-1 (`scaling_check.txt`), and likewise at (1, 4, 15) mod 47 (`scaling_check_b.txt`; the other
  three points tried there were non-separating linear forms, below).
- So the plane h0 = 1 shows all of D with h0 != 0. Full maps of it ((p - 1)^2 points):

  | p | escape (vdim < 536) | x p | non-reduced, vdim 536 | x p | lines of D in the plane | escape points off them (x p / (p-1)^2) |
  |---|---|---|---|---|---|---|
  | 43 | 592 of 1764 | 14.4 | 30 | 0.7 | 7 | 311 (7.6) |
  | 47 | 651 of 2116 | 14.5 | 41 | 0.9 | 7 | 342 (7.6) |

  Drop sizes at escape points 1-6. "Non-reduced" counts a point when none of five random linear forms gives a
  squarefree eliminant of degree 536 (`recheck_nonred.py`, `.txt`): one form alone flagged 60 and 69 points, half of
  them only because the form did not separate two points (likely at small p; the same caveat applies to the
  (536, 535) entries at 43, 47 in `frob_analyse.txt`, which were simply left out of T1). Together, 35 % (p = 43) and
  33 % (p = 47) of all points: U8's "about a third".
- The seven lines, read as planes through 0 and tested at 6 random points mod 65521 each (`plane_candidates.txt`):
  h0 = s0 (vdim 535), 4h0 + 5g0 = 0 (535), g0 = 2h0 (534), 2h0 + s0 = 0 (534) (M31's), **5g0 = 12h0 (533)** and
  **5g0 = 12s0 (535)** (new); the seventh line (g0 = 40 h0 mod 43, g0 = 39 h0 mod 47) is no plane b g0 = a h0 with
  |a| + b <= 160 (`plane_search.txt`), so it is a plane of larger height or part of a curve that splits at both primes.
  Not in D: M46's boundary minors 96h0 - 11g0, 16h0 + g0, 4h0 - g0, 3h0 - 52s0, 16h0 + g0 - 48s0, 2h0 - g0 - 2s0,
  18h0 - 9g0 - 16s0, the lines g0 = -4h0 and 8h0 + g0 = 0, M69's quadric cone (vdim 536 at all 6 points of each).
- At p = 65521 the degeneracy is invisible to sampling: 1 escape point among 200 (on 2h0 + s0 = 0), at 1009 5 escapes
  and 1 non-reduced fibre (two linear forms) among 200 (`frob_analyse.txt`).
- Why a cone (`prior/top_layers.py`, `.txt`): the B-top layer of each of core[0..4] is quasi-homogeneous for the
  weights (3, 1, 4, 2, 3) on (s1v, s2v, nr2, nr3, ni2) and 5 on h0, g0, s0 (exact: sympy on the supports; checked
  numerically mod 65521: T_j(lam P, mu^-v x) = mu^k_j T_j(P, x), lam = mu^5, v = (7, 19, 1, 13, 7), the same weights
  modulo B). No grading makes the top two layers homogeneous, nor the whole rows (agrees with M64). So the
  system at infinity (M42/M46's B-faces) has a hidden one-parameter symmetry that the cover does not have. A locus
  decided by the top forms alone is a cone; that every escape is decided by them is not shown, but D is a cone in every
  test. For M69's question (why is the quadric cone homogeneous): a hypothesis, not tested here, is that the two
  certificate orders degenerate on a locus decided by the leading weighted forms of the stage-11 core in X38's weight,
  which would make it a cone for the same reason.

**T3. H against the ramification of X (`prior/h_points.py`, `.txt`).** At the 18 points of M40's census mod 53
(plane h0 = 1) with a jet of rank M = 27 (on H, the odd degeneracy; one of them the E_T point (1, 3, 39)): the CORE10
fibre and three eliminants. 17 fibres are reduced (vdim = eliminant degree, squarefree), among them the E_T point; one,
(1, 12, 17), is non-reduced under all three forms (about 0.3 expected by chance at 0.8/p). If H were in the
ramification locus, all 18 would be non-reduced. So H and E_T are not in the even ramification locus (CLAIM, mod 53, 18 points); 8 of the 18 are escape
points, the share of D at p = 53 (chance).

**T4. Degrees on one random line (`prior/line_degree.py`, `line_trace_p65521.json`, `line_trace_planes.py`, `.txt`;
`branch_line.py`, `.txt`).** On a random line P0 + t d mod 65521: the sum of u over the 536 sheets (u a fixed random
linear form) is a rational function of t whose poles are exactly the escape points; values from 3040 msolve
eliminants (240 s on 4 cores), Padé reconstruction checked at 40 held-out samples (the reconstruction was validated on
synthetic rational functions first).
- Escape divisor: numerator degree 686, denominator degree 681 = the pole orders (1 to 14) summed over **187 distinct
  points**, of which 15 are F_p-rational (about one per F_p-rational component, as for 14 components). All six known
  planes are among the poles (pole orders 8, 2, 8, 4, 11, 8 for h0 = s0, 4h0 + 5g0, g0 = 2h0, 2h0 + s0, 5g0 = 12h0,
  5g0 = 12s0). So **D is a cone of degree about 187** (one line; a lower bound if residues cancel at some point),
  irreducible factors over F_p of degrees 40, 29, 18, 13, 10, 7, 6, 6, 5, 5, 5, ... and 15 linear.
- Branch divisor: not measured. The ramification system over the line (core[0..4], J w = 0, c . w = 1 in x, t, w: 11
  equations, 14083 terms) crashed msolve at the 3 GB cap after 89 s (`branch_line.txt`). The norm of det J along the
  line (`line_degree.py ... both`, 1.2 s per sample) needs more samples than its total degree, presumably several
  thousand (its poles alone include the 681 of the escapes): about 1-2 core-hours, not run within this check's hour.

## Reading against the question

1. Irreducibility and monodromy: S_536 (T1). The hope "a splitting of the cover splits (i)" is dead: there is no
   splitting, no block, no intermediate cover, and any sheet can be moved to any other by monodromy.
2. Branch and degeneracy: U8 is explained (T2): D, a cone of about 14 F_p-rational components (six planes identified),
   plus B, about one component. The bad primes 29 and 41 (one sheet lost at every point) fit a cone at infinity that
   degenerates mod those primes; not analysed.
3. Z:
   - What is known about Z: generic validity gives a proper closed Z (fc3ae9bc); M40 Theorem 2 (ae63ff29, ACCEPTED)
     gives the container Z ∩ {g0 s0 != 0} ⊂ closure of π(E_T), E_T = {invariant stage-9 jets with v(y) in Pi(y)}
     (v != 0 when g0 s0 != 0). E_T is a curve by the count (M40 Sec. 5) and locally by M65's square system at h0 = 1
     (one F_53-point found by M40 in 746 points of h0 = 1; a surface would give about 15, M60's check). K28 records
     this as "a filter, not an all-parameter route" because (R_A) fails on E_T; read as a container, it says (i) can
     fail only on a curve. "What Z must contain" beyond h0 g0 s0 = 0 is nothing: Z is only the complement of where (i)
     is proved.
   - The cover's loci do not carry Z: there is no mechanism (escaping sheets are not jets; the F_i are polynomial
     functions on X, nothing happens to them at ramification), and the one E_T point tested lies over a point where the
     fibre is reduced and complete (T3). The question's "Z inside the branch locus plus the known planes" has no support.
   - The five functionals: 3 of M67's 6 triple hits lie on D (vdim 535 twice, 534 once on 2h0 + s0 = 0); D holds
     30-40 % of the points at those primes, so this is chance level (as M67 said: about 0.4 for 3 or more of 6). The pair-hit
     counts per prime (16 to 54) are not constrained by the cover's monodromy.
   - U5: a census point is a hit when the fibre has a common zero over the algebraic closure, so the relevant Galois
     action is that of Gal(Q-bar/Q) on the finite set π(E_10) of parameter points (K54's blind spot), not the monodromy
     of X over Q(h0, g0, s0). S_536 says nothing about U5.
   - U2: for (i) and (ii-a) the stage-9 criteria fail on E_T (expected a curve, odd sector) and E_q; neither is D or B
     (T3 for E_T).

## Expected failure mode (of a lane on the question as posed)

It would refine T2 (exact equations of D's components over Q, the degree of B) and find no link to Z, because the
link does not exist where the question looks for it: Z's container is defined by the odd sector (H, E_T), and H is
transverse to the even ramification (T3).

## Required reading (for any follow-up)

`swarm/M40/theorem.md` Sec. 0-3 and `result.md` Sec. 4-5, 7 (E_det, E_T, the support reduction); `swarm/M65/result.md`
Sec. 4 (E_T(R), the collinearity reading, I28); `swarm/M60/PRIOR_ART.md` (the walls of an explicit E_T); facts
ae63ff29, 0e3b3ff8, accd84a5, 45dd7b17, c9108d5f, fc3ae9bc, f306189d; K28, K54, K55, K63, K71; `rounds/R10/IDEAS.md`
I28, U2, U5, U8, U14; this file and `prior/`.

## Recommendation: do not launch M68 as posed

- (1) is answered (S_536, T1), (2) is answered to census level (T2, T4), (3) is mis-posed (Z's container is π(E_T),
  not the cover's branch or escape locus; U5 is not a monodromy question). A lane would add exact equations of D's
  components and the degree of B: understanding of a nuisance for censuses, not of (i).
- For the record (the orchestrator decides): the facts "monodromy of the stage-9 cover is S_536 (CLAIM)" and "U8 = the
  escape cone D plus the branch locus B (CLAIM)"; U8 can be closed and U10's "other drop planes" pointed to T2 (the
  drop planes are planes of the escape cone, which comes from the quasi-homogeneous system at infinity; the planes
  themselves are still not derived).
- If the user wants a lane aimed at Z itself, the question to brief is E_T: "is π(E_T) computable (degree, components,
  equations), and is (i) along it a one-parameter problem for K65?" Z ∩ {g0 s0 != 0} lies in it, it is expected a curve, and on
  it three conditions remain (I28). Its walls are on record: det M has degree 32-34 and 5e4 terms at a slice, the kernel
  form crashed msolve at 2.1 GB at a slice (M40), and M60's check judged E_T on a plane larger than the stage-10 plane.
  A brief would need a structural reduction of the odd sector on the cover first (as CORE10 did for the even sector:
  rank C = 26 identically, so S is a 2 x 2 Schur complement; is det C_I a monomial on X?). That needs its own prior-art
  check; this one did not test it.
- What the brief had to give up: the whole question. `MISSION.md` records the decision and, should the user launch
  anyway, a narrowed residual brief.
