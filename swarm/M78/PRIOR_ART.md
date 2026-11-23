Last updated 2026-11-23 08:06 by the prior-art checker of M78 (Claude Opus 5.5)

# M78 prior-art check: escape along L at stage 11 with a2..a5 the lowest growing background, the quadratic terms (I52)

Question as agreed (orchestrator and the user, 23 Nov; lowest priority of three; `rounds/R10/IDEAS.md` I52;
`swarm/M75/REVIEW.md` Open ends item 5): in the blown-up system G = J(y)(1, xi) + s0 N(y, xi, s0) along the symmetric
jets L, with a2..a5 allowed to grow (the regime M64's product coordinate does not reduce), which weight cones of
(s0, xi, a) carry a leading system WITH the quadratic terms that has solutions over (h0, g0) in the closure of D_ell;
first the cone (1,0,1,1,0) on (S, R2, R3, A, B) (the constructed family's direction) and the conic of U24; and how to
make "leading order" a necessary condition (K53's embedded lengths rather than generator-level initial forms, K47).
Scope: the edge s0 = 0 of D_ell only, never its interior.

Evidence words of `rules/COMMON.md`. Nothing here is refereed.

## Answer in brief

1. **The first test answers the question as posed: the quadratic terms never reach leading order.** Write qexp's raw
   conditions of nominal stage <= 11 (s0 an unknown) as F_i = (linear part in the normals x = (s0, s_j, nr_j, ni_j)) +
   (terms of normal degree k >= 2). Call a linear monomial a^A x_j an *exact dominator* of a nonlinear monomial
   a^A x^B of the same condition if it has the same background monomial a^A and x_j divides x^B. Measured
   (`prior/dominance.py`, `prior/dominance_sym.py`):
   - at (h0, g0) = (3, 5): all 116339 nonlinear monomials of the 85 conditions have an exact dominator (stage 10: all
     33958 of 53; stage 9: all 11320 of 35); exact rational arithmetic in qexp, 10 s; 84106 of them contain s0 and
     are dominated through the s0 column, the rest through a shared x';
   - with (h0, g0) symbolic over Q: all 116358 nonlinear monomials of the 87 conditions have an exact dominator with a
     nonzero coefficient polynomial (557 s, 2.05 GB).
   **Lemma D (argument, written here).** Let (h0*, g0*) be a point where every nonlinear monomial of every condition
   has an exact dominator whose coefficient does not vanish at (h0*, g0*). Take any arc (Puiseux in t -> 0) of
   stage-11 solutions with (h0, g0) -> (h0*, g0*), s0 -> 0, s0 != 0, and every normal coordinate x' = s0 xi -> 0
   (xi and the backgrounds a arbitrary, growing or not). Then in every row each term of s0 N has strictly smaller
   order of growth than its dominator in f = J(y)(1, xi), hence than the top of f; the initial form of G_i along the
   arc is the initial form of the face row f_i. Proof: growth weights s0 ~ lambda^(-sigma), xi_j ~ lambda^(w_j),
   a ~ lambda^(alpha); admissibility is sigma > 0 and w_j < sigma for all j. A nonlinear monomial a^A s0^b x'^B'
   (k = b + |B'| >= 2) becomes a^A s0^(k-1) xi^B' in G. If its dominator is a^A x'_j (j in B'), the weight
   difference is (k-1) sigma - sum over B' - e_j of w_t > 0, since |B'| - 1 <= k - 1 and every w_t < sigma; if it is
   a^A s0 (b >= 1), the difference is (k-1) sigma - sum over B' of w_t > 0, since |B'| <= k - 1. The background
   terms cancel (same A), so alpha may have any sign. Coefficients converge, the dominator's to a nonzero limit.
   Coordinates that vanish identically on the arc remove the monomial together with its dominator (shared factor).
   QED. At (3, 5) the hypothesis holds at stages 9 and 10 as well, hence for generic (h0, g0) there too.
   **Consequences.** (a) In raw coordinates the generator-level leading system of the full system G, with the
   quadratic and all higher terms, IS the face leading system, for every weight cone of every admissible arc. I52's
   object therefore returns M75's face scan: on the constructed family's cone (1,0,1,1,0) over generic (h0, g0), and
   on the conic U24 (not a failure curve, item 2), the leading systems have the solutions M75 found (over every
   (r, z), resp. over the conic). They decide nothing, as K78 says for the face system; the quadratic terms do not
   change that. (b) Conversely, and against K78's proviso ("necessary only while s0 N stays below the top terms"):
   off the failure curves the proviso always holds, so face leading systems in raw coordinates are necessary
   conditions for escape arcs, and a raw face cone with leading system `[1]` is a genuine exclusion. M75's 156 `[1]`
   classes were computed in X41's reduced coordinates (S, R2, R3, A, B); the reduction mixes rows, so they transfer
   only if domination is checked for the reduced full rows too (not done). (c) Interpretation: along every admissible
   arc each condition reads sum over face monomials c_m M_m (1 + eps_m) with eps_m -> 0: the full system is a
   monomial-wise o(1) perturbation of the face system. A solution of a generator-level leading system is realised by
   SOME such perturbation (put x = c t^(-w) and absorb the lower terms into one top monomial per row), so
   generator-level leading orders cannot separate the true N from an arbitrary small perturbation. Whether the
   specific N realises an escape is an ideal-level question (the face ideal over Q(r, z) is the unit ideal; M75
   REVIEW Verdict 9's certificate c(r, z) + s0 lambda . N = 0 is the first element the generators miss).
2. **Where domination fails: explicit curves, few monomials, among them the corner r = 4 of the elliptic face.** A
   nonlinear monomial loses all its exact dominators only on the zero set of the gcd of their coefficients. Over the
   (h0, g0)-plane these are about 2920 irreducible curves (`prior/dominance_sym_summary.txt`), each met by 1-13
   monomials: g0 = 0 (excluded, g0 != 0), g0 = 2h0 (13), h0 = 0 (9), **g0 = 4h0 (8: s0^2 a_n, n = 3..7, where
   a1 = (g0 - 4h0)/2 + 2 s0 loses its O(1) part; the corner v = s = 0 of the closure of D_ell, where M75's face cones
   (1,0,0,1,*) had their solutions)**, g0 = 8h0 (7), g0 = 6h0 (4), g0 = 3h0, -8h0 (2 each), g0 = -6h0 (1) and about
   2900 curves without a known role (1-13 monomials each, e.g. 4h0 + 5g0 with 4). Not failure curves: the conic U24,
   M75's cubic, g0 = -16h0, X41's H = 7r + z - 24. At points of six failure curves ((1, 4), (1/2, 1/2), (0, 5), (1, 8),
   (1, 6), (1, -6)) 1-8 monomials have no dominator at all (also none with a larger background), and each can lead its
   row at some admissible weight (LP, `prior/dominance_runs.txt`); at (3, 5) there are none. Even on these curves the
   face leading system returns for large sigma (s0 small against the growth), so its spurious solutions persist there
   too. Points where two coprime dominator coefficients vanish together were not listed (the optional part of the
   symbolic run aborted under the memory cap; finitely many points per monomial).
3. **The ideal-level repair is not cheap where it would matter.** At one random (r, z) mod 65521 the 44-row face
   system is `[1]` for msolve in 0.0 s with F4 pair degrees <= 7 (`prior/certificate_runs.txt`): pointwise, a
   certificate c = sum lambda_i f_i of moderate degree exists (Singular's std + lift did not return in 600 s, a strategy
   problem, not size; cofactors not extracted). But a pointwise certificate speaks only for arcs ending at that point, and over generic points
   there is no escape anyway (the escape locus is at most a curve: E_11 lies in E_10, a proper closed subset,
   fc3ae9bc). Finding or excluding the escape curves needs the certificate (or a tropical basis of the full ideal)
   over Q(r, z), with its own exceptional set: the two-parameter eliminations that M75 (whole-chart runs past its caps)
   and X41 (Gamma11 only by a case analysis of containers) found expensive, now with s0 and N added. K53/Lemma E at
   the boundary is blocked differently (an assessment, not tested): at s0 = 0 the conditions vanish on all of L, so the boundary over p0 = (h0*,
   g0*, 0) has no persistent family to compare lengths with (M46 needed one; its B-degrees were stable at p0, here
   s0 N changes them).
4. **Independent evidence already speaks against any escape (heuristic).** Escape along L means a curve in E_11
   reaching s0 = 0. (i) M41's census (K54): no point of E_10 over F_p^3 at 11 primes 31-73 (positive controls), so no
   positive-dimensional component of E_10 whose components Frobenius fixes at those primes (blind to large Galois
   orbits). (ii) X38's plane (97c10cc1, CLAIM two primes): no stage-11 jet at all over h0 = 3 for complex g0 s0 != 0.
   A surface component of E_11 meeting s0 = 0 along a curve C that crosses h0 = 3 at a finite point with g0 != 0
   would meet that plane in a curve of E_11 unless that curve lies in the lower-dimensional boundary of E_11, a
   coincidence. M75's candidate loci all cross it: r = 4 at (3, 12), the conic at two complex g0, the cubic at three
   g0. This does not cover isolated escape points (curves of E_11 ending on s0 = 0) or curves avoiding h0 = 3.

## Closest earlier attempts

- **M75** route 2 (`swarm/M75/result.md` Sec. 2, `REVIEW.md` verdicts 8-11, Errors 1-3; K78): the blown-up
  formulation, the calibration on X41's a3-pole at g0 = -6h0, the scan of 961 rays in {0..3}^5 on the reduced face
  system (202 classes, 45 with solutions, 12 over every (r, z)), the certificate argument (corrected by the referee:
  lambda(a, xi), not mu(a)), the product-coordinate reduction (a8: none; a7: I48 or J10's half; a6: stage-9
  analogue; a2..a5: open). Idea C (this question) not started.
- **X41** (`swarm/X41/result.md` Sec. 1-3, 6; `structural_analysis.md` Sec. 7; `guard_escape.md`; `prior/second.py`):
  the reduced face system, Gamma11 finite, the constructed family and its relations (C), Q(v, v) at points of Sigma
  (second order at finite backgrounds, not at infinity), the product coordinate.
- **M42** (`swarm/M42/PRIOR_ART.md` checks 2-3, correction 6; `REVIEW.md` verdicts 4-7, Errors 2): facial systems at
  infinity have curves of torus roots (B-face excess), weighted scans and syzygy rounds left spurious orbits, "the
  closure of the fibre is not the fibre of the closure"; J along L has full rank at random a, the top-level tail.
- **M46** (`swarm/M46/theorem.md` Sec. 2, Lemma E; K53) with M49/M50: escape excluded at one parameter point by
  embedded lengths compared with a persistent boundary family; M42/M43's "escape to O*" was a static root (K47).
- **M41** census (K54), **X38** plane h0 = 3 at stage 11 (97c10cc1): the evidence of item 4.
- `knowledge/attempts.md`, (AX)(i): the M75 and X41 lines; no attempt at the quadratic terms along L at infinity.

## What is new

The question itself (the role of N at infinity along L) had not been computed. After the first test nothing is left
of it at generator level: N never enters a leading system of an arc approaching L, except on explicit curves where
single linear coefficients vanish. New by-products: Lemma D (exact-background domination at stages 9-11), the
correction to K78's proviso (face leading systems are necessary conditions off the failure curves), the failure
curve g0 = 4h0 (the corner of D_ell's closure) as the one structural place where N reaches leading order.

## Expected failure mode (of a lane as posed)

It would rediscover item 1: every leading system it computes is a face leading system, so it reproduces M75's 45
classes with solutions and decides none of them, the first target (1,0,1,1,0) included. A lane that goes to the ideal
level instead (certificates or tropical bases over Q(r, z) with s0 and N) meets the two-parameter elimination wall of
M75 and X41 at a larger size, and could not finish in 150 minutes; it would still speak only for the edge s0 = 0.

## Cheapest decisive first test (run)

- Test 1 (exact-background domination, the decisive one): `prior/dominance.py L h0 g0 lp` (seconds per point; LP for
  undominated monomials) and `prior/dominance_sym.py 11` (symbolic (h0, g0); 557 s, 2.05 GB, cores 12-15). Logs:
  `prior/dominance_runs.txt` (stages 9-11 at (3, 5); six special points), `prior/dominance_sym_summary.txt` (the
  failure curves; the full 820 KB log is regenerable, git-ignored in `scratch/`, sha256 in the summary). Negative
  control (`prior/dominance_control.py`): requiring a dominator with strictly more a2 leaves 766 monomials undominated
  at (3, 5), so the test is not vacuous. Result: item 1 and item 2. Evidence: exact (rational arithmetic in qexp; relative to qexp, fact 8da8c3b8);
  the lemma is an argument; second engine not run (e50 could repeat the count at one point).
- Test 2 (size of the pointwise certificate): `prior/face_unit.py 65521 1` (msolve, 0.0 s, F4 degrees <= 7) and
  `prior/certificate.py 65521 1 600` (Singular lift: no answer in 600 s). Log `prior/certificate_runs.txt`. CLAIM.

## Required reading (for any later attempt at the edge)

`swarm/M75/result.md` Sec. 2 and `REVIEW.md` verdicts 8-11; K78, K53, K47, K54 in full; `swarm/M46/theorem.md`
Sec. 2; `swarm/X41/structural_analysis.md` Sec. 7, `guard_escape.md`; facts a43ac028, 3806c377, fc3ae9bc, 97c10cc1,
6394de0d; this file and `prior/`.

## Recommendation

**Do not launch M78.** The question as posed is answered by the first test, and the answer is that it was mis-posed:
with or without the quadratic terms, the generator-level leading systems along L are the face leading systems
(Lemma D), so they cannot decide escape on any cone where M75's face systems have solutions, the constructed family's
cone and the conic U24 included. "Making leading order necessary" is not the issue (off the failure curves it is
necessary already, item 1 (b)); making it sufficient needs ideal-level information over Q(r, z), which is
X41/M75-scale elimination with s0 and N added, for a statement about the edge s0 = 0 only, against independent
evidence (item 4) that there is no escape at all. No brief is written.

What to keep (for the orchestrator; a referee of checks without a lane can grade it): Lemma D and its consequences
as a rewrite of K78 ("weight-cone leading systems decide nothing, with or without the quadratic terms; face leading
systems in raw coordinates are necessary conditions off explicit curves; N reaches leading order only on curves where
a linear coefficient vanishes, among them g0 = 4h0"); I52's state "answered at generator level (negative), ideal-level
version set aside". If the edge ever matters (a compactness argument for (i) over D_ell, I45), two smaller questions
are better posed than I52: (1) domination for X41's reduced rows (one hour: reduce the full system at numeric
(h0, g0) with s0 symbolic, rerun `dominance.py`'s test), which would turn M75's 156 `[1]` classes into exclusions on
their rays; (2) the corner g0 = 4h0, s0 = 0, a two-scale problem in (g0 - 4h0, s0) best posed in the near-axis
variable v = g0 - 4h0 + 4s0.
