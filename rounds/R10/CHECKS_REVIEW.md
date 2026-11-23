Last updated 2026-11-23 08:59 by the referee of checks without a lane (Claude Opus 5.5)

# Round 10: referee of four checks that launched no lane (M74, M77's census, M78, the panel filter's Hensel checks)

`rules/ORCH.md` ("A lane's life", step 2): findings of prior-art checks without a lane enter the graph or the knowledge
base only after a short referee. Read: `swarm/M74/PRIOR_ART.md`, `swarm/M77/PRIOR_ART.md`, `swarm/M78/PRIOR_ART.md`,
`rounds/R10/panel/SHORTLIST.md` Sec. 2, their scripts and logs, IDEAS I42, I44, I48, I52, U19; the facts they touch.
All reruns on cores 12-15 under `ulimit -v` 1-3 GB, from the repository root or a scratch copy; the referee's scripts
and logs are in `swarm/M74/review/`, `swarm/M77/review/`, `swarm/M78/review/`. M77's plane job (M77/Q2PLANE) was not
waited for.

| check | rerun (command, time) | result |
|---|---|---|
| M74 | `odd10_staircase.py 67108859 slice 1234567 7654321 3141592` (47 s), the same at (23, 26, 11) mod 43 and (1, 3, 39) mod 53; `odd10_point.py 67108859 1234567 7654321 3141592 3` (42 s); `odd10_ET.py 43 23 26 11 23 7`, `odd10_ET.py 53 1 3 39 49 4` (62 s each, scratch copy); `odd10_staircase.py 67108859 sym --maxterms 3000000` (about 10 min; died writing its pickle, /tmp quota) | identical logs up to timings; the symbolic one through the core and its supports (`swarm/M74/review/ref_reruns.txt`) |
| M77 | `q2build.py 10` (33 s, same sha256); `q2census.py TABLE 101 plane` (125 s); X41's `second.py` at a new sheet over (7, -13) mod 65521 (47 s); `q2ms.py` at (3, 5) and (7, -13) mod 65521 (26 s each); `fgsing.py 65521 chart` (20 s); `review/ref_a7col.py` | identical; cross-check agrees; [1] at the new point |
| M78 | `dominance.py 11 3 5 lp` (10 s); `dominance_sym.py 11` (183 s, 1.35 GB, complete); referee's own `review/ref_mydom.py` at (7/3, -5), (4, 1), (1, 4) (10 s each) | identical; the stored curve list was truncated (Errors 1) |
| panel | `hensel_triple.py` at all ten logged hits (2-3 s each) | ten identical logs |

## Verdicts

1. **M74: shape and staircase of the odd stage-10 block** (`swarm/M74/PRIOR_ART.md` items 1, 3; `prior/`). In M40's
   engine at LTOP = 10 the odd rows of stages 4-10 are 44 rows on the 37 odd coordinates of levels 3-9 plus Pp, q11;
   generic ranks C10 = 33, M10 = 35 (overdetermined by nine, Pi10 = 0); M70's staircase plus seven monomial pivots
   (integers times h^a s^b) leaves a 15 x 6 core on (o3_0, o3_2, o3_3, o4_2 | Pp, q11), every row of which sees all six
   columns. **CLAIM (exact mod p, one engine; reproduced)**: the three slice staircases rerun to identical logs, the
   symbolic one identical through the 29 pivots, the 15 core rows and their supports (its last block, constant
   combinations of the core rows, was lost to a full /tmp; verdict 2 covers that question). The count "overdetermined by
   nine" is M66's nine odd functionals (eed8cb38) seen in M40's coordinates; the identification is a reading, not
   checked row by row. Next grade: a second engine (JetSys) on the stage-10 odd rows at one slice, or the staircase over
   Z.

2. **M74: no jet-independent row in (dP, du11); I42's alternative (b) refuted** (item 2; `prior/odd10_point.py`). At
   three points y* of the coordinate space over the slice (1234567, 7654321, 3141592) mod 67108859 the unreduced 44 x 39
   matrix of a fresh build has rank C10 = 33, rank M10 = 34 and Pi10(y*) = span(v(y*)). Rerun: identical. The referee
   adds the step that makes this decisive for every identity, not only for "Pi10 in {a + b = 0}": the three vectors
   v(y*) are pairwise independent mod p (determinants 49347222, 30470376, 48232013). A combination lambda of the rows
   (coefficients polynomial in the jet coordinates, constants included) with lambda C10 = 0 whose (Pp, q11) part (alpha,
   beta) = lambda (c_P, c_u) depends on (h, g, s) alone gives Pi10(y) in ker(alpha, beta) at every point y over the
   slice, so (alpha, beta) is orthogonal to three independent vectors: (alpha, beta) = 0. An identity over Q(h, g, s)
   would specialise to this slice (random; denominators nonzero there). **CLAIM (exact mod p, one engine; reproduced and
   strengthened)**: no jet-independent row in (dP, du11) exists, so no identity of M70's rank C <= 26 type gives (i) at
   stage 11; I42's kill criterion is met. The question is answered; no lane needed. (Combinations whose (Pp, q11) part
   depends on the jet are not excluded, and could not give an identity of the kind I42 asked for.)

