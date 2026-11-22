Last updated 2026-11-21 19:22 by the brief writer of M65 (Claude Opus 5.5)

# M65 prior-art check: (AX)(i) over the reals

Question as agreed (orchestrator and user): exploration lane on (AX)(i) over R, aimed at Theorem 1 in full strength.
Is there a real-algebraic reason for (i) (a sign, positivity, sum-of-squares or definiteness property of the five
stage-10 functionals of M63, of a combination of them, or of the 2-dimensional quotient carried by v in Pi, on the
real stage-9 cover with s != 0), a real-geometric reason (the real cover is small, or has a structure the complex one
lacks), or evidence that over R the statement is no easier than over C? Side questions: U4, U5, I24.

Scripts and logs of the first test: `swarm/M65/prior/` (`realfib.py`, `realfib_lp.py`, their `.txt` logs, and the
msolve inputs and real boxes of two fibres).

## Closest earlier attempts

**Real jets of (AX)(i) (all at stage 9; nothing over R at stage 10 except through M40's mechanism).**
- M32 (round 7): 55 real points of the 535 at (1, 6, 1) (msolve over Q, M31's engine); (TR_9) mod p on slices.
  `swarm/M32/result.md` l. 27, 43.
- M37 (round 7): Proposition T and F at 8 real invariant stage-9 jets (float64; (i) at those 8 jets by a third route).
  Lemma H: the second jet at an axis point is a point of T H^2 (hyperbolic plane) plus constants; ellipticity
  (det Hess_perp psi > 0) restricts Theorem G*'s pointwise hypothesis (A*_L, ell); "Reality. Not needed so far".
  `swarm/M37/result.md` rows Lemma H, Theorem G*, Sec. 3 item 4.
- M36 (round 7): real points of the non-invariant 3-fold Y' (general jets), none of 186 extends to stage 10 (float).
- M40 (round 8): re-centring, (R) => (i) (Theorem 3, fact 0e3b3ff8); all 55 real jets of (1, 6, 1) and 66 of (1, 6, 3/5)
  transversally rigid (mod-p rank); the float64 route to real zeros of det M failed (K46). `swarm/M40/result.md` Sec. 6.
- **M56 (round 8): the real-jet sign route.** det S (2 x 2 Schur complement of M40's odd matrix) vanishes at two
  certified real invariant stage-9 jets over (1, 6, s), s = 0.97464 and 0.81491; about 12 further numerical crossings on
  one segment. v is not in Pi at both (sin 0.20, 0.95). Verdict: no sign statement for det S gives (i) (facts 773c608c,
  1c454826, b7c9bea6); (R_A) over R open with no route (45dd7b17). Referee: a structural lane on (R_A) over R is "not
  worth it" (no definite form in sight); a 2 h probe of E_T(R) (continue det S = 0 in g at h = 1, follow
  sigma = det[v, k]) is "low priority". **K66: "Do not brief another rigidity or positivity probe for (i)."**
  `swarm/M56/result.md`, `REVIEW.md` (verdict 4, Open ends).

**Reality in the project at large.**
- K8 (rounds 3-5: M18, M22, M24, M26, X23): several finite statements fail over C only on loci without real points
  (4h^2 + k^2 = 0, the quadric (a^2+2)^2 s^2 + 4(a^2+1) t^2 = 0). M27 Sec. 7: the locus 4h^2 + k^2 = 0 is where the
  helicoid ODE degenerates; for real data it would force |c_1| constant ("the positivity behind the absence of real
  points").
- `reports/guide.tex` Sec. "Real versus complex" (l. 1415-1460): every known complex exception lies on the zero set of a
  positive definite form (isotropic vectors); a real proof must use sums of squares; "No complex exception to (AX) is
  known ... If (AX) needs positivity, it is in parts (i) and (ii-a)".
- Round-8 panel: Opus and Fable both put Positivstellensatz / SOS / CAD certificates under "what I would not try"
  (degree about 30 in about ten variables; "reality is not what decides at generic points (stage 10 is empty over C at
  every slice)"). `rounds/R8/panel/answer_opus.md` l. 119-120, `answer_fable.md` l. 112.

**The complex structure that the question wants to read over R (all over C or mod p).**
- M63: five explicit functionals l1-l5 on the stage-9 cover (fact f306189d), four with jet-independent coefficients;
  Theta_y maps the obstruction class to v(y) where rank M = 28 (the 2-dimensional quotient; onto k^2 not shown, M63
  REVIEW verdict 3); census: F1, F2 not units (mod 43, 47). X39: the tower at every stage (eaaacfba, 7ba570a5,
  97381efd); X39 `moving_audit.md` Sec. 7 states the real scope of (i) ("no ellipticity or sign condition on the
  transverse flux Hessian ... the statement itself has the larger scope") and found "no tangent-cone computation or
  real sign certificate". M64: the dictionary (892a2711) and the count: (i) is "a transversality with margin 2"; a
  criterion from k of the five functions fails on a set of expected dimension 3 - k (I5, I24).
- M41: no F_p-point of E_10 over all of F_p^3 at 11 primes (U5, fact ca81d136; this covers the isotropic planes
  h = +-i/2 at the primes = 1 mod 4: no curve of E_10 lies on them, heuristic). M27 `e1_s0_complex.py`: the zero-strain
  statement holds at h = +-i/2 on the slice tested (CLAIM).

## What is new

1. **Nobody has evaluated the five functionals (or CORE10's stage-10 rows) at real jets.** M56 worked at stage 9
   (det S, v, Pi); M63, X39, M64 worked over C and mod p. The first test below does it.
2. **A real restriction of the scope, not noticed for (AX) before** (to be checked by the lane; K33). At the invariant
   crossing the transverse flux Hessian is Q = diag(2(h - s) - g/2, -g/2) (X39 `plane_audit.md` (G1), from M32
   `theorem.md` Lemma 2 (d); accepted, X39 REVIEW verdict 14), so det Q = g v / 4 with v := g - 4h + 4s. Theorem 1
   (elliptic axis; M27 Theorem A applied at the crossing x0 of the symmetry line with the axis, M24 Theorem 1's
   hypotheses: definite transverse Hessian) only meets jets with Q definite, i.e. **g v > 0**. So Theorem 1 needs (i)
   only on the real semi-algebraic set D_ell = {(h, g, s) in R^3 : g s != 0, g (g - 4h + 4s) > 0} (and (ii) only where
   g (g - 4h) > 0), a restriction with no complex analogue. M37 used the same restriction for (A*_L, ell); X39 and the
   fact 73f54d5f state (i) on all real parameters, which is correct for M27's finite statement but more than Theorem 1
   uses. The boundary v = 0 is X39's transfer plane (l5 is a d_x-lift iff (5h+4s) v = 0; v = 2a'(0)), and X39's mixed
   operator g d_xx + v d_yy = -2 cof(Q) : Hess_perp is elliptic exactly on D_ell. M43's exact point p0 = (1, -2, 3/2)
   lies on v = 0. Whether D_ell carries a mechanism (positivity of an elliptic constant-coefficient operator on the
   obstruction tower) or is only a smaller scope is open: that is a genuinely real question.
3. **An isotropy audit of (i) was never made.** The guide's criterion (complex exceptions on zero sets of positive
   definite forms) has not been applied to the degeneracy loci of the (i) problem (h = 0, s = 0, g = 0, h = s, 2h + s = 0,
   5h + 4s = 0, v = 0, 4h0 + 5g0 = 0, Omega_0 = 0, h + 2s, ...): as far as recorded all are real linear forms or
   products of them (det Q = g v / 4 is indefinite, not isotropic), which, if it holds for every mechanism, is
   structural evidence that reality plays no role in (i).

Not new (do not repeat): any sign statement for det S (M56, K66); a Positivstellensatz/SOS/CAD certificate (panel);
real numerical searches as evidence (K25, K46); the census at more primes (M41; U5 is not decided by more primes).

## Cheapest decisive first test (run; about 1 h of msolve on cores 12-15)

**What.** At rational parameter points P, all real points of the stage-9 fibre of CORE10 (5 polynomials in the five
free low unknowns s1v, s2v, nr2, nr3, ni2; `rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz`, sha256 pinned) by
msolve's real root isolation over Q (`-p 128`), then the signs of the 14 stage-10 rows core[5..18] at every real point:
exact rational value at the box midpoint and a mean-value bound with absolute-coefficient majorants of the partial
derivatives (`prior/realfib.py`); then, with the exact values, an LP for each subset of the five informative rows
core[8] (= c F1), core[5] (= c F2), core[9], core[6] (with them: span F1..F4, M63 verdict 9) and core[17] (a version of
the fifth): is there a constant combination that is positive at every real point of the fibre (`prior/realfib_lp.py`;
positivity is scale-free per point, so each point's 5-vector is normalised before the LP).

**Measured** (12 rational points; v = g - 4h + 4s, region by the sign of g v, see "What is new" item 2; logs
`prior/realfib_1_6_1.txt`, `prior/realfib_1_m2_3o2.txt`, `prior/realfib_grid.txt`, LP logs `prior/realfib_lp_*.txt`):

| P = (h, g, s) | g v | region | real points | msolve | core[8] + / - | core[5] + / - | LP: positive combination |
|---|---|---|---|---|---|---|---|
| (1, 6, 1) (h = s) | 36 | elliptic | 55 of 535 | 2028 s | 29 / 26 | 27 / 28 | none (all 31 subsets) |
| (1, 6, 3/5) | 26.4 | elliptic | 66 | 146 s | 29 / 37 | 32 / 34 | none |
| (2, 3, 5) | 45 | elliptic | 64 | 162 s | 34 / 30 | 28 / 36 | none |
| (-1, 6, 1) | 84 | elliptic | 74 | 129 s | 34 / 40 | 39 / 35 | none |
| (1, 20, 1/3) | 347 | elliptic | 86 | 191 s | 41 / 45 | 51 / 35 | none |
| (1, 6, 1/10) | 14.4 | elliptic | 106 | 166 s | 42 / 64 | 65 / 41 | none |
| (1, 6, 10) | 252 | elliptic | 74 | 179 s | 36 / 38 | 34 / 40 | none |
| (1, -2, 3/2) = p0 | 0 | parabolic (v = 0) | 66 | 96 s | 33 / 33 | 41 / 25 | none |
| (1, 6, -1) | -12 | hyperbolic | 86 | 127 s | 41 / 45 | 40 / 46 | none |
| (-1, 6, -3) | -12 | hyperbolic | 72 | 152 s | 39 / 33 | 28 / 44 | none |
| (2, 3, -5) | -75 | hyperbolic | 80 | 177 s | 29 / 51 | 39 / 41 | none |
| (1, 1, -1/2) | -5 | hyperbolic | 60 | 97 s | 25 / 35 | 41 / 19 | none |

- Signs: at every point and every real point, the signs of the seven informative rows (core[5], [6], [8], [9], [12],
  [15], [17]; [12] and [15] repeat the sign counts of [5] and [6]) are certified (0 undecided); the other seven rows
  (core[7], [10], [11], [13], [14], [16], [18]) have relative size 1e-80 to 1e-96 at every real point, i.e. they lie in
  I_9 (M51's "7 of 14 in I_9"), as expected.
- **No informative row has a constant sign on the real fibre, at any of the 12 points.** Every one of core[8], [5],
  [9], [6], [17] takes both signs, split roughly evenly (e.g. at (1, 6, 1): 29 / 26, 27 / 28, 22 / 33, 22 / 33,
  26 / 29; 25 of the 32 sign patterns occur there, 10 of them with their antipode).
- **No constant linear combination of any subset (1 to 5 rows) is positive at all real points of the fibre, at any of
  the 12 points** (LP, 31 subsets per point). Since F1, F2 are constant multiples of core[8], core[5] and F3, F4 lie in
  the constant span of core[5], [6], [8], [9] at a fixed parameter point (M63 `e5_core10_match.py`, CLAIM at other
  points), no combination of F1..F4 with coefficients depending on the parameters only has a sign on the real cover
  over any of these points; with core[17] the same holds for CORE10's version of the fifth functional
  (F5 + c Omega F3, M63 REVIEW verdict 9; a constant combination involving M63's own F5 is not covered).
- **Size of the real cover**: 55 to 106 real points of 536 (10-20 %) at every point, with no visible difference
  between the elliptic and the hyperbolic region (7 elliptic, 4 hyperbolic, 1 parabolic point). The real cover is not
  small anywhere tested.
- Scale: |f(y)| / f_abs(|y|) ranges from 1e-6 (median) down to 1e-36 at real points (cancellation; K46's bad scaling,
  here in CORE10's coordinates).
- Cost: msolve 96-191 s per point off the drop plane h = s (4 threads, below 3 GB), but 2028 s at (1, 6, 1) on h = s;
  the exact evaluation and the LP take seconds.
- Evidence: the real boxes are msolve's real root isolation over Q (multi-modular; one engine: CLAIM); the counts 55 at
  (1, 6, 1) and 66 at (1, 6, 3/5) agree with M32 and M40 (other engines). The signs are exact given the boxes. A
  statement on 12 sample points (K20).

**What it decides.** The linear sign/positivity route on the five functionals is dead in the same sense as det S
(fact 1c454826): any sign statement must use jet-dependent coefficients, i.e. be a Positivstellensatz certificate
(rejected by the round-8 panel; it is the statement itself). The 2-dimensional quotient carried by v in Pi has its
own built-in non-vanishing (v_1 + v_2 = g s), which is M40's mechanism; it fails exactly on H_R (M56), so it offers
nothing new over R. Real points are 10-20 % of the fibre at every point tested; the real cover is neither small nor
different between the elliptic and the hyperbolic region at the points tested. What the test does not decide:
whether real zeros of the single functions exist on one real sheet (sign changes are between sheets; given M56's
folds and the even split this is very likely, not shown), whether pairs (F1, F2) or E_T(R) have real points, and
anything about D_ell beyond the counts.

## Expected failure mode

The real picture repeats the complex one: each single function vanishes on a real surface of the cover, pairs on real
curves, det S = 0 on a real surface (M56), E_T(R) a real curve; then (i) over R has the same margin-2 structure as over
C and no real shortcut exists. The scope reduction to D_ell then stays a reduction without proof power. This outcome
is still an answer to the question ("over R no easier than over C", with the evidence), and it would close a question
that has come back four times (K8, guide, M56/K66, R10 I10).

## Required reading

- `knowledge/` K8, K66, K71, K28, K46, K21, K22, K24, K20, K33, K63, K7 and the tool pitfalls of `knowledge/INDEX.md`;
  `knowledge/attempts.md`, section (AX)(i).
- Facts (`swarm/sw facts show <id>`): 73f54d5f, f306189d, 584ee5f0, eaaacfba, 7ba570a5, 892a2711, 0e3b3ff8, ae63ff29,
  d23b8cb5, accd84a5, 773c608c, 1c454826, b7c9bea6, 45dd7b17, ca81d136, fc3ae9bc, 80cae07b.
- Files: `swarm/M40/theorem.md` (all); `swarm/M56/result.md`, `REVIEW.md`; `swarm/M63/result.md` Sec. 3-5, 7 and
  `REVIEW.md` verdicts 3, 6, 9, 11; `swarm/X39/plane_audit.md` Sec. 2-3, `moving_audit.md` Sec. 7, `REVIEW.md` verdicts
  10, 14; `swarm/M64/result.md` Sec. 6; `swarm/M27/theorem.md` Sec. 3 (Theorem A) and Sec. 7; `swarm/M32/theorem.md`
  Lemma 2; `swarm/M37/result.md` (Lemma H, Theorem G*, ellipticity rows); `reports/guide.tex` l. 1415-1460;
  `rounds/R8/panel/answer_opus.md` l. 105-125; `rounds/R9/IDEAS.md` U4, U5, I5, I24, U2, U12; `rounds/R10/IDEAS.md` I10.

## Recommendation

**Launch, with a changed brief.** The question is not walled as a whole, but its first part (a sign or definiteness of
the five functionals or of a fixed combination) is answered negatively by the first test, in the same way M56 answered
it for det S; a lane built around that search would repeat M56 with other functions (K66). What remains open and is
genuinely real: (1) the scope reduction to D_ell (a real semi-algebraic restriction that no complex computation can
see; to be checked, then used: does anything change on D_ell, e.g. ellipticity of X39's mixed operator?); (2) the
isotropy audit (does any mechanism of (i) involve a positive definite form? if none, that is the evidence "over R no
easier than over C"); (3) U4 / E_T(R) as a bounded probe with M56's tools; (4) the real picture of the cover (counts,
sheets, scaling) as far as it explains (1)-(3). Given up against the question: the search for a sign of the five
functionals or of their combinations as the lane's main target (dead at the first test; any surviving form is a
Positivstellensatz certificate, which the panel rejected); I24 and U5 stay optional side questions (I24 is a mod-p
census, which the user ranks below exploration; U5 cannot be decided over R).
