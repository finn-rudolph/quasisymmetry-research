Last updated 2026-11-30 04:20 by M123 (Claude Opus 5.5) -- DRAFT; finished at the end of the lane

# M123 result: (AX)(i) at stage 10 on families, by exact certificates in the jets AND the family parameter

## Most important first

0. **Exact: stage 10 holds on whole lines of the graph.** On (3, 6, s0), (3, -12, s0) (X38's lines [7773d0ac]) and
   (3, -7, s0) (one of M60's lines [1de2d8ff]), J_10 is empty at every s0 != 0, complex jets included, relative to
   M119's presentation: one identity DEN * s^5 = sum NUM * m * F_j over Z per line (about 30k rows, DEN 230-307 kbit,
   1.7-2.3 GB), computed and checked by both programs on the cluster in 2 h 45 - 3 h 19 each (LINES). These CLAIM
   facts become exact (pending the referee). Running: (1, g0, 1) (M119's PARAMETER_LINE), (1, -2, s0) [0ffe66e9]
   (also locally), (3, g0, 2), the h-line (t, -7, 2), M60's general line (certificate degree 55 found, target
   (3+5t)^5 (2t-7)^6 (2+11t)^5, lifting) and a random line.
1. **Exact: stage 10 holds on whole rays.** For eight directions Q, J_10(t Q) is empty for every t != 0, complex
   jets included, relative to M119's presentation: (-1, 2, -1/2) (M112's point), (3, -7, 2) (where M60's four lines
   meet), (1, 1, 1) (M119's base point, on h = s), (1, -2, 3/2) (X29's exact point) and (1, 1, 3/4) (both on the
   boundary v = 0 of D_ell), (1, 1, -2) (on s = -2h), (1, 3, 2) and (-2, 5, 1) (base points of the brief writer's
   random lines). Each is one identity DEN = sum NUM * m * P^_j over Z (about 15k rows, DEN 109-169 kbit,
   0.4-0.6 GB), checked by two programs that share no code (and a third, probabilistic reader on the first);
   20-58 min each on the workstation. Proof and certificates: `lane/RAYS.md`, `lane/evidence/ray*.txt`.