3. **M74: Pi10 in Pi9 and the E_T jets** (item 4; `prior/odd10_ET.py`). (a) Pi10(y) lies in Pi9 of the truncation:
   the stage <= 9 rows equal Model(p, 9)'s and do not see the level-9 odd columns (shape, checked in the build), so a
   kernel vector of M10 restricts to one of M9; correct. (b) At the two E_T jets of 29d8475f the six stage-8/9 core rows
   fix w, the nine stage-10 core rows are affine in the twelve free coordinates (random check), only e7_4 and e8_6
   enter, and the 9 x 2 system has rank 2, augmented rank 3: no free value puts v in Pi10. Rerun: identical at both
   jets. **CLAIM (exact mod p, one engine; reproduced)**. Readings: "seven conditions on the curve E_T" and "about 12
   conditions on a curve" are heuristic counts; "Theorem 2 one stage up" (a stage-10 jet that extends to stage 11 has v
   in Pi10, from c437be02) is plausible but unrefereed in this form, and the statement that the stage-11 support of (i)
   lies over E_T rests on it.

4. **M77: the census of the stage-10 second-order class** (`swarm/M77/PRIOR_ART.md` item 1; `prior/q2census.py`).
   At every guarded (h0, g0) in F_p^2, p = 101, 103, 107, 109, 113, 127, and every F_p-rational sheet of X41's nine
   (68214 sheets, 668 branch points), the class of Q(v, v) modulo [J10 | D_a J10 v | D_hg J10 v] is nonzero (also with
   (h0, g0) fixed), the kernel is one-dimensional with v_s0 != 0, and rank D R = 5 at every sheet. **CLAIM (census,
   one engine: qexp; reproduced)**: p = 101 rerun to an identical log; the 2-jet table regenerates with the recorded
   sha256; at a new sheet over (7, -13) mod 65521 X41's own `second.py` (another code path from qexp to the ranks)
   gives the census ranks 18/19, 23/24, 23/24. The reading "the zero set of the class contains no curve" is CLAIM at
   census level, with K20/K54's blind spots: a curve over special images (the six excluded lines: item 5 has 40 points
   each), and a curve whose components are defined over a number field that Frobenius fixes at none of six primes.

5. **M77: points, smoothness, special lines, full = constructed** (items 3-6). The full-fibre system (`prior/q2ms.py`:
   J v = 0, J w + sum beta_m d_m J v + Q(v, v) = 0, v_s0 = 1, w_s0 = 0, a7 fixed) is [1] at (3, 5), (1, -6), (1, 2),
   (2, -16) mod 65521, (1, 6) mod 65519 and mod 101; the referee reran (3, 5) (same input hash, [1]) and added (7, -13)
   mod 65521 ([1]); the control without Q(v, v) is not unit. The system omits beta_a7, the census includes D_a7 J v:
   harmless, D_a7 J v adds no rank at two sheets checked (`review/ref_a7col.py`), as the product coordinate predicts.
   {F = G = 0} has no singular point over the guards (msolve [1] at 65521, 65519; 65521 rerun). Special lines (40
   points each) and full = constructed at all 9500 guarded points mod 101: not rerun. **CLAIM (mod p, pointwise or
   census)**. Each [1] decides its point over F_p-bar, every sheet included, not the plane.

6. **M77: readings** (item 2, "Reading"). (a) "The class is not a multiple of one scalar function": **overstated**
   (Errors 4); the component data show only that no F_p-sheet has all components zero, which is item 1 again. "Z empty
   or finite": heuristic. (b) The consequence "if Z is empty on the chart (and full = constructed, smoothness,
   b1f6d4ba), the stage-10 germ is symmetric at every finite symmetric stage-10 jet over the chart, hence the stage-11
   local statement at every finite point of L over the chart, Gamma11's non-constructed points included, and M75's
   a7-lowest regime closed there": **accepted in outline (argument)**: off Sigma10 the v_s0 = 0 half and IFT give it,
   on Sigma10 X41's local lemma (ACCEPTED) with its three hypotheses; every hypothesis is at present CLAIM.

