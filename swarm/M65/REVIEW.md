Last updated 2026-11-22 01:21 by the referee of M65 (Claude Opus 5.5)

# M65 review (round 9): (AX)(i) over the reals

**What I read:** `MISSION.md`, `PRIOR_ART.md` and `prior/`, `scope.md`, `result.md` (Sec. 0-10), `NOTES.md`; the
scripts `m65_core.py`, `m65_et.py`, `s9_et_cert.py`, `s11_transport.py`, `s12_jetsys.py`, `s1_scope_check.py`,
`s2_parity.py` in full, `s3_search.py`, `s4_chain.py`, `s8_exact_check.py` where the claims rest on them; the logs in
`runs/`. Sources: `swarm/M24/theorem.md` (Sec. 3b Lemmas N, K; Sec. 4 remarks; Sec. 5 Theorem 1, "Which instances are
used"), `swarm/M27/theorem.md` (Sec. 3: (AX), Theorem A, its proof l. 170-181, Remarks 1-3), `swarm/M40/theorem.md`
Sec. 3, `swarm/M56/REVIEW.md` (verdicts 1-4), `swarm/M63/REVIEW.md` (verdicts 2, 6, 9), `swarm/M64/result.md` Sec. 6.4
and J5, `swarm/X39/REVIEW.md` verdict 14, `swarm/X40/REVIEW.md` verdicts 11, 13, `swarm/M41/result.md` Sec. 1-2,
`swarm/M63/e6_census.py`; facts c288533e, 71997388, f785685f, 73f54d5f, 45dd7b17, accd84a5, c9108d5f, 773c608c,
1c454826, b7c9bea6, f306189d, c6e4bc52, d23b8cb5, ae63ff29, 0e3b3ff8; K6, K8, K21, K22, K24, K33, K46, K66, K71;
`knowledge/attempts.md` (AX)(i); `rounds/R9/IDEAS.md` I5, I24, U4, U5; `rounds/R10/IDEAS.md` I10.

**How I ran things:** a scratch copy by `git archive HEAD` (commit bd113495; swarm/M65, M56, M40, M21, M16, qslib,
CORE10), M56's Q-model rebuilt from git (`qmodel.pkl` is not in git; 259 s), cores 12-15, `ulimit -v` 3 GB. Every
lane leg the claims rest on reproduces (logs identical up to time stamps): the seven CORE10 certificates (11 s), the
E_T certificate (7.5 s), the JetSys leg (184 s), the scope check, the parity table, the prior LP at (1, 6, 1).
Independent legs written for this review: an interval Krawczyk in mpmath (own reading of CORE10, own derivatives) for
both triple zeros, an exact re-derivation of "v in Pi" without the lane's system, a finite-difference check of the
lane's Jacobian, and a parametric certificate of the E_T jet in CORE10. Commands, times and memory:
`review/ref_reruns.txt`; scripts and logs in `review/`.

M65 is an exploration lane: the verdicts grade what it claims; "new" says what the record did not have.

## Verdicts

1. **Scope of (AX) in Theorem 1: Proposition S** (`scope.md` Sec. 1-4; `result.md` Sec. 1). Statement: at an
   invariant axis-type second jet in normal form, Hess_perp psi = diag(-v/2, -g/2), v = g - 4h + 4s, det = g v / 4
   (F1); (nu, e, tau) -> (h, g, s) maps real first-order near-axis data {nu != 0, e > 0} onto {g v > 0} (F2); (a) (AX)
   => (AX)_ell; (b) (AX)_ell => Theorem 1, where (AX)_ell is (i) on D_ell = {g s != 0, g (g - 4h + 4s) > 0} and
   (ii-a), (ii-b) on {g (g - 4h) > 0}; (c) (AX)_ell does not give M27's Theorem A at a general axis-type point.
   **ACCEPTED (proved; hand argument from refereed statements, formulas exact).**
   - (F1): with r = h - g/2, t = 2s - h + g/2, M24's own Q = diag(h - t, r - h) (Sec. 5, last paragraph) is
     diag(-v/2, -g/2); the same as X39 verdict 14 (ACCEPTED). Signs of psi (u x B in M24, B x u in scope.md) do not
     matter for definiteness. `s1_scope_check.py` rerun (0.9 s, identical).
   - (b), read against the sources: M27's proof applies (AX) once, to the jet of the given solution at the crossing x0
     (l. 174-176; X40 verdict 13); M24's hypotheses make Q definite at every point of Gamma, hence at x0, and the
     normalisation to M27's normal form (rotation or reflection, dilation, chi -> mu chi with u -> u / mu) keeps
     definiteness; Hess psi at x0 depends only on the second jet. So g v > 0 at x0: s != 0 puts the point in D_ell,
     s = 0 gives g (g - 4h) > 0. Lemmas N (a), K and Lemma F use no finite statement.
   - With [[c288533e|Theorem 1]] (X40 verdict 13) the two restrictions combine: Theorem 1 needs each part of (AX) only
     at some finite stage at each point of its region, or the analytic version on that region.
   - Case table (K33) checked row by row: every "meets D_ell where" entry re-derived (h = 0: g (g + 4s); 2h + s = 0:
     g (g - 12h); 4h + 5g = 0: 2g (3g + 2s); g = 2h: 4h (2s - h); 5h + 4s = 0: g (g - 9h); h + 2s = 0: g (g - 6h);
     (1, -2, t): t < 3/2; M60's lines: t > 1/4, t < 0 or t > 4, t < 19/4). Tests on known real jets: M56's two zeros
     (g v = 35.4, 31.6) and all of M65's certified points lie in D_ell.
   - Remark 2 (strict-extremum variant: g v >= 0, so also v = 0) agrees with X40 verdict 11. Remark 4 is overstated
     (Errors 3).
   - New: the statement for (AX), its region and case table, and the near-axis reading (F2). On record before: M24's
     "instances used" (definite Q at the crossing), X39 verdict 14 (the formula), X40 verdict 11 (definite Q => v !=
     0, with a pointer to M65). It closes no open case: every open special locus meets D_ell; it removes the
     hyperbolic region and the plane v = 0, which holds p0 = (1, -2, 3/2), the only point where (i) is exact over Q.
2. **Real common zeros of CORE10 rows in D_ell** (`result.md` Sec. 3.2). Statement: regular real zeros on CORE10's
   real stage-9 cover with g s != 0, g v > 0: core[8] alone (three on (1, 6, s)); pairs (core[8], core[17]) and
   (core[8], core[6]) on h = 1; triples (core[8], core[6], core[5]) over (1.3421813525, 11.6265047482,
   0.265847879138) and (core[8], core[17], core[6]) over (0.624914812888, 4.48604450999, 0.272087943969), with the
   other two informative rows non-zero at each triple. **ACCEPTED (exact, computer-assisted).**
   - The lane's Krawczyk (`m65_core.System.krawczyk`): read; J(X) is enclosed by J(m) +- a monomial second-derivative
     majorant, comparisons are arb's certain ones: valid. Rerun from git at the stored 1300-bit points: 7 of 7 PASS,
     margins 1e-169 to 1e-173, 11 s (`review/ref_recert_core10.txt`).
   - Independent engine (`review/ref_iv_krawczyk.py`): own reading of CORE10 (sha256 checked), own derivatives, the
     Jacobian over the box by natural interval extension in mpmath iv, 1600 bits, box 2^-300 relative: both triples
     PASS (|K - m| / r <= 1.8e-80; 114 s and 132 s). Exact integer-arithmetic values of all 19 polynomials at the
     stored points: core[0..4] and the imposed rows 1e-394 to 1e-396 relative; at (8, 6, 5) core[9] < 0 (1e-6) and
     core[17] > 0 (1e-7); at (8, 17, 6) core[5] > 0 (1e-5) and core[9] < 0 (1e-6); the rows in I_9 (7, 10, 11, 13,
     14, 16, 18) and the repeats core[12] ~ core[5], core[15] ~ core[6] behave as M51 / the prior art say
     (`review/ref_iv_krawczyk_8-6-5.txt`, `_8-17-6.txt`).
   - Reading: core[8] = c F1, core[5] = c F2 and span(core[5], core[6], core[8], core[9]) = span(F1..F4) rest on M63
     verdict 9 (CLAIM, three points mod p). On that reading the triple (8, 6, 5) is three independent
     constant-coefficient functionals (F1, F2 and one combination of F3, F4), and the fourth, core[9], is non-zero
     there; the triple (8, 17, 6) uses CORE10's fifth (F5 + c Omega F3). By the implicit function theorem the zero
     sets are locally of dimension 2, 1, 0 at these points (Errors 4).
   - New: the first certified real zeros of stage-10 functions; the count of M64 Sec. 6.4 seen over R at k = 1, 2, 3
     for these rows. Overstated as "any three of the five" (Errors 1).
3. **Parity argument** (`result.md` Sec. 3.1, `s2_parity.py`, `runs/parity.txt`; rerun, identical): over a path along
   which the real cover is proper (no point escapes) and f has no real zero, the number of real fibre points with
   f > 0 keeps its parity. **accepted in outline** (argument right); the conclusion, a real zero of each informative
   row over the chamber +++++++ inside D_ell (the three sample points and their joins lie in the convex set chamber
   with g > 0, v > 0), is a **CLAIM**: the counts rest on msolve's real boxes (one engine) and the chamber is assumed
   free of unrecorded degree drops. It is the only evidence for a real zero of core[9].
4. **E_T(R) is not empty** (`result.md` Sec. 4.1; `m65_et.py`, `s9_et_cert.py`, `runs/etcert_ET1_k22.*`). Statement:
   there is a real invariant stage-9 jet y_T over (h, g, s) = (1, 2.98762817159572731809..., 1.15386001185080222168...)
   (g v = 10.76, g s = 3.45: in D_ell) with v(y_T) = (-4.388, 7.836) in Pi(y_T); E_T(R) is a real curve through it.
   **ACCEPTED (exact, computer-assisted, on M56's Q-model of M40's engine).** So (R_A) over R is refuted at a certified
   real jet in the region Theorem 1 uses.
   - Rerun from git with the Q-model rebuilt: PASS, margin 5.249e-143, log identical (7.5 s).
   - The system 'ET' (F = 0, M_I (w; v(y)) = 0 in (y, w, g, s), h = 1) gives v in Pi without any rank assumption.
     Its Jacobian, including dq/dg and dq/ds (the lane's first run lacked them), is right by hand and against central
     differences at 3600 bits: largest relative deviation 1e-601 over all 56 x 56 entries (`review/ref_et_check.txt`).
   - v in Pi re-derived without 'ET' and without M56's choice of columns I and rows J: exact values of F (1e-354) and
     of the full odd matrix at the stored 1200-bit point; singular values at 1400 bits: rank C = 26 (two at 1e-427),
     rank [C | c_P | c_u] = 27 (one at 1e-371: Pi is a line), rank [C | v_P c_P + v_u c_u] = 26 (1e-372, 1e-427:
     v in Pi), control [C | v_u c_P + v_P c_u] rank 27 (smallest 1e-12); a gap of 360 orders.
   - Second engine JetSys (`s12_jetsys.py`, rerun, identical, 184 s): residuals of levels <= 8 below 1e-697, rank
     A_odd = 332, v_P r_P + v_u r_u = 0 to 645 digits with an O(1) control: numerical (2400 bits). It does not check
     the level-9 rows (residual 1e7 for the unsolved level-9 unknowns; M56's referee solved them affinely); the
     stage-9 property is cross-checked in CORE10 instead (verdict 5).
   - The curve: the square system has an invertible Jacobian on the Krawczyk box, so the implicit function theorem in
     h gives a real-analytic arc of E_T points through y_T, inside the open set D_ell.
   - New: U4's open question answered; M56's referee had rated this probe low priority. Consequences for the graph:
     [[45dd7b17|(R_A) over R]] and [[accd84a5|(R): M40's stage-9 conditions (R_A), (R_B)]] are refuted; M40 Theorem
     3 [0e3b3ff8] stays a proved implication, now with a refuted hypothesis (it was a filter already, K28).
5. **Stage 10 excludes the E_T jet** (`result.md` Sec. 4.3; `s11_transport.py`). Statement: the CORE10 stage-9 point
   with nr2 = q/2, ni2 = -r/2 at the E_T parameters exists and the five informative rows are non-zero there (signs
   +, +, -, +, +). **ACCEPTED (exact, computer-assisted)**, with the referee's parametric certificate. The lane
   certifies the CORE10 point at the midpoint parameters and evaluates the rows on a box not shown to contain the
   zero for every parameter of the ball (Errors 5). `review/ref_iv_transport.py` (23 s): parametric Krawczyk in
   mpmath iv with the parameters in a box of relative radius 2^-480, which contains the true E_T parameters (M65's
   box has 2^-500): for every such p a unique CORE10 point x(p) in X, and on X x P the five rows have the signs
   (+, +, -, +, +), relative sizes 1e-7.5 to 1e-10.9. With q, r evaluated exactly from the Q-model at the stored
   jet, nr2 - q/2 = -1.3e-361 and ni2 + r/2 = 3.9e-361: the two models carry the same jet to 361 digits (the lane
   matched 16-20). The dictionary itself is M40's (q = 2 nr2, ACCEPTED as an identification, M40 verdict 4) and
   M63's (ni2 = -r/2, CLAIM); at this jet it is confirmed to 361 digits. New: over R, at a certified real point of
   D_ell, M40's stage-9 test is silent and stage 10 excludes the jet (the K7 pattern).
6. **(R_A) as collinearity on H** (`result.md` Sec. 4.4). "y extends iff xi_0 lies in X_f + ker M_0" restates
   d23b8cb5 (M63 verdict 2) with the fibre motions; on H it gives four collinearity conditions and one combination
   of F1..F5 vanishing identically, if dim X_0 = 9, dim M_0(X_f) = 4 and X_f meets ker M_0 only in 0, counts the
   lane did not check on the model; the identification of pi(ker M_0) with Pi(y) is not written out; the Z/2 branch
   picture is a guess. **heuristic** (a consistent reading). New as a reading.
7. **The probe, the walk along E_T(R), observations O1-O5** (`result.md` Sec. 4.2, 4.5, 7): **numerical** (CLAIM),
   uncertified trackers at 400 bits; not rerun. The sign change of core[6] on the walk (between h = 0.4527 and
   0.4431) is a candidate real point of E_T with one more vanishing row; a sheet jump is not excluded (K46).
8. **Isotropy audit, half-turn argument, ellipticity** (`result.md` Sec. 2.1-2.2): **heuristic; correct as such.**
   The table matches the record. Checked: the census primes on h = +-i/2 (37, 41, 53, 61, 73 are 1 mod 4; M41's
   census, CLAIM); -g v = 12 mod 53 at (1, 3, 39) is a non-residue ((3/53) = -1). At an invariant jet P = s1 = Q_nb = 0
   (M40's normal form), so the weight-2 norms restrict to squares of real linear forms: right as an observation;
   that this is why (i) has no K8-type exception is a plausible explanation, not shown. Ellipticity: the sign of g v
   enters no pivot, rank or zero set on record; "no mechanism" is a heuristic negative. New as a compilation.
9. **Hyperbolic reading** (`result.md` Sec. 2.3): **CLAIM** (the hand formulas for v and the geodesic curvature were
   not checked; nothing rests on them).
10. **Prior-art first test** (`PRIOR_ART.md`, `prior/`): real counts and the LP: **CLAIM** (msolve's real boxes, one
    engine; signs exact given the boxes; counts at (1, 6, 1) and (1, 6, 3/5) agree with M32, M40). The LP at
    (1, 6, 1) reproduces (5 s).
11. **The lane's answer** ("reality restricts the scope of (i) and does nothing else"; `result.md` Sec. 0, 6):
    **correct as an exploration conclusion (heuristic as a general statement)**, with Errors 1 applied. Certified:
    det S changes sign (M56), E_T(R) is not empty, two triples of rows have real common zeros, all in D_ell. So no
    sign, rigidity or (R_A) statement, and no criterion from those triples, gives (i) over R where Theorem 1 needs it.

## Errors and overstatements

1. `result.md` l. 24-25, 173, 307-308: "A real argument on D_ell must use at least four of the five functions",
   "(i)_ell cannot follow from any three of the five functions", "real points in D_ell at every level k <= 3". Shown
   for two triples of CORE10 rows, (8, 6, 5) and (8, 17, 6), and two pairs. Correct: "no criterion from core[5],
   core[6], core[8] (three independent members of span F1..F4, given M63 verdict 9) or from core[6], core[8],
   core[17] gives (i) over R on D_ell"; triples with core[9] and other three-dimensional subspaces are untested.
2. `result.md` l. 21-22: "each of the five stage-10 functions has real zeros": the five informative CORE10 rows;
   core[9] and core[6] are combinations of F1..F4, and core[9]'s zero rests on the parity argument (CLAIM).
3. `scope.md` l. 63 (Remark 4): "No inequality beyond g v > 0 follows pointwise from the hypotheses of Theorem 1" is
   a negative statement without proof. Correct: "no further pointwise restriction at the crossing is known; Lemma H
   (vi) gives none".
4. `result.md` l. 170: "the real zero sets have the expected dimensions 2, 1, 0": locally at the certified points.
5. `result.md` l. 37-38, 248-249: "certified non-zero ... parameters as the certified ball" and "to 20 digits":
   `s11_transport.py` certifies the CORE10 point at the midpoint parameters only (its log says so); the parameter
   ball is closed and the match is 361 digits by verdict 5.
6. `result.md` l. 96, 108: "(i) shows no exception" on h = +-i/2: census evidence (M41, five primes, CLAIM).
7. `result.md` l. 369, 418: Theorem 1 is now [c288533e] (finite stages); [80cae07b] is superseded.

## Graph changes

`swarm/sw facts check`: see the last item.
- New lemma [[6394de0d|Scope of (AX) in Theorem 1: the elliptic region D_ell (M65)]] (group Theorem 1): proved;
  entry proved | ACCEPTED (verdict 1); depends on c288533e and sympy.
- New finite statement [[d3459ac5|Real common zeros of three stage-10 rows in D_ell (M65)]] (group Q2): proved;
  entry exact | ACCEPTED (verdict 2); depends on CORE10, python-flint.
- New finite statement [[13aaadad|Stage 10 excludes the real E_T jet (M65)]] (group Q2): proved; entry exact |
  ACCEPTED (verdict 5); depends on CORE10, M40's engine, python-flint.
- [[45dd7b17|(R_A) over R]]: status open -> refuted, kind open question -> finite statement; entry exact | ACCEPTED
  (verdict 4; depends on M40's engine, python-flint; checked by CORE10); `part_of` accd84a5; `missing` removed; note.
- [[accd84a5|(R): M40's stage-9 conditions (R_A), (R_B)]]: status open -> refuted; entry exact | ACCEPTED (verdict 4).
  The implication 0e3b3ff8 now assumes a refuted fact (a warning of `check`, expected).
- [[c288533e|Theorem 1]], [[71997388|(AX) at finite stages]]: note on the scope (pointer to the new lemma).
- [[73f54d5f|(AX)(i)]]: `missing` rewritten ((i) on D_ell is what Theorem 1 needs; all real parameters for Theorem A).
- [[c9108d5f|(R) fails at exceptional parameters]]: note (a certified real failure point, pointer).
- `layout.toml`: the new ids placed (Theorem 1 group; the (AX) order list after 45dd7b17).
- Check: `swarm/sw facts check` passes (0 errors; 1 warning: 0e3b3ff8 assumes the refuted accd84a5).

## Knowledge changes

- K66 rewritten (`mathematics.md`; title, Lesson, Scope, Evidence, Reopen if; index line): over R, in D_ell, det S
  changes sign, E_T(R) is not empty and two triples of rows have real common zeros; reality enters Theorem 1 only
  through the scope; no further real-mechanism probe for (i).
- K6 rewritten (`mathematics.md`; Lesson, Scope, Evidence; index line): Theorem 1 needs (AX) only where the flux
  Hessian at the crossing is definite (D_ell, g (g - 4h) > 0).
- K8 rewritten (Scope, Evidence; index line): not seen for (AX)(i) (isotropy audit, heuristic; K66).
- K46 rewritten (two bullets, Scope, Evidence; index line and the pitfall line "Numerics"): a second model by a
  parametric Krawczyk with exact invariants matched (verdict 5); arb balls are not ordered by Python's max / <; a
  Jacobian error shows as linear Newton convergence with a fixed rate and a failing Krawczyk at a correct zero (test J
  against central differences); per-coordinate relative scaling stalls trackers when a coordinate crosses 0.
- `attempts.md` (AX)(i): statement paragraph (D_ell), M65 line, "Not tried" / "Leads" rewritten.
- `review_log.md`: section "Review of M65 (22 Nov)".

## Ideas and unexplained observations (added to `rounds/R9/IDEAS.md`, R10 I10 updated)

- U4: state "explained in part by M65" (E_T(R) is not empty; det S = 0 with v not in Pi is the generic point of H;
  the collinearity reading is heuristic). I5, I24: states extended (M65's real triples; I24's first test costed).
  U5: pointer (M65 adds no explanation). R10 I10: first half answered in part.
- I28 (new; M65 N1): (i) on H as four collinearity conditions; a formulation test that adds the bordered null-vector
  system and drops one function.
- I29 (new; N2): certified real exclusion of stage-10 jets over compact boxes of D_ell, sheet by sheet (evidence,
  not (i)).
- I30 (new; N3, N4): an isotropy audit of the general family ((AXG'_L), (A*_L), M36's Y'), where the weight-2 norms
  are genuine; the flux-frame Hermitian structure on D_ell.
- U14 (new; O4, O5): stage-10 rows small (1e-7.5 to 1e-11) and sheets very sensitive at the non-rigid real jets
  examined. U15 (new; O1): both H_R curves on h = 1 reach s = 0 at g != 0 (numerical).

## Open ends

- No cluster request. Smallest next steps: (a) the I24 census below; (b) a level-9 consistency check in the JetSys
  leg (M56's referee's affine solve), for completeness; (c) certify the core[6] zero on E_T(R) (verdict 7) with the
  parametric Krawczyk of `review/ref_iv_transport.py` extended by one row (minutes).
- For the orchestrator: K66 now says not to brief another real-mechanism lane for (i); the scope lemma makes D_ell
  the domain of any later real or certified-numerical method.

## Decision for the orchestrator: the quadruple F1..F4 (R9 I24)

- **Still open; not answered by M65's or earlier data.** The certified triple (8, 6, 5) is exactly three independent
  members of span(F1..F4) (F1, F2 and one combination of F3, F4; via M63 verdict 9, CLAIM), so at that point the
  fourth constant-coefficient functional is the only one left, and it is non-zero there (core[9] = -1e-6 relative,
  exact). The other triple uses CORE10's fifth row. M64's count predicts what was seen: triple zero sets are finite
  (isolated points over all of (h, g, s); two real ones certified), the quadruple has expected dimension -1, i.e.
  empty with margin 1 (stage 10 as a whole has margin 2). Nothing on record tests the quadruple: M41's census tests
  all rows together, M63's census single rows; a real search cannot reach it (triple points are isolated).
- **Informative, as structure, not as a route.** The quadruple lies in the triple set, which the count expects to be
  finite, so it is expected to be a question about finitely many points: empty means (i) without the jet-dependent F5
  (Omega); finitely many points mean (i) reduces to F5 != 0 there; a curve (an excess component of the triple set)
  would localise (i) to a curve. Certifying emptiness for all parameters is the same 3-parameter elimination as (i)
  (M64 Sec. 6.4, K63), so the question is worth a census, not a lane.
- **Cheapest decisive test:** an exhaustive census over F_p^3 (h g s != 0; half by the sign symmetry) at two or three
  small primes: msolve on CORE10's specialised core[0..4] + core[5], core[8] (the pair: a curve over C, so about p
  hits per prime, the positive control), then + core[6] at the pair hits (the triple: O(1) hits per prime expected,
  as M65's real points exist), then + core[9] at the triple hits (the quadruple: none expected). Measured: 0.1 s per
  msolve call at p = 31 and 65521 (`review/ref_i24_timing.txt`); about 13 500 points at p = 31, so about 30 min on
  four cores per prime. Reading: quadruple hits at about p per prime = a curve (the F1..F4 route is dead, F5 decides);
  hits that recur across primes = finitely many points over a number field; none, with triple hits present = U5-type
  evidence for emptiness (CLAIM, never a proof). Hits on the drop planes (vdim != 536) are listed apart.
