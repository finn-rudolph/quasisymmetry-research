Last updated 2026-11-22 02:46 by the referee of M66 (Claude Opus 5.5)

# Round 9: ideas and unexplained regularities

Format and policy: `rounds/template/IDEAS.md`, `rules/ORCH.md` ("A round's life"). Carried over from round 8, which
had no IDEAS.md: ideas it raised and did not follow up, and observations it could not explain (collected 20 Nov from
`rounds/R8/panel/`, the round-8 REVIEWs and `rounds/R8/RESULTS.md`). Explanation lanes planned for later:
`rounds/R10/IDEAS.md`.

## Ideas

### I1. Differentiate along the symmetry line before expanding stage 10 (source: `rounds/R8/panel/answer_astra.md` Sec. 4)

- Idea: carry first-order Taylor coefficients along the symmetry line through the stage-9 line calculation, so that
  the stage-10 obstruction appears in a smaller form than the full stage-10 expansion (M18 identifies Phi_6 as the
  stage-10 extension obstruction).
- First test: about 40 minutes, written in the panel answer (one coefficient through the stage-9 line calculation,
  compared entry by entry with the Cartesian `phi_coeffs` on a stored invariant jet).
- State: tried by X39: partly. Four of M63's five stage-10 functionals are d_x-derivatives of the stage-9 ones (all
  five on (5h+4s)(g-4h+4s) = 0); at every stage d_x loses at most one functional, d_zz and d_yz none
  ([[7ba570a5|Line and axis lifts of the frozen obstruction tower (X39)]]). No smaller form of stage 10, no decision.
  Details: `swarm/X39/structure.md` Sec. 3-6, `swarm/X39/REVIEW.md` verdicts 1-4, 10.

### I2. Stage-10 obstructions in the finite stage-9 algebra (source: `rounds/R8/panel/answer_astra.md` Sec. 3)

- Idea: on a fibre, the stage-9 variety is finite (536 points for (i), 338 for (ii-a)); reduce the stage-10
  polynomials in the quotient algebra one at a time, record the surviving dimension, and lift a short successful
  subset to an exact identity over Q.
- First test: about 45 minutes, written in the panel answer (M31's stage-pure reduction mod 65521 at (3, 5, 7) for (i)
  and at (1, 6) for (ii-a), Singular `kbase` and `reduce`).
- State: partly explored (M51's rank modulo I_9: 7 of 14 stage-10 polynomials in I_9 at random points, the rest of
  rank 5; M52's radical membership over the stage-9 variety). M63 named the five functions on the stage-9 variety
  ([[f306189d|Stage-10 obstruction at invariant crossing jets: five functionals (M63)]]); the lift to an identity, the
  panel's deliverable, was not attempted.

### I3. Tangent cone along the symmetric family (source: `rounds/R8/panel/answer_opus.md` Sec. 5)

- Idea: Lemma F at j = 0, 1 with level 5 along the symmetric family, i.e. study the stage-10 conditions to first
  order at the symmetric jets instead of globally.
- First test: none written down beyond the panel answer.
- State: open. It was M42's optional item (B); not done (`swarm/M42/REVIEW.md` verdict 11). X39's side question, not
  reached (`swarm/X39/result.md`, "Remaining work").

### I4. Generic fibre plus finitely many special lines for (AX)(i) (source: `swarm/M60/REVIEW.md`; `rounds/R8/RESULTS.md` Sec. 6)

- Idea: decide (AX)(i) over the generic point of a plane (a certificate over the function field) and then the
  finitely many special lines where it can fail; the in-plane generic line is `[1]` in 9 s in a weighted order (M60).
- First test: the size of the certificate on one weighted line (K65 measurement).
- State: tried by X38: partly worked. Not over the function field but by its mod-p form: line certificates on about
  1420 vertical lines per column order interpolated to the plane, a finite residual on a conic closed by F4; the plane
  h0 = 3 is decided at stage 11 mod two 31-bit primes (CLAIM, ~100 core-h); stage 10, other planes, Q open.
  `swarm/X38/result.md`, `swarm/X38/REVIEW.md` verdicts 4-11; I25.

### I5. A stage-9 criterion with an explicit, small failure set (source: `swarm/M51/REVIEW.md`; `rounds/R8/RESULTS.md` Sec. 6)

- Idea: a criterion decidable at stage 9 that implies (i) and fails only on an explicit set, which is then closed at
  stage 10. M40's (R_A) is a candidate; it failed once, at (1, 3, 39) mod 53.
- First test: none written down.
- State: open. M63: stage 10 itself is five explicit functions on the stage-9 cover, equivalent to stage 10 for
  h g s != 0 (failure set empty), but as hard to decide (none is a unit; K71). A smaller criterion was not found.
  M64's count (heuristic): a criterion from k of the five functions fails on a set of expected dimension 3 - k of the
  cover, so a finite failure set needs k >= 3, an empty one k >= 4; cheaper necessary conditions exist only on the
  strata h0 = 0 (stage 7) and s0 = 0 (stage 8) (`swarm/M64/REVIEW.md` verdicts 6, 11, 12). M65: over R the count is
  seen at k = 1, 2, 3: (R_A) fails on a real curve in D_ell, and the triples (core[8], core[6], core[5]),
  (core[8], core[17], core[6]) have certified real isolated zeros there ([[d3459ac5|Real common zeros of three
  stage-10 rows in D_ell (M65)]], [[45dd7b17|(R_A) over R]]; `swarm/M65/REVIEW.md` verdicts 2, 4).

### I6. M60's structural reduction (R1)-(R3) of the Q != 0 part of (AX)(i) (source: `swarm/M60/MISSION.md`, `result.md`)

- Idea: reduce the chart Q != 0 of CORE10 by structure (M60's brief, steps R1-R3) instead of by F4.
- First test: none; the prior-art check found no concrete mechanism for (R1), (R3) (`swarm/M60/PRIOR_ART.md`).
- State: open; M60 ended without reaching it.

### I11. Chart AN of (ii-a) over the function field F_p(h0, g0) (source: `swarm/M52/result.md` Sec. 8, N1; `swarm/M52/REVIEW.md`)

- Idea: over the generic point of the (h0, g0)-plane, M52's chart AN is 0-dimensional (the stage-9 variety V9 has 338
  points). Reconstruct V9's rational univariate representation (separating form w = 3a2 + 5a3 + 7nr2 + 11nr3, as
  `swarm/M52/engine.py` computes it at points) from point evaluations, reduce the informative stage-10 rows modulo it,
  and show they have no common zero on V9; the exceptional parameters then lie on explicit curves (denominators,
  discriminant, a resultant), each a one-parameter problem (chart AN on a line: 10-13 min on the cluster). I2 and I4
  applied to (ii-a). The referee expects a large degree D in (h0, g0): chart B's special curve alone has degree >= 1124.