7. **M78: Lemma D** (`swarm/M78/PRIOR_ART.md` item 1). Statement: for qexp's raw conditions of nominal stage <= 11
   with h0, g0, s0 symbolic, every monomial a^A x^B of normal degree k >= 2 has an exact dominator a^A x_j (same
   condition, same background monomial, x_j | x^B, nonzero coefficient polynomial); then along every Puiseux arc with
   s0 != 0, s0 -> 0, all other normals x' -> 0, any backgrounds, and (h0, g0) -> (h0*, g0*) off the failure set Z_D,
   no term of s0 N reaches the order of the face row f. The computation: all 116358 nonlinear monomials of the 87
   conditions have an exact dominator (rerun, complete, 183 s); at (3, 5) 116339 of 85 (rerun); the referee's own code
   finds none undominated at (7/3, -5) and (4, 1) and eight at (1, 4) on g0 = 4h0 (M78's positive control). The
   argument, checked line by line: with s0 ~ lambda^(-sigma), xi_j ~ lambda^(w_j), sigma > 0, w_j < sigma, the
   monomial a^A s0^b x'^B' becomes a^A s0^(k-1) xi^B' in G; against a dominator a^A xi_j its weight is lower by
   (k-1) sigma - sum over B' - e_j of w_t > 0, against a^A (b >= 1) by (k-1) sigma - sum over B' of w_t > 0; the
   background weights cancel; the dominator's coefficient has a nonzero limit, so its order is its weight, and the
   moving (h0, g0) only lowers the order of the nonlinear term. So no nonlinear term reaches the top order of f_i, and
   the leading form of G_i is that of f_i (also when coefficients of f_i vanish at the limit, since only orders are
   compared); a coordinate identically zero on the arc removes the monomial with its dominator. **ACCEPTED (proved;
   the domination computation exact over Q, relative to qexp)**.

8. **M78: the failure set** (item 2; `prior/dominance_sym_summary.txt`). Z_D (g0 != 0) lies in the union of the
   irreducible factors of the dominator gcds and of finitely many points where coprime dominator coefficients vanish
   together (not listed). The complete list has **2964 curves besides g0 = 0** (1233 of them met by one monomial), not
   "about 2920" (Errors 1); the special loci agree with M78: g0 = 2h0 (13 monomials), h0 = 0 (9), g0 = 4h0 (8),
   g0 = 8h0 (7), g0 = 6h0 (4), g0 = 3h0 and g0 = -8h0 (2), g0 = -6h0 (1); not failure curves: U24's conic,
   g0 = -16h0. A listed curve may over-count (the monomial's own coefficient is not checked). **exact, ACCEPTED (as a
   containing list)**: `swarm/M78/review/ref_reruns.txt`.

9. **M78: consequences and the rest** (item 1 (a)-(c), items 3-4). (a) In raw coordinates the generator-level leading
   systems with N are the face leading systems at every admissible weight off Z_D: **ACCEPTED** (corollary of 7). Its
   application to M75's classes, "the cone (1,0,1,1,0) and the conic U24 have the solutions M75 found", is **not
   shown** (Errors 2): those are classes of X41's reduced face system in (S, R2, R3, A, B), not of the raw rows. (b) Off
   Z_D a raw face cone whose leading system has no torus zero excludes arcs of that weight: **ACCEPTED** (the standard
   initial-form necessity, valid because of 7); M75's 156 `[1]` classes transfer only with domination for the reduced
   full rows (not done; M78 says so). (c) "Generator-level leading orders cannot separate N from a small perturbation":
   heuristic, sound as a remark. Item 3 (pointwise face certificate, F4 degree <= 7; Singular lift unfinished): CLAIM,
   not rerun. Item 4 (no escape expected, from M41's census and X38's plane): heuristic, labelled so. I52's method
   (leading systems with the quadratic terms) is void: it returns the raw face scan.

10. **Panel filter: Hensel lifts of the census triple hits** (`rounds/R10/panel/SHORTLIST.md` Sec. 2;
    `work_filter/hensel_triple.py`). At all ten hits (6 tripA, 4 tripB, p = 37-113) the 8 x 8 Jacobian of the square
    system (stage-9 core + three stage-10 rows) in (x, h, g, s) has rank 8 mod p, Newton lifts the zero to Z/p^24 (F = 0
    mod p^24 asserted), and the valuations of the plane forms at the lift are as logged; the coefficients are integers
    (asserted in `m46lib.load_core`), msolve's zero mod p is verified by F(z) = 0. Rerun: ten identical logs. **ACCEPTED
    (exact mod p^24, per point, relative to CORE10)**.

11. **Panel filter: readings** (U19). A simple zero has exactly one p-adic lift, so a characteristic-0 zero on a plane
    reducing to the hit would give a lift with valuation >= 24 of the plane form: the plane memberships of tripB
    (21, 47, 25), (11, 17, 15) (2h + s), (25, 19, 25) (h = s), (12, 2, 2) (g = s), and of tripA (24, 64, 73) mod 103 on
    5h + 4s = 0 (not mentioned in the shortlist), are reductions mod p only; "small orbits on rational drop planes"
    explains none of the ten. The double point at (45, 52, 8) mod 107: the stage-9 x-Jacobian determinant has valuation
    exactly 1 at the lift, so the triple point is not a multiple point of the stage-9 fibre in characteristic 0 (a mod-p
    accident). "U19's evidence shrinks to the five tripA hits in the non-planar part of D": a fair reading. **ACCEPTED**
    (readings of 10; one prime per point, so for U19 still census-level).

## Errors and overstatements

1. `swarm/M78/PRIOR_ART.md` item 2, `prior/dominance_sym_summary.txt`, IDEAS I52: "about 2920 curves": the stored log
   was cut by the abort (its tail of one-monomial curves lost; the summary file says it may be). Complete: 2964
   irreducible curves besides g0 = 0, all 2920 stored factor lines (g0 included) among them; plus a finite, unlisted
   set of points (I52's "off about 2920 explicit curves" omits it).
2. `swarm/M78/PRIOR_ART.md` item 1 (a) and IDEAS I52 ("the cone (1,0,1,1,0) and U24's conic included"): Lemma D holds
   in qexp's raw coordinates; M75's cone (1,0,1,1,0) and the conic classes belong to X41's reduced face system, whose
   rows are combinations (affine pivots valid for the face system) of the raw ones. Correct statement: in raw
   coordinates the leading systems with N equal the face leading systems at every weight; for the reduced classes
   neither the equality with N nor the transfer of their solutions or `[1]`s is shown.
3. `swarm/M78/PRIOR_ART.md` "Recommendation", the proposed K78 headline "decide nothing, with or without the quadratic
   terms": true for cones whose face leading system has torus zeros; a raw face cone without torus zeros decides (an
   exclusion off Z_D). K78 now says both.
4. `swarm/M77/PRIOR_ART.md` item 2: "the class is not a multiple of one scalar function (no curve common to its
   components)": components of a scalar times a nowhere-zero vector function also vanish on separate curves in a fixed
   frame, so the frame data cannot exclude that; what they show is no common zero at an F_p-sheet (item 1).