2. **Mod p, whole planes have no exceptional point:** the plane h0 = s0 through the origin (msolve `[1]` at 65521,
   226 s, 32 GB) and the brief's plane (1, g0, s0) (`[1]` at 65521, 3 h 07, 386 GB): the ten stage-10 numerators have
   no common zero there off the guards. The first planes decided at stage 10 (the graph: "no plane is decided at
   stage 10"). Running: the chart h0 = 1 of all parameters (FAMILIES, two primes) and nine more planes (CONES). Mod p
   at two primes, msolve also decides all six coordinate lines of the graph (`[1]`).
3. **Rays are cheap because of a grading.** With weights nu = M119's + 1 = (5,4,3,3,2) on the jets and 1 on h, g, s,
   all terms of a numerator differ in weight by even numbers (the z-parity), so the numerators are the slice eps = 1
   of quasi-homogeneous P^_i(w; h, g, s, eps), eps of weight 2 (the normalisation of the quadratic part of chi; the
   grading is the parabolic scaling (x, y, z) -> (mu^2 x, y, mu z)). The parameter space is P(1,1,1,2); a ray tQ is
   the eps-line (Q, 1/t^2), on which the guards are constant and eps (degree <= 9) never raises M119's weighted
   degree. The grading is unique (no second one exists), so the parameter space is genuinely 3-dimensional.
4. **The price of a family is paid in jet weight, not in parameter degree.** The brief's form (M119's degree-18
   multiplier sets, cofactors polynomial in the parameter) needs graded degree > 40 even on a ray where nothing is
   exceptional; one Macaulay matrix in the jets and the parameter together (M119's weights, parameter of weight 1)
   gives the ray at degree 22 = 18 + 4. Lines cost 2 x 22 + (the parameter's excess degree) with the parameter at
   half weight: 46-48 for coordinate lines (exact solves on the cluster: LINES), about 56 for general lines.

## Results

(evidence levels as in rules/COMMON.md; "exact" = an identity over Z checked by two programs of this lane; no
referee yet)

| # | statement | level | where |
|---|---|---|---|
| R1 | Hidden grading: every term of numerator i has weight rho_i - 2k (weights 5,4,3,3,2 / 1,1,1), rho = (14,12,20,18,22,20,18,26,24,28); so the numerators are P^_i(w; h, g, s, 1) with P^_i quasi-homogeneous, eps of weight 2 | exact (all terms checked) | `lane/grading.py` |
| R2 | Numerators 1, 2, 3, 6, 7, 8 are divisible by gs, hs, hgs, gs, hs, hgs (the Laurent shifts are not tight) | exact | NOTES item 7 |
| R3 | J_10 empty on the whole ray t(-1, 2, -1/2), t != 0 (M112's point; in D_ell) | exact, two programs | `lane/evidence/ray112_D22.txt` |
| R3b | the same on the ray t(3, -7, 2) (M60's four lines meet at (3, -7, 2); in D_ell) | exact, two programs | `lane/evidence/ray3m72_D22.txt` |
| R3c | the same on the ray t(1, 1, 1) (M119's base point; h = s, where a stage-9 branch escapes) | exact, two programs | `lane/evidence/ray111_D22.txt` |
| R3d | the same on the ray t(1, -2, 3/2) (X29's exact point; on v = 0, the boundary of D_ell) | exact, two programs | `lane/evidence/ray1m2x_D22.txt` |
| R3e | the same on the ray t(1, 1, 3/4) (M119's exact point on v = 0) | exact, two programs | `lane/evidence/ray11v_D22.txt` |
| R3f | the same on the ray t(1, 1, -2) (M119's exact point on s = -2h) | exact, two programs | `lane/evidence/ray11m2_D22.txt` |
| R3g | the same on the ray t(1, 3, 2) (the brief writer's random line A's base point; in D_ell) | exact, two programs | `lane/evidence/ray132_D22.txt` |
| R3h | the same on the ray t(-2, 5, 1) (random line B's base point; in D_ell) | exact, two programs | `lane/evidence/raym251_D22.txt` |
| R10 | **J_10 empty on the whole line (3, 6, s0), s0 != 0** (X38's line, [7773d0ac]): D' = 46, DEN * s^5, 29926 rows, DEN 230267 bits, 1.7 GB | exact, two programs (cluster) | `rounds/R13/cluster_out/M123_LINES/36s_31054943.txt` |
| R11 | **the same on the line (3, -12, s0)** ([7773d0ac]): DEN 268918 bits, 2.0 GB | exact, two programs (cluster) | `.../3m12s_31054944.txt` |
| R12 | **the same on the line (3, -7, s0)** (M60's, [1de2d8ff]): DEN 306829 bits, 2.3 GB | exact, two programs (cluster) | `.../3m7s_31054947.txt` |
| R4 | J_10(3, -7, 2) = {} (M60's four lines meet there); J_10(-1, 2, -1/2) = {} | exact, two programs | `lane/evidence/ptM60_D18.txt`, `pt112test_D18.txt` |
| R5 | eps-line of M112's direction: the ideal of the P^_i in Q[w, eps] is the unit ideal mod 65521 (msolve 1.4 s): no zero at any eps, eps = 0 included | CLAIM (one prime) | NOTES item 4 |
| R6 | eps = 0 is regular: at (Q, 0) for Q = (-1,2,-1/2), (2,-1,3), (1,1,1) M119's degree-18 matrix has rank 1402 and e_0 in its row span | CLAIM (mod 2^31-1) | NOTES item 2 |
| R7 | Plane h0 = s0 (through the origin): no common zero with g0 h0 != 0 | CLAIM (one prime; second prime in CONES) | cluster 31049916 |
| R7b | The brief's plane (1, g0, s0): no common zero with g0 s0 != 0 (msolve 3 h 07, 386 GB, F4 to degree 18) | CLAIM (one prime) | cluster 31049915 |
| R7c | 100 of 100 random rational directions (1, a, b): the eps-line (whole ray) is the unit ideal | CLAIM (one prime, a sample) | `lane/evidence/ray_sample_p65521.txt` |
| R8 | Line (1, g0, 1): no zero for g0 != 0 (msolve with guard, 44 s); joint Macaulay matrix: lowest d(g) in the row span is g^6 at degree 48 | CLAIM (mod p) | NOTES items 4, 11 |
| R9 | Line (1, -2, s0): lowest d(s) is s^5 at degree 46; msolve with guard s: [1] at 65521 and 65519 | CLAIM (two primes) | NOTES item 11, `scratch/lane/msl/summary.txt` |

(further rays and cluster results: below and in `lane/RAYS.md`)

## The price of a family certificate (item 2 of the brief)

The brief's "line annihilator" is here the lowest-degree d(t) whose product with 1 lies in the row span of the
Macaulay matrix in the jets AND the parameter at degree D (affcert.py's probe reports it, factored mod p). All mod
2^31-1 unless stated; "exact" rows are certificates checked by two programs.

| family | weights (jets / parameter) | D | d(t) | rank (rows) | exact certificate |
|---|---|---|---|---|---|
| eps-line of M112's direction (= the ray) | 4,3,2,2,1 / 1 | 22 (21 fails) | 1 | 15311 (18513) | 14961 rows, DEN 109375 bits, 410 MB, 30 min |
| the point (-1,2,-1/2) | 4,3,2,2,1 / - | 18 | 1 | 4571 | DEN 12772 bits, 4.5 MB, 20 s |
| the point (3,-7,2) | 4,3,2,2,1 / - | 18 | 1 | 4571 | DEN 19805 bits, 7 MB, 30 s |
| line (1, g, 1), factors g divided out | 8,6,4,4,2 / 1 | 48 (46 fails) | g^6 | 39360 (47151) | cluster (LINES) |
| line (1, -2, s), factors s divided out | 8,6,4,4,2 / 1 | 46 | s^5 | 31361 (36421) | cluster (LINES); local chain running |
| line (3, 6, s) | 8,6,4,4,2 / 1 | 46 | s^5 | - | 29926 rows, DEN 230267 bits, 1.7 GB, 3 h 19 (cluster, 32 cores) |
| line (3, -12, s) | 8,6,4,4,2 / 1 | 46 | s^5 | - | 29888 rows, DEN 268918 bits, 2.0 GB, 2 h 45 |
| line (3, -7, s) | 8,6,4,4,2 / 1 | 46 | s^5 | - | 29964 rows, DEN 306829 bits, 2.3 GB, 2 h 48 |
| M60's general line (3+5t, -7+2t, 2+11t), guards divided out | 8,6,4,4,2 / 1 | 55 | (3+5t)^5 (2t-7)^6 (2+11t)^5 | - | lifting on the cluster |
| line (1, g, 1), weights 4,3,2,2,1 / 1 | | 24, 25, 26 fail | - | - | - |
| brief's form on the ray (M119's degree-18 multipliers, cofactors in eps) | graded | N > 40 | - | - | - |

msolve (F4 mod p, guard by a Rabinowitsch row) on the same families: ray 1.4 s; (1, g, 1) 44-76 s, 1.3 GB;
(1, -2, s) 57 s, 0.8 GB, both [1] at two primes; plane h0 = s0 226 s, 32 GB (cluster); a general line and the plane
h0 = 1: more than 3-4 GB (cluster).

## Relation to the graph (proposals for the referee and the merge)

All under the graph's quantifiers in (h0, g0, s0) = M119's (h, g, s); stage = the nominal stage; "relative to M119's
presentation" = the residuals of `swarm/M119/review/gen_full.py` (sha256 f75c7748..) are necessary conditions where
h0 g0 s0 != 0 (M119 REVIEW verdicts 1, 4, ACCEPTED).

- New fact, part of (AX)(i) [73f54d5f]: **(AX)(i) at stage 10 on eight whole rays (M123).** For Q = (-1, 2, -1/2)
  (M112's point), (3, -7, 2) (M60's lines meet there), (1, 1, 1), (1, -2, 3/2) (X29's point), (1, 1, 3/4),
  (1, 1, -2), (1, 3, 2), (-2, 5, 1), J_10(t Q) is empty for every t != 0, complex jets included. [exact | internally checked by two programs], relative to M119's
  presentation; independent of qexp, CORE10, M112. Files `swarm/M123/lane/RAYS.md`, `lane/evidence/ray*.txt`.
  Note: implies stage 15 and 17 on M112's line (M120's ILINE6/ILINE7 there in M112's presentation).
- New structure fact: **the hidden grading of M119's stage-10 numerators** (exact; `lane/grading.py`), with the
  consequences "parameter space P(1,1,1,2)", "a ray is an eps-line" and "lines meet eps = 0 at infinity".
- **[7773d0ac] becomes exact** (both lines (3, 6, t) and (3, -12, t)) and **M60's line (3, -7, t) of [1de2d8ff]**:
  exact certificates checked by two programs inside the cluster jobs (R10-R12), relative to M119's presentation;
  a referee's independent check of the certificates (on the cluster, where they are kept) is the next step.
- Evidence lines (CLAIM, a second engine: M119's presentation, msolve, guard t, two primes 65521/65519) for
  [0ffe66e9] (1, -2, t), [1de2d8ff] (3, t, 2); and for M119's line (1, t, 1). `lane/evidence/msolve_lines.txt`.
  Their exact certificates are running (LINES 1g1, 1m2s, 3g2).
- Note on [73f54d5f]: "the plane h0 = s0 is decided at stage 10 mod 65521 (M123, msolve on the cone family
  (1, a, 1, eps), 226 s; second prime: CONES)" -- the first plane decided at stage 10. Further planes: CONES;
  everything with h0 != 0: FAMILIES chart_h1.

## What this says about the structure of the problem (graded)

- (exact, `lane/grading.py`; reading from M119's coordinates) The grading: the coefficient of x^a y^b z^c in chi has
  weight 2a + c, h, g, s weight 1, and a hidden constant eps of weight 2 normalises the quadratic part
  (chi = y + eps (xy - h xz) + ..). It is the PARABOLIC scaling (x, y, z) -> (mu^2 x, y, mu z) with the field
  direction y fixed; the determinant conditions are invariant under linear coordinate changes up to a constant, so
  the scaling maps jets to jets. What is not trivial (any system can be homogenised): all defects are even (the known
  z-parity, so eps = kappa^2 is a variable), and with these jet weights eps has degree <= 9 and never raises M119's
  weighted degree. The grading is unique (the term-difference lattice has rank 8 of 8 without eps, 8 of 9 with it),
  so the parameter space P(1,1,1,2) is genuinely 3-dimensional. M121's dilation weights with a homogenising kappa
  of weight 1 on the raw Cauchy system are a different homogenisation (and gave no identity up to degree 22).
- (exact consequence) Every line P + tQ of the chart R^3 meets the divisor eps = 0 at t = infinity, at (Q : 0); a
  ray tQ is the single direction Q with eps varying, and its guards are constant. Hence the brief writer's t^15 at
  the origin of M112's ray is a chart effect: on the eps-line the annihilator is 1 (no exceptional point at all,
  eps = 0 included).
- (computed) The cost of an exact family certificate is governed by how the family parameter enters the generators.
  In M119's jet weights (4,3,2,2,1), the excess of the generators' weighted degrees over M119's (7..12) is 0 for eps,
  at most 4 (in half units) for g or s with the parameter at half weight, 11-12 for h and for general lines. The
  observed Macaulay degree is 22 for rays (18 + 4; no eps^b target helps at 20 or 21) and 2 x 22 + excess for lines
  (48 for (1, g, 1), 46 for (1, -2, s)). The certificate's height is about 7 bits per unit of rank on rays (3 at
  points): 110-170 kbit, so 7-11k lifting steps.
- (computed, mod p) No exceptional point anywhere: rays, the six coordinate lines, the plane h = s are all the unit
  ideal off the guards. Together with the census [73f54d5f] this supports: (i) at stage 10 holds for every complex
  (h0, g0, s0) with h0 g0 s0 != 0 (M119's open question 1). The decisive mod-p test is FAMILIES' chart_h1.

## What failed, and its exact scope

- The brief's certificate form on a ray: M119's degree-18 multiplier sets with cofactors polynomial in the parameter,
  in the graded shape (cofactor of row (i, mu) of degree <= N - rho_i - nu.mu): no certificate up to N = 40 on M112's
  eps-line (mod 2^31-1), although the line has no exceptional point. Scope: only this multiplier set; the joint
  Macaulay matrix (jet weight allowed to exceed 18) succeeds at degree 22.
- Singular std/lift mod 32003 on the eps-line system: no answer in 1100 s (msolve: 1.4 s). Scope: Singular's
  default std in dp, one run.
- Workstation msolve on the plane h = 1 (two parameters) and on a general line: out of memory at 3-4 GB. Scope:
  memory only; the cluster runs these.
- Exact certificates for general lines (and the h-line) in this form: the generators' integers reach 80-127 bits
  (handled now by `lane/dixon_wide.c`) and the Macaulay degree is expected near 56 (half weight), i.e. 70-110k rows:
  cluster scale, possibly days. Not shown to fail; LINES measures it.

## Unfinished runs; pending cluster requests

(state at the end of the lane; `cluster/README.md` has the commands and how to read each end)

- FAMILIES (msolve mod p): chart_h1 at 65521 and 65519 (all of h0 != 0; 760 GB each), plane1gs (the plane h0 = 1).
- LINES (exact certificates): 1g1, 1m2s, 36s, 3m12s, 3g2, 3m7s (running at 04:16), hm72, M60gen, lineA (waiting).
  M60gen should be resubmitted from a commit at or after e704d7f (wide right-hand side; see the README's correction).
- CONES (msolve mod p, two primes): ten planes through the origin, each containing graph lines.
- EPS0 (msolve mod p): the divisor eps = 0 over all directions.

## Ideas not pursued; what I would try next

- **All of h0 != 0 from one rank statement** (NOTES item 18): the degree-22 ray matrix M(a, b) over the plane of
  directions (1, a, b); if its rank never drops off a b = 0, every ray has a degree-22 certificate. Mod p the
  rank-drop locus could be searched along lines of directions (a cone family); a proof needs the minors.
- **D_ell by a covering of directions.** D_ell is a cone; a ray certificate at degree 22 exists on a Zariski-open set
  of directions (rank 15311 with 1 in the row span is an open condition). Interval arithmetic on the 18513 x 16303
  ray matrix over a box of directions (a lower bound for a 15311-minor's smallest singular value against the
  variation over the box) would certify whole boxes; finitely many boxes cover any compact set of directions inside
  D_ell. The obstacle is the boundary (guards g s = 0 and v = 0), near which boxes must shrink: it needs a separate
  local argument there (the guard annihilators). Large but conceivable; it would give (i) on compact parts of D_ell
  exactly.
- **Exact planes.** msolve decides a plane through the origin in minutes (F4 matrices about 50k x 70k), but a single
  Macaulay certificate for a cone family is about 200k x 200k at degree 48 (7 variables): out of reach. An exact
  route would trace F4 over Q (sequence of exact reductions, Traverso-style trace), or the rank statement above
  restricted to a line of directions. Estimate: weeks of engineering, cluster days.
- **Lines on the workstation**: resumable lifting across several one-hour `sw run`s (dixon's resume mode and the
  digits on disk, both in place) would make (1, -2, s) and (1, g, 1) local (about 2-3 h each). Not done: the
  cluster has them.
- **The parabolic scaling at every stage**: if each stage's jet equations carry the same grading (expected from the
  invariance of the determinant conditions), the ray trick applies at stages 11-17 and to (ii-a) (rays of M120's
  systems), and every line study (M60, X38, M119) can be redone on rays and cones.