- First test: on one random line (h0, g0) = (a + bt, c + dt) mod 65521, the number of evaluations until rational
  reconstruction in t of the minimal polynomial of w stabilises (its t-degree); each evaluation is a stage-9 RUR at a
  point (tens of seconds). Hundreds: worth a lane; tens of thousands: dead (the plane needs about D^2). K62, K67.
- State: open.

### I12. Weighted F4 on (ii-a)'s chart AN (source: `swarm/M52/result.md` Sec. 8, N2)

- Idea: the Kummer-substituted weighted order (K70) decided (AX)(i) lines in seconds where DRL died; it was never tried
  on (ii-a). M52's chart AN on h0 = 1 needed 8.6 GB and 629 s on 32 cores in DRL.
- First test: chart AN on h0 = 1 in a weighted order locally in 3 GB (`swarm/M60/wsearch60.py` for the weights). If
  it fits, at most one plane job as a measurement (K63). K70's prior is against planes ("lines cheap, planes not").
- State: open.

### I13. X37's first chart on more lines at stage 10, with time (source: `swarm/M52/REVIEW.md` verdict 13)

- Idea: X37's first chart (r2 != 0; M31's exporter) gave "no answer" on 8h0 + g0 = 0 at stage 10 after its 180 s cap,
  but decides that line in 662-771 s / 3.2 GB on two threads. Its other stage-10 no-answers (g0 = 6; the h0 = 0
  probe, 480 s) may also be time caps. A line decided in this chart is a second-exporter leg for the first target of
  (ii-a), and g0 = 6 in chart AN is still open (M52 Open ends 4).
- First test: `swarm/X37/generate.py --line g6 --level 10 --form chart`, then msolve `-t 2 -g 2 -l 44 -m 300` for 20
  min under 6 GB (with `OMP_NUM_THREADS` set, K31).
- State: open.

### I14. Harmonised exact identity for the (AX0) pipelines (source: `swarm/M62/result.md` Sec. 11; `swarm/M62/REVIEW.md`)

- Idea: give M35's adapted-variable engine the pivot choices (labels) of X29's exporter with M34's driver (or the
  reverse) and compare the two (AX0) exports polynomial by polynomial, as M62 did for qexp and e50; that would make
  the exporter link of every exact (AX0) result exact ([[dbdb7d35|X29's exporter with M34's driver]] is cross-checked
  only on slices mod p).
- First test: about an hour: do both pipelines expose their pivot rows, and do their raw rows carry comparable
  labels? Then one (AX0)(ii) export at a rational h, with `swarm/M62/chk_sing.py a1`-style checking.
- State: open.

### I15. Axis-derivative tower of the essential conditions (source: `swarm/M63/result.md` Sec. 10, I-a)

- Idea: the five stage-10 functions read as axis derivatives of one essential z-free condition per stage 5-9
  (a(l) := [x] C_1(l) gives the stage-6, 8, 10 functions a^(1)(0), a^(3)(0), a^(5)(0)). If the essential conditions
  close up as an ODE system along the axis in finitely many functions, (i) becomes a statement about that system; if
  not, that is why each stage adds new functions.
- First test: identify a(l) with M37's Lemma H / Lemma C quantities at low order (is C_1 = 0 the axis lemma?).
- State: tried by X39: did not work as posed (no invariant obstruction at stages 6-8: a'(0), a'''(0) are absorbed;
  C_1 = 0 is no condition; `swarm/X39/PRIOR_ART.md`). The obstructions close only in a frozen sense: finitely
  generated over mixed constant-coefficient operators off h = s, not on h = s ([[97381efd|Finite generation of the
  frozen obstruction tower, and its failure on h = s (X39)]]); nonlinear closure only abstractly on M25's regular
  chart; nothing decides (i). Details: `swarm/X39/result.md`, `swarm/X39/REVIEW.md` verdicts 5-10.

### I16. The obstruction count at general (non-invariant) axis jets (source: `swarm/M63/result.md` Sec. 10, I-b)

- Idea: the same bookkeeping predicts, at general axis-type stage-9 jets, 21 rows with z, 9 fibre directions of rank 7
  and a stage-10 cokernel of 14 (5 invariant + 9 odd), and 8 new functions at stage 9. A confirmed count would carry
  the structure to (AXG_10) / (A*_10) and to the pressure statements at stage 11.
- First test: drop the parity restriction in `swarm/M63/review/ref_engine.py` (exact, seconds) and compute the rank
  of the 9 fibre directions on the 21 z-rows; compare with M36's general jets or the odd rows of M40's engine.