5. `rounds/R10/panel/SHORTLIST.md` Sec. 2 omits that tripA (24, 64, 73) mod 103 lies on 5h + 4s = 0 and lifts off it
   (valuation 1); no change to the reading.

## Graph changes

- New [[049269e1|Odd stage-10 block of M40's model (M74)]] (side result, Q2 invariant jets, open; CLAIM, verdicts 1-3).
- New [[bb4140b9|The stage-10 second-order class has no zero on the normalized resonances (M77)]] (finite statement,
  Q2 symmetric family, open; CLAIM census and points, verdicts 4-5); the home for M77/Q2PLANE's answer.
- New [[edcba67e|Exact-background domination along L at stage 11 (M78 Lemma D)]] (lemma, Q2 symmetric family,
  proved; verdicts 7-8).
- [[90646929|Generic normalized stage-10 resonances: nine reduced points (X41)]]: body note "not computed" replaced by
  a pointer to bb4140b9.
- `layout.toml`: the three new ids in their groups. `swarm/sw facts check`: passes.
- Panel filter (verdicts 10-11): no fact (U19 is a ledger entry; no fact covers the triple hits).

## Knowledge changes

- K78 (`knowledge/methods.md`) rewritten with Lemma D (verdicts 7-9, Errors 2-3), and its index line.
- K71 (`knowledge/mathematics.md`): a fifth failed way, the odd stage-10 block (verdicts 1-3), and its index line.
- `knowledge/attempts.md`, (AX)(i): lines M74, M77 (prior-art check), M78; `knowledge/review_log.md`: a section.

## Ideas and unexplained observations

`rounds/R10/IDEAS.md` states set: I42 (did not work, refereed), I44 (add-on kept, pointer), I48 (census refereed;
waits for M77/Q2PLANE), I52 (answered negatively at generator level, refereed, with the corrections above), U19 (panel
filter's reading refereed; unexplained). Nothing new raised beyond Errors 5.

## Open ends

- M77/Q2PLANE (`rounds/R10/JOBS.md`): its answer goes to bb4140b9 after a cluster-result check (input hash in
  `swarm/M77/PRIOR_ART.md` item 4).
- M78's two smaller questions, if the edge s0 = 0 ever matters (I45): domination for X41's reduced full rows (about
  1 h; it would turn M75's `[1]` classes into exclusions on their rays and settle Errors 2), and the corner g0 = 4h0.
- M74: the 9 x 2 odd system as a per-point add-on in any plane section of E_T (I44); a second engine for the stage-10
  odd rows if 049269e1 is ever used as more than a route closure.