- State: tried by M66: worked for the structure, no decision. The count holds (9 fibre directions, rank 7, cokernel
  3, 8, 14, 21 at stages 8-11; 5 + 9 at invariant jets), and the obstruction is named: the invariant one with complex
  constants (pivots W0, strain sigma, Hess_perp chi eta, sigma eta; 14 functionals at stage 10), stage L+1 is the
  xi-prolongation of stage L at every axis-type jet ([[c437be02|General re-centring identity at axis-type jets (M66)]],
  [[eed8cb38|Stage-10 obstruction at general axis-type jets: nine directions, complex pivots, 14 functionals
  (M66)]]). On Y' only pointwise: [[cdb49a21|The 6-jets of M36's certified real stage-9 jets do not extend to stage 10
  (M66)]]. The premise "(AXG_10) carries the structure to Theorem G" was mis-posed: Theorem G needs (AXG'_10), which
  has no invariant jet (K5). Details: `swarm/M66/result.md`, `swarm/M66/REVIEW.md` verdicts 1-6, 12.

### I17. (ii-a) without the row c17 and without nr2-pivots (source: `swarm/M63/result.md` Sec. 7, 10, I-c)

- Idea: at s0 = 0 the five coefficient functionals [x z^5], [x y z^4], [x^3 z^3], [x y^2 z^3],
  [x^3 y z^2] + [x y^3 z^2] of Phi_6 are necessary at every jet (exact, [[f306189d|Stage-10 obstruction at invariant
  crossing jets: five functionals (M63)]]); export V9 plus these five from M40's model as a necessary subsystem of
  the first target that needs neither M52's row c17 (N17) nor nr2-dependent pivots.
- First test: the F4 cost on one of M52's lines (h0 = 1) against chart AN (629-796 s, 8.6 GB on the cluster), locally
  in 3 GB.
- State: open.

### I18. The (transversal degree, z-exponent) bigrading as elimination weights (source: `swarm/M63/result.md` Sec. 10, I-d)

- Idea: CORE10's rows core[8], core[5], core[9], core[6], core[17] have z-exponents 5, 4, 3, 2, 1 and degrees 7-11;
  the bigrading is a candidate for the Kummer weights of K70 on CORE10.
- First test: weights from the bigrading on one (AX)(i) line, against M60's weights (K70).
- State: open.

### I19. U3 test: CORE10's pivots against the jet-side leading coefficients (source: `swarm/M63/result.md` Sec. 10, I-e)

- Idea: check that CORE10's 18 pivot monomials are products of the leading coefficients s, g, h, h s of the fibre
  directions at stages 5-10 (ledger U3).
- First test: the stage-L columns at L = 5..10 with `swarm/M63/review/ref_stages.py` (seconds), against
  `rounds/R8/cluster_out/M43_CORE10/` pivots.
- State: tried by M64: worked, in the exponent-and-row form (as posed, "products of s, g, h, hs", it is vacuous for
  monomials): every CORE10 pivot is a single 2-jet block entry times earlier pivots over stripped guards
  ([[cf78fbd6|Source of CORE10's monomial pivots (M64)]]); `swarm/M64/REVIEW.md` verdict 4.

### I20. Transport of the obstruction on the actual stage-9 cover (source: `swarm/X39/result.md`, "Remaining work"; `swarm/X39/REVIEW.md`)

- Idea: X39's moving chart off a = 0 (H(a) = H0 + u(a) ell, one affine scalar ell b_P) was built on arbitrary
  compatible 4-jets, where the image jumps at a = 0 (U11). Keep the lower nonlinear equations (stage-9 jets on M25's
  regular chart approaching a = 0) and the affine source, and ask whether the jump survives there; a transport that
  stays regular through a = 0 on the cover would be a new route to (i).
- First test: none known (X39 found none; a real stage-9 family through the crossing is not at hand).
- State: tried by X40: did not work as a route to (i), partly as explanation: at a smooth crossing fibre every sheet
  is a bounded limit of regular stage-9 jets (proved), so closure excludes nothing; the jump persists on an actual
  stage-9 arc with Smith torsion, the affine source is nonzero in the common quotient, F5 is no single residue, and
  the contact derivative restates the five functions (CLAIM, one arc mod 65521). Next: I26, I27. Details
  `swarm/X40/result.md`, `swarm/X40/REVIEW.md` (verdicts 1-7, 11).

### I21. The potential E as an exporter (source: `swarm/M64/result.md` Sec. 9, J4; `swarm/M64/REVIEW.md`)

- Idea: export stage L as one unknown polynomial E (Delta E = d_z Phi, the rows are W0 d_z E and 2 W0 d_y E;
  [[892a2711|Dictionary between M31's line rows and the jet-side fibre columns, stages 5-11 (M64)]]): the factor-2
  redundancy of the raw rows and the c-jet elimination disappear by construction.
- First test: build the stage-9 system of (AX)(i) this way and compare its size and terms with qexp's (hours).
- State: open.

### I22. Two charts instead of the guard line 8h0 + g0 = 0 for (ii-a) (source: `swarm/M64/result.md` Sec. 9, J1)

- Idea: at s0 = 0 the stage-5 row is 2(8h0 + g0) ni2 + (16h0 + g0) s1 + ...; pivot ni2 (needs 8h0 + g0 != 0) or s1
  (needs 16h0 + g0 != 0), and from stage 7 on take (ni_n, s_(n-1)) together with a monomial minor. Two cores then
  cover the plane off h0 g0 = 0 without a separate guard line (`swarm/M64/REVIEW.md` verdicts 4, 7).
- First test: `swarm/M64/strata.py`-style elimination with s1, s2 forced as the stage-5/6 pivots; compare the core
  size with M52's (minutes).
- State: open.

### I23. (AX)(i) on h0 = 0 through its low-stage functions (source: `swarm/M64/result.md` Sec. 9, J2)

- Idea: on h0 = 0 the line system has functions from stage 7 on (2 at stage 7 with 40 and 106 terms, 2 more at stage
  8; `swarm/M64/runs/strata_h0_L9.txt`); eliminate these small ones first for [[344bb284|(AX)(i) on the guard locus
  h0 = 0]], where M51's h0 = 0 core hit a degree-12 wall.
- First test: Krull dimension and degree of the stage-8 system over the (g0, s0)-plane, then lines of the plane at
  stage 10 with the stage-7/8 functions first.
- State: open.

### I24. A census of triples and quadruples of the five stage-10 functions (source: `swarm/M64/result.md` Sec. 9, J5)

- Idea: by M64's count, triples of the five functions should have common zeros on the stage-9 cover only over
  isolated parameter points and quadruples none; a quadruple empty at every F_p-point would give (i) without the
  jet-dependent fifth functional.
- First test: an exhaustive census over F_p^3 (half by the sign symmetry) at two or three small primes: msolve on
  CORE10's core[0..4] + core[5], core[8] (pair: about p hits per prime, the positive control), + core[6] at pair hits
  (triple: O(1) hits), + core[9] at triple hits (quadruple F1..F4). Measured: 0.1 s per msolve call; about 30 min on
  four cores at p = 31 (`swarm/M65/review/ref_i24_timing.txt`). M63's random-point `e6_census.py` cannot see
  triples (isolated parameter points).
- State: tried by M67's prior-art check (census): worked as evidence. Exhaustive over F_p^3 (h g s != 0, half by K55) at
  p = 29, 31, 37, 41, 43, 47: pairs (control) 208 hits, triples 4 + 8 isolated hits, the quadruple core[5, 6, 8, 9]
  (= span F1..F4) no hit among 331 032 points: no curve, no recurring points (CLAIM; evidence that (i) holds without
  the jet-dependent F5, never a proof; 29 and 41 are bad primes of CORE10's stage-9 core). No lane: proving emptiness
  is the K63 elimination. Details `swarm/M67/PRIOR_ART.md`, `swarm/M67/prior/summary.txt`.

### I25. X38's plane route on further planes, at stage 10, or over F_p(h0) (source: `swarm/X38/REVIEW.md`, Open ends)

- Idea: the X38 pipeline (line certificates -> plane certificate -> resultants -> F4 on the residual curve) decided
  h0 = 3 at stage 11 mod p for about 100 core-h. Variants: (a) another plane, to see whether the residual is again a
  conic (U13); (b) stage 10 on h0 = 3 with CORE10's weighted support (2888 columns, d 3376 on a line: about twice the
  degrees); (c) certificates over F_p(h0) for the family of planes (special planes then finitely many); (d) a second
  exporter (e50) on the conic.
- First test: (a) on h0 = 1 or 5, degasc and degasc_r7 line certificates on one in-plane line (minutes): do their
  denominators share the two roots predicted by either extension in U13? (b) one vertical-line sample of CORE10 at
  stage 10 on h0 = 3 for the cost law; (d) e50 or CORE10 at stage 10 on the parametrised conic with heavier Kummer
  weights, one run of at most 30 min.
- State: open.

### I26. The prescribed contact derivative on the smooth stage-9 family (source: `swarm/X40/result.md` Sec. 7 item 4; `swarm/X40/REVIEW.md`)

- Idea: X40 computed the stage-10 image and the affine source along a frozen-(h, g, s) arc in two different fibre
  cuts (fixed Cartesian low 4-jet; fixed five line coordinates) but not along the re-centring direction. Identify the
  two cuts with their affine sources through M64's dictionary (with its a-derivative and the eliminated
  reconstruction terms), then impose the contact tangent D_tau f_j = f_(j+1) - (w + j) k1 f_j (h, g, s moving) on the
  smooth family of [[e6dbe69f|Bounded stage-9 continuation at smooth crossing fibres (X40)]], and read off which
  a-order carries M63's F5 (with Omega).
- First test: at X40's rational sheet ((3, 5, 7) mod 65521), finite-series blocks with `swarm/X40/arc_linear.py`
  through a^3 (lower pivots 1, 3 and output orders 1, 2 fix the precision needed), minutes.
- State: open.

### I27. Full-jet closure at singular crossing fibres (source: `swarm/X40/result.md` Sec. 7 item 5; `swarm/X40/REVIEW.md` verdict 2)

- Idea: X40's closure lemma makes every sheet of a smooth crossing fibre a bounded limit of regular stage-9 jets; only
  at singular fibres (s0 = 0 with its symmetric excess component, h0 = 0, nonreduced fibres such as the degenerate
  fibres of U8) can the closure of the regular locus (with h, g, s varying) cut out a proper subset and give a new
  necessary condition. A failed Jacobian test there is no exclusion: it needs a local deformation analysis.
- First test: the Jacobian rank of the 56 raw rows (`swarm/X40/full_jet_arc.py` adapted to the point, seconds) at a
  rational point of M52's 338 non-symmetric stage-9 jets on s0 = 0 and at a sheet of a nonreduced fibre of the M63
  census; rank 37 there means the point continues and the route is empty at it.
- State: open.

### I28. (i) on the non-rigid surface H as four collinearity conditions (source: `swarm/M65/result.md` Sec. 4.4, 7 N1; `swarm/M65/REVIEW.md` verdict 6)

- Idea: on H = {det S = 0} one combination of F1..F5 (the left null vector of the stage-9 matrix M_0) vanishes
  identically, and y extends iff the re-centring class [xi_0] is proportional to the kernel vector [n] in X_0 / X_f:
  four conditions on a surface. A plane elimination could add det S (or the bordered null-vector system) and drop one
  function; on the curve E_T only three scalar conditions are left.
- First test: check the counts (dim X_0 = 9, dim M_0(X_f) = 4) and the vanishing combination at one F_p-point of H
  with M40's engine (minutes); then compare the F4 degree of {stage 9, det S, four functions} with CORE10 on a line.
- State: open.

### I29. Certified real exclusion of stage-10 jets on compact boxes of D_ell (source: `swarm/M65/result.md` Sec. 7 N2)

- Idea: CORE10's real cover is cheap to certify on (0.2 s per 8 x 8 evaluation, Krawczyk in seconds; parametric
  Krawczyk in mpmath, `swarm/M65/review/ref_iv_transport.py`): exclude real stage-10 jets over a compact box of the
  wedge g > 0, v > 0 sheet by sheet, with parameter intervals. Evidence only: it cannot reach the boundary planes or
  infinity, and sheet completeness needs a certified real root count at the box's points.
- First test: one box of relative width 1e-3 around (1, 6, 3/5) (66 real sheets): time the parametric certificate per
  sheet and per row.
- State: open.

### I30. Isotropy audit of the general family (source: `swarm/M65/result.md` Sec. 2.2, 7 N3, N4; `swarm/M65/REVIEW.md` verdict 8)

- Idea: at invariant jets the weight-2 quantities of the normal plane have one real component, so the norm forms that
  carry K8's complex exceptions restrict to squares; in the general family ((AXG'_L), (A*_L), M36's Y') the pivots
  are genuine complex numbers (strain s1 + i s2, (s1 - P) + i (s2 - T)) whose norms are definite. Is Y' attached to an
  isotropic cone over C, and is Y'(R) only the pitchfork branch through H_R? Also (N4): on D_ell the flux form defines a
  second conformal structure on the normal plane; whether the cover or the five functions simplify in that frame.
- First test: the degeneracy loci of M36's Y' (pivots of its square matrix M(e)) listed and tested for definite forms
  (hand plus one mod-p rank computation; an hour).
- State: tried by M66: partly. The pivots of the general obstruction are W0 and the complex numbers sigma = u11 + i s2,
  eta = -P + i h and sigma eta (exact); over C the structure degenerates on the cones u11^2 + s2^2 = 0, P^2 + h^2 = 0
  (guards for exact runs), over R only on S = 0, eta = 0, W0 = 0. Y'-type branches leave the invariant family at three
  real points of H (hyperbolic and elliptic) and 2 of M36's 21 samples of Y' connect to H (numerical, float64); the
  other 15 stop at folds, so "Y'(R) is only the pitchfork branch" is undecided (I31). N4 not tried.
  `swarm/M66/result.md` Sec. 3, 5; `swarm/M66/REVIEW.md` verdicts 3, 9-11.

### I31. Y' from H, exactly: certify the pitchfork (source: `swarm/M66/result.md` Sec. 5.2-5.3, 9 J7; `swarm/M66/REVIEW.md` verdicts 9-10)

- Idea: if the real non-invariant stage-9 components are the symmetry-breaking branch of the invariant family along
  H = {det M = 0}, their germ along H is computable in the exact invariant model (the kernel field n(e) from M(e),
  then the second-order coefficients of the Lyapunov-Schmidt equation), and (AXG'_10) near H becomes a statement on H.
- First test: Krawczyk on the bordered system at one of M66's three real points of H (or M56's certified ones), then
  a Newton-Kantorovich ball for a branch jet at small t; multiprecision continuation from M36's two certified jets to
  H (float64 stalls at folds, `b4_curve.py`). Hours.
- State: open.

### I32. Certified exclusion on boxes of Y' with the odd weight (source: `swarm/M66/result.md` Sec. 4.2, 6.3, 9 J2, J5; `swarm/M66/REVIEW.md` verdicts 6, 12)

- Idea: `c2_cert10.py`'s method (rank of the fibre block on a box plus a fibre-constant coefficient of Phi_6)
  excludes stage-10 extension on boxes of real stage-9 jets; with the odd weight exp(a x~) of Theorem G* the set to
  exclude is the 2-fold {A_a = 0} of Y', a free parameter a to choose, and no invariant jet is in scope.
- First test: a box around one of M36's certified jets (parametric Krawczyk over a small range of the frozen
  coordinates, then the six z^>=4 coefficients over the box); time per box. An hour.
- State: open. Evidence only: boxes never reach the boundary or infinity, and completeness of the real components is
  open (I31).

### I33. The odd constant-coefficient towers as a filter (source: `swarm/M66/result.md` Sec. 2.5, 9 J3)

- Idea: the coefficients [z^c] Phi_c (the axis derivatives of the stage-4 condition) and the other z^>=4 coefficients
  of Phi_6 annihilate the fibre at general axis jets without any pivot: six polynomial functions of the jet that every
  non-invariant stage-10 jet satisfies (three at stage 9, one at stage 8). A cheap necessary subsystem for unreduced
  certified numerics or a filter after a solve; an F4 formulation is the analogue of I17.
- First test: evaluate them on M36's samples and on the branch jets of I31 (done for [z^6] at 25 jets, M66 Sec. 4.1);
  then one F4 run of these six with stage 9 on a 2-parameter slice meeting Y', locally first (K70).
- State: open.

## Unexplained regularities (ledger)

### U1. Stage 10 is generated by few functions over the stage-9 ideal (source: `swarm/M51/REVIEW.md` verdicts 4-5; `swarm/M52/result.md` Sec. 7 item 4, O1)

- Observation: (AX)(i), exact over Z: core[14] = (2h0 - g0) core[2]; core[0] - core[13] = -4 s0 (2nr2 - h0^2 + h0g0 +
  4h0s0) core[2]; core[18] = core[4] + 16 h0^2 g0 s0 core[3] (ACCEPTED). At random points (CLAIM): 7 of the 14 stage-10
  polynomials lie in I_9, the other 7 have rank 5 together modulo I_9 (M50 agrees: 5). (ii-a), M52's chart AN: 6 of
  its 13 stage-10 rows (c19, c20, c21, c22, c25, c26) vanish on the stage-9 variety V9 (radical membership at two
  points; c22 also at every point of g0 = 6 mod 101), and three informative rows (c6, c15, c18) with four stage-9 rows
  and c25 give a subset that is still `[1]` at points after removing any two rows (CLAIM, points). In M52's core
  c7 = c2 + 24 h0^2 g0 c0 exactly over Q (`swarm/M52/REVIEW.md` verdict 2).
- Why it matters: if the reason were known, stage 10 might be replaced by a few explicit functions on the stage-9
  variety, and (i) and the first target of (ii-a) might be decided structurally. A possible lead: K28 (a re-centred
  stage-10 jet is a tangent vector of the stage-9 variety).
- State: explained by M63 (`swarm/M63/REVIEW.md` verdicts 1-7; exact). The number of independent stage-10 functions is
  the cokernel dimension 5 of the invariant stage-10 system, at every invariant stage-9 jet with h g s != 0: the
  system is triangular in the z-exponent, and the five functionals are explicit ([[f306189d|Stage-10 obstruction at
  invariant crossing jets: five functionals (M63)]]). The k-rank of a row set depends on the generating set (CORE10's
  span and M63's F1..F5 together have dimension 6). It gives no decision (K71). Not explained: which of CORE10's 14
  rows are redundant, and the affine factors Lq, Lq' of the exact identities (`swarm/M63/PRIOR_ART.md`).

### U2. Stage 9 fails on exceptional sets (points, curves), stage 10 repairs it, again and again (source: `knowledge/` K7; `swarm/M52/result.md` O3)

- Observation: (AX)(i) at stage 9 fails at one point mod 53 ((1, 3, 39), M40 (R_A)); (ii-a) chart nr2 = 0 at stage 9
  is non-empty on a curve E_q (degree 336 on g0 = 6), empty at stage 10 (M40); (AX0)(ii) at stage 9 fails at 1554
  values of h mod 32003, holds at stage 10 for all h (M34, M55); (AX0)(i) fails at stage 9 on a curve (M48); (ii-a)
  first target in M52's chart L = 0: stage-9 jets over a curve C_B of degree >= 1124 (1124 points on g0 = 5 and on
  g0 = 6, 837 on h0 = 2 at 65521), none at stage 10 on the whole plane (two primes; `swarm/M52/REVIEW.md` verdicts
  4-6); (ii-a) first target on h0 = 0: stage 9 fails at finitely many g0 (degree 2632 over the closure, CEN3), stage
  10 holds. Off these sets the first target of (ii-a) fails at stage 9 everywhere (338 jets with nr2 != 0 over each
  point, also on the guard line 8h0 + g0 = 0), and only h0 = 0 is special. Every stage-10 statement of this kind
  decided so far holds (all CLAIM mod p).
- Why it matters: a common mechanism would explain why stage 10 is the deciding stage and might give the
  all-parameter statements without computing them.
- State: partly explained (heuristic) by M64: an expected-dimension count (independent rows = z-type rows after the
  T-D syzygy, unit pivots recounted on each stratum) says that stages 5-8 impose nothing on the low jets, stage 9 is
  square and stage 10 the first stage with excess; every stage-9 set tested has the counted dimension (K7, K9;
  `swarm/M64/REVIEW.md` verdict 11). Unexplained: the emptiness at stage 10 (K63, K71), and why the counts are square
  (U12). X39: a generator count of the obstruction tower bounds no deciding stage (t' = 1, t^N), and the frozen
  tower, finitely generated by stage 14 off h0 = s0, does not explain stage 10 (`swarm/X39/REVIEW.md` verdicts 5, 9).

### U3. Pivots are constants times products of a few fixed forms (source: `knowledge/` K42, K59; `swarm/M50/REVIEW.md`; `swarm/M52/result.md` O2)

- Observation: in the top-down eliminations every pivot is a constant times a monomial in the parameters (CORE10: 18
  pivots in h0, g0, s0; M50's independent pipeline gives exactly these once it uses qexp's c-jet pivot labels (M62),
  with its own labels two differ by powers of g0; M48: monomials in h, s, g_1), or in a few
  fixed linear forms (M52: h0, g0, 8h0 + g0). M52 found no weighted homogeneity in the (ii-a) core (exponent rank 9
  of 10). In the (ii-a) core every non-unit coefficient factor met is affine in s1: L in the a3-coefficient of row c4
  (s1-coefficient -h0 g0), N17 in the a6-coefficient of row c17 (-(4h0 + g0)), and the factor shared by c0 and c10
  (L and N17 exact over Q, `swarm/M52/REVIEW.md` verdict 2). A candidate source: X37's chart variable b1 = s1 + y2,
  with (16h + g) b1 = -g y2 at stage 5.
- Why it matters: such pivots usually come from a grading or a group action; finding it could reduce a parameter, and
  would predict the split charts (M52's L) from the jet structure.
- Candidate (M63, heuristic): in M40's jet model the pivots of the stage-10 free block are 2688 s, -336 g, 1680 h,
  2240 h s (exact, [[584ee5f0|Fibre directions are triangular in the z-exponent, stages 9-11 (M63)]]). Each is the
  leading coefficient of a constant-coefficient operator on harmonic data, built from second-jet entries (strain s,
  2h + s, g = W(0)/2, h). At s = 0 the last two pivots become h q and Omega_0, and M52's N17 satisfies
  nr2 N17 = const Omega_0 on V9 ([[c6e4bc52|CORE10's and M52's stage-10 rows as jet functionals (M63)]], CLAIM).
  Test: I19.
- State: explained for CORE10 by M64 (exact): a parameter-free dictionary between the line unknowns and M63's fibre
  directions makes each stage's block triangular with single 2-jet leading entries (s0, g0, h0, h0 s0 times powers
  of g0), and every CORE10 pivot is such an entry times earlier pivots over stripped guards ([[892a2711|Dictionary
  between M31's line rows and the jet-side fibre columns, stages 5-11 (M64)]], [[cf78fbd6|Source of CORE10's
  monomial pivots (M64)]]); the linear forms g0 + 8m(h0+s0), g0 + 8m(2h0+s0) are other entries of the same block,
  met by other pivot rows. No group action, no parameter reduction. M48's and M52's cores: readings; N17 is Omega_0
  exactly ([[c6e4bc52|CORE10's and M52's stage-10 rows as jet functionals (M63)]]). Not explained: M52's L, the
  parameter-only pivot 188 h0^2 - 1 on the (ii-b) line 16h0 + g0 = 0 (stage 7, `swarm/M64/runs/strata_iib16_L9.txt`).
  `swarm/M64/REVIEW.md` verdicts 2-4, 8, 10.

### U4. Real zeros of det S where stage 10 still excludes the jet (source: `swarm/M56/REVIEW.md`)

- Observation: det S vanishes at real invariant stage-9 jets of (i) on (h, g) = (1, 6) (two Krawczyk-certified zeros,
  about a dozen numerical crossings), yet there v is not in Pi, so M40 Theorem 2 still excludes them at stage 10.
- Why it matters: it separates transversal rigidity (false over R) from the condition (R_A) that actually holds;
  what (R_A) means geometrically is unknown.
- State: explained in part by M65: (R_A) itself fails over R on a real curve inside D_ell, at whose certified point
  stage 10 still excludes the jet ([[45dd7b17|(R_A) over R]], [[13aaadad|Stage 10 excludes the real E_T jet (M65)]]);
  det S = 0 with v not in Pi is the generic point of H. Reading of (R_A) as the 2-jet part of four collinearity
  conditions on H: heuristic (`swarm/M65/result.md` Sec. 4.4; `swarm/M65/REVIEW.md` verdicts 4-6).

### U5. No exceptional F_p-point at any prime tested (source: `swarm/M41/REVIEW.md`, `result.md`)

- Observation: the stage-10 exceptional sets of (i) and (ii-a) have no F_p-point at any prime tested (F_p^2 at 25
  primes for (ii-a), F_p^3 at 11 primes for (i)), while positive controls were hit (CLAIM). Heuristic reading: no
  component defined over Q.
- Why it matters: either the sets are empty (what (AX) needs) or they have no rational structure; an explanation of
  which would say what kind of argument can close (i).
- State: unexplained. M65 (real picture) adds no explanation: no sign or definite form forces E_10(R) to be empty
  (`swarm/M65/result.md` Sec. 6 item 5, heuristic).

### U6. Two low conditions are multiples of the first one (source: `swarm/M62/result.md` Sec. 10; `swarm/M62/REVIEW.md` verdict 7)

- Observation: in qexp's symbolic exports of (i), (ii-a), (ii-b) and in e50's (i) exports, the stage-6 condition
  D[1,1,0] = h0 D[0,0,1] and the stage-7 condition D[0,3,0] = (8h0 - g0) D[0,0,1] exactly ([[383be15b|D[1,1,0] and
  D[0,3,0] are multiples of D[0,0,1] (M62)]]). These factors are the "extra guard" 8h0 - g0 of M50's elimination and
  the rows qexp drops as duplicates at points.
- Why it matters: the low stages carry fewer independent conditions than labels; a structural reason (a symmetry of
  T and D at low order?) might predict which higher rows are redundant (U1) and where non-monomial factors appear (U3).
- State: explained by M64: they are the degree-1 and degree-2 parts of the syzygy between T and D, which makes about
  half of the raw rows of every stage redundant modulo the lower stages ([[d3987f71|T and D as residuals of the
  slaved field u = N/W, and their syzygy (M64)]]; `swarm/M64/REVIEW.md` verdict 5).

### U7. Repeated factors of the triangular structure (source: `swarm/M63/result.md` Sec. 9-10; `swarm/M63/REVIEW.md`)

- Observation: in the stage-L columns of the fibre directions (L = 9, 10, 11; exact), the non-harmonic parts carry the
  same factors 2(h+2s) (K: z^1 rows against the z^2 pivot) and 12(h+2s) (X0: z^2 against z^3) at every stage. The
  third-generation pivot is (8/3) h s f_xxxy. The invisible direction F8 = (chi = (2h+s) f, u = s grad f),
  f = Im zeta^n, has no known meaning, and 2h + s = 0 is one of M40's degree-drop planes.
- Why it matters: a hand derivation of these factors would complete the proof of the structure by hand and might show
  a symmetry or normalisation behind F8.
- State: partly: the factors recur at every stage L >= 9 (X39's canonical image: C_m = -2(h+2s) z r R_m +
  z^2 S_(m+1), D_m with -6(h+2s) z^2 y R_m and 36 h (2h+s) y^2 R_m, X0's pivot (8/3) h s N(N-1)(N-2)(N-3); exact,
  [[eaaacfba|Fibre image at invariant crossing jets, every stage L >= 9 (X39)]]); a hand derivation and the meaning of
  F8 are still missing. Tried by M64: no hand derivation; the line rows confirm (8/3) h s at stages 7-11 (exact);
  readings (heuristic): h s as h times d_y u_x on the symmetry line, F8 as the remnant for s != 0 of the symmetric
  family's free function a(X), not a symmetry (`swarm/M64/REVIEW.md` verdicts 3, 10). M66 (exact at stages 9-11,
  general axis jets): the factors 2(h+2s), 12(h+2s) are the invariant trace of one shear Z -> Z - 2 Re(conj(lambda)
  zeta), lambda = eta + 2 sigma (lambda = i (h + 2s) on invariant jets), and F8 is the invariant member of the
  invisible pair G(nu c) - SH(sigma c); 8/3 h s is the trace of (8/3) Re(-i sigma eta ...). Why the shear vector is
  lambda: U17 (`swarm/M66/REVIEW.md` verdicts 3, 5).

### U8. Many degenerate stage-9 fibres at small primes (source: `swarm/M63/result.md` Sec. 8; `swarm/M63/runs/e6_census_p43.txt`)

- Observation: 40 of 110 random F_43-points with h0 g0 s0 != 0 had a stage-9 fibre of vdim 535/534 or a non-reduced
  one (mod 47: 23 of 70). That is about a third, more than the four known drop planes give (about 4/p).
- Why it matters: censuses at small primes (K54) lose a third of their points, and the drop locus may be larger than
  known.
- State: unexplained (not looked into).

### U9. The transfer plane 5h + 4s = 0 (source: `swarm/X39/structure.md` Sec. 3, 5; `swarm/X39/REVIEW.md` verdicts 1, 3)

- Observation: at invariant crossing jets with h g s != 0, on 5h + 4s = 0 every d_x, d_xx and d_yy lift of the
  frozen obstruction tower transfers and M63's l5 is a d_x-lift (exact, every stage; [[7ba570a5|Line and axis lifts of
  the frozen obstruction tower (X39)]]). The plane is no CORE10 guard and none of M31's four stage-9 drop planes; its
  rewriting 9 zeta' = 5 R_d is no meaning (X39 REVIEW, Errors 2). The image jump at a = 0 persists there (U11). X40:
  no resonance of the level-1/3 correction block at any stage (determinant (m+2)(m+1)^2/2, exact), and at (4, 3, -5)
  mod 65521 the crossing fibre is reduced with 536 sheets, all in the bounded a-closure (CLAIM; X40 REVIEW verdicts 2,
  8): not special for the stage-9 cover at that point. M66: at general axis jets 5h + 4s is the invariant trace of the
  complex factor 5 eta + 4 sigma of the third-order term (E_C = (eta - sigma)(5 eta + 4 sigma), the (m-3) constant
  -12 (u12 - u21)(5 eta + 4 sigma); exact, one symbolic engine): a structural home, not a meaning (U17).
- Why it matters: if the plane is special for the nonlinear stage-9 cover, it is an exceptional locus of (i) to watch
  (K7); if not, frozen transfer is blind to the nonlinear structure.
- State: unexplained.

### U10. h = s three times (source: `swarm/X39/plane_audit.md`; `swarm/X39/REVIEW.md` verdicts 6, 14)

- Observation: h0 = s0 is one of M31's stage-9 degree-drop planes, with an escape to the cusp z5 (M46 Prop. 5,
  [[322e3b60|The h0 = s0 escape goes to the cusp z5 (M46 Prop. 5)]]); at the crossing it is where the transverse flux
  Hessian is scalar (circular quadratic section), and where the frozen obstruction tower stops being finitely
  generated over constant-coefficient operators (proved, [[97381efd|Finite generation of the frozen obstruction tower,
  and its failure on h = s (X39)]]). X40: on h = s the crossing is transverse (a'(0) = g/2), the level-1/3 block has
  no resonance, and at (3, 5, 3) mod 65521 all 535 finite sheets are reduced and in the bounded a-closure (CLAIM): the
  escape is a degeneration at infinity, not in a (X40 REVIEW verdicts 2, 8, 10).
- Why it matters: a causal link would explain the escape geometrically and might predict the other drop planes
  (4h0 + 5g0 = 0, g0 = 2h0, 2h0 + s0 = 0) from the structure of the tower.
- State: unexplained.

### U11. Off the crossing the obstruction quotient tends to the zero-strain one (source: `swarm/X39/moving_audit.md` Sec. 9; `swarm/X39/REVIEW.md` verdict 13)

- Observation: on rational families of compatible invariant line 4-jets through the crossing (u0 = (0, a, 1)), the
  limit as a -> 0 of the stage-9 and stage-10 obstruction images (rank 7) has the zero-strain z-type part
  span(z R_(m+2), z x^(m+2), z r R_m, z^2 S_(m+1)) also for s != 0, while the crossing image is X39's CF (union rank 8);
  at s = 0 the two agree (exact over Q(a) at (2,3,5), L = 9, 10, and (4,3,-5), L = 10; CLAIM). X40: the same jump
  (crossing 7, limit 7, union 8, limit = the zero-strain coordinate image at s = 7) on an actual stage-9 arc with all
  stage-9 equations imposed ((3, 5, 7) mod 65521, one sheet; CLAIM). The output-saturated limit is not what bounded
  inputs reach: the bounded-input image has rank 5, the map has Smith orders 1, 2 (also on X39's (2,3,5) family), and
  the lower block has pivots of orders 1, 3; their relation to the regular chart's a, a^2 pivots is not explained.
  The affine source is not strain-blind (nonzero in the common quotient). X40 REVIEW verdicts 4-7.
- Why it matters: in the limit from the regular line chart the strain-dependent fifth functional (with Omega) is
  invisible; the information that decides (i) then sits in the jump at a = 0, which any line-ODE or transport argument
  must treat explicitly (I20, I26).
- State: unexplained (survives on actual stage-9 jets; why the saturated limit is the zero-strain image, and what the
  Smith orders mean, are open; general parameters and L = 11 not computed).

### U12. Five free low unknowns against five level-5 equations (source: `swarm/M64/result.md` Sec. 6.3, 9; `swarm/M64/REVIEW.md` verdict 11)

- Observation: in M64's count for (AX)(i) the transverse levels 1 and 3 determine the four line functions and leave
  exactly five free low unknowns (CORE10's s1, s2, nr2, nr3, ni2), and stage 9 adds exactly five level-5 equations:
  the stage-9 fibre is finite and non-empty (536 points; heuristic count, exact pivot counts). The odd sector is
  square as well (3 + 3 odd functions against four odd unknowns and (P, u11); M32's square matrix M(e), M36's Y').
  Other leftovers of M64: the meaning of the stage-8 function on s0 = 0 (from T[3,1,0]).
- Why it matters: a reason for the equality would explain why stage 9 never decides and stage 10 always has margin
  (U2), and might extend to pressure and general jets (I16).
- State: unexplained. M66: the consequence of the square odd sector is seen numerically: non-invariant branches of
  the type of Y' leave the invariant family at real points of H (pitchfork, odd part proportional to t; I31); the
  general count holds (I16).

### U13. Two certificate orders share the conic 48 g0 s0 = (g0 - 24)(g0 + 42) on h0 = 3 (source: `swarm/X38/result.md`, `quadric_records.md`; `swarm/X38/REVIEW.md` verdicts 7, 13)

- Observation: the stage-11 certificate denominators of the column orders degasc and degasc_r7 on h0 = 3 both contain
  F = 48 g0 s0 - (g0 - 24)(g0 + 42), at 2147483647 and 2147483629 (exact mod p; CLAIM); degasc_rev does not and cuts
  F in 2317 points, the base points of the cover. At the hole found at 2147483647 the full 1206-column support still
  expresses 1. On s0 = 0, F meets g0 = 24, -42 = 8h0, -14h0; candidate extensions 16 h g s = (g - 8h)(g + 14h) (cubic)
  or 48 g s = (g - 8h)(g + 14h) (quadric) agree on h0 = 3. No recorded locus (M31, M46, X39, M64) contains it.
- Why it matters: intrinsic (a stratum of the stage-9 cover or of the support module) or an artefact of two orders; an
  explanation would predict the residual on other planes and so the cost of I25 (whose test (a) is the cheapest
  check of this entry).
- State: unexplained.

### U14. Small stage-10 rows and sensitive sheets at non-rigid real jets (source: `swarm/M65/result.md` Sec. 7 O4, O5)

- Observation: at the certified E_T(R) jet the five informative rows have relative sizes 1e-7.5 to 1e-11 (median on
  the real cover 1e-5 to 1e-7) and stay so along the numerical arc; both non-rigid real jets examined closely sit near
  folds or on very sensitive sheets (M56: 0.003 in s from a fold; M65: the CORE10 sheet moves 10 % for 5e-4 in h).
  Numerical (uncertified trackers), two examples.
- Why it matters: if stage-10 rows are systematically small on H (one combination vanishes there identically, I28),
  H is where (i) is closest to failing; a relation between H (odd Jacobian) and folds (even Jacobian) would be a new
  structure.
- State: unexplained. M66 (float64, three real points of H with strain, M36's frame): [x z^5] (M63's l1) is 8e-7 of
  |Phi_6| at one and 6e-4, 2e-3 at two others; the full stage-10 residual is 1.5e-2, 0.15, 0.07
  (`swarm/M66/runs/b1_graded_K5_d1.txt`, `b3_graded_ends.txt`): small rows on H are not uniform.

### U15. The real non-rigid curves on h = 1 reach s = 0 (source: `swarm/M65/result.md` Sec. 7 O1-O3)

- Observation: both curves of H_R on h = 1 followed by M65 (through M56's two zeros) end at s -> 0 with g != 0
  (g = 20.16 and 3.91); one crosses v = 0 into g v < 0 without change; sigma stays in [-1, -0.21] on it with an
  unexplained tracker artefact at (3.76, 2.05). Numerical (pseudo-arclength, 400 bits, uncertified).
- Why it matters: the limit jets on s = 0 would be points of the (ii-a) picture (E_q? Omega_0 = 0?) attached to H;
  a real link between (i)'s non-rigid surface and (ii-a)'s exceptional curve.
- State: unexplained.

### U16. On eta = 0 two new directions restore the filtration (source: `swarm/M66/result.md` Sec. 3, 9 O3; `swarm/M66/runs/d1_strata.txt`, `d2_eta0.txt`)

- Observation: on Hess_perp chi = 0 (P = h = 0, real codimension 2; S != 0, W0 != 0) K and X lose their pivots, the
  fibre grows to 11, and the z-filtration of the stage-10 image is still 7, 4, 2 with cokernel 14; the level-3 kk
  coordinates are not the new pivots (exact ranks at one rational point each; CLAIM).
- Why it matters: eta = 0 identically on an arc is M23's zero-quadrupole class; case IV of M66's table for (AXG'_10)
  needs the functionals there, which have the denominator sigma eta in the general form.
- State: unexplained.

### U17. The shear vector lambda = eta + 2 sigma and the factor 5 eta + 4 sigma (source: `swarm/M66/result.md` Sec. 2.4, 9 O1, O2, J6)

- Observation: at general axis jets (stages 9-11, exact) the stage-L fibre image is, to its two top orders in z,
  harmonic in (x, y) in the sheared axial variable Z' = Z - 2 Re(conj(lambda) zeta), lambda = eta + 2 sigma
  (2 (2 S_perp + Hess_perp chi) n); its third-order term is linear in Hess_perp psi = Q with the common factor
  5 eta + 4 sigma (r^2 coefficient with (eta - sigma)(5 eta + 4 sigma) = i Q_tf (5 eta + 4 sigma), the (m-3) constant
  -12 tr Q (5 eta + 4 sigma)). On invariant jets these are U7's factors and U9's plane.
- Why it matters: a derivation would complete the structure by hand (U7) and might give U9's plane a meaning; M66's
  reading J6: the image is killed by (d_x + 2 lam_r d_Z)^2 + (d_y + 2 lam_i d_Z)^2 to two orders, and E_C, A0 would be
  curvature terms of a leafwise harmonicity.
- State: unexplained.
