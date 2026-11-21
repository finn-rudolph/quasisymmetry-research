Last updated 2026-11-21 12:00 by the referee of M63 (Claude Opus 5.5)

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
- State: open. Offered to M60 as optional; "not attempted" (`swarm/M60/result.md`). M63 did not compute it either and
  reads the invariant stage-10 obstruction as organised by d_z along the axis (z-exponent), not by d_x along the
  symmetry line (`swarm/M63/result.md` Sec. 5; heuristic).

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
- State: open. It was M42's optional item (B); not done (`swarm/M42/REVIEW.md` verdict 11).

### I4. Generic fibre plus finitely many special lines for (AX)(i) (source: `swarm/M60/REVIEW.md`; `rounds/R8/RESULTS.md` Sec. 6)

- Idea: decide (AX)(i) over the generic point of a plane (a certificate over the function field) and then the
  finitely many special lines where it can fail; the in-plane generic line is `[1]` in 9 s in a weighted order (M60).
- First test: the size of the certificate on one weighted line (K65 measurement).
- State: open.

### I5. A stage-9 criterion with an explicit, small failure set (source: `swarm/M51/REVIEW.md`; `rounds/R8/RESULTS.md` Sec. 6)

- Idea: a criterion decidable at stage 9 that implies (i) and fails only on an explicit set, which is then closed at
  stage 10. M40's (R_A) is a candidate; it failed once, at (1, 3, 39) mod 53.
- First test: none written down.
- State: open. M63: stage 10 itself is five explicit functions on the stage-9 cover, equivalent to stage 10 for
  h g s != 0 (failure set empty), but as hard to decide (none is a unit; K71). A smaller criterion was not found.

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
- State: open.

### I16. The obstruction count at general (non-invariant) axis jets (source: `swarm/M63/result.md` Sec. 10, I-b)

- Idea: the same bookkeeping predicts, at general axis-type stage-9 jets, 21 rows with z, 9 fibre directions of rank 7
  and a stage-10 cokernel of 14 (5 invariant + 9 odd), and 8 new functions at stage 9. A confirmed count would carry
  the structure to (AXG_10) / (A*_10) and to the pressure statements at stage 11.
- First test: drop the parity restriction in `swarm/M63/review/ref_engine.py` (exact, seconds) and compute the rank
  of the 9 fibre directions on the 21 z-rows; compare with M36's general jets or the odd rows of M40's engine.
- State: open.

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
- State: unexplained.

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
- State: unexplained for CORE10's pivots; a candidate source at the top stage (M63).

### U4. Real zeros of det S where stage 10 still excludes the jet (source: `swarm/M56/REVIEW.md`)

- Observation: det S vanishes at real invariant stage-9 jets of (i) on (h, g) = (1, 6) (two Krawczyk-certified zeros,
  about a dozen numerical crossings), yet there v is not in Pi, so M40 Theorem 2 still excludes them at stage 10.
- Why it matters: it separates transversal rigidity (false over R) from the condition (R_A) that actually holds;
  what (R_A) means geometrically is unknown.
- State: unexplained.

### U5. No exceptional F_p-point at any prime tested (source: `swarm/M41/REVIEW.md`, `result.md`)

- Observation: the stage-10 exceptional sets of (i) and (ii-a) have no F_p-point at any prime tested (F_p^2 at 25
  primes for (ii-a), F_p^3 at 11 primes for (i)), while positive controls were hit (CLAIM). Heuristic reading: no
  component defined over Q.
- Why it matters: either the sets are empty (what (AX) needs) or they have no rational structure; an explanation of
  which would say what kind of argument can close (i).
- State: unexplained.

### U6. Two low conditions are multiples of the first one (source: `swarm/M62/result.md` Sec. 10; `swarm/M62/REVIEW.md` verdict 7)

- Observation: in qexp's symbolic exports of (i), (ii-a), (ii-b) and in e50's (i) exports, the stage-6 condition
  D[1,1,0] = h0 D[0,0,1] and the stage-7 condition D[0,3,0] = (8h0 - g0) D[0,0,1] exactly ([[383be15b|D[1,1,0] and
  D[0,3,0] are multiples of D[0,0,1] (M62)]]). These factors are the "extra guard" 8h0 - g0 of M50's elimination and
  the rows qexp drops as duplicates at points.
- Why it matters: the low stages carry fewer independent conditions than labels; a structural reason (a symmetry of
  T and D at low order?) might predict which higher rows are redundant (U1) and where non-monomial factors appear (U3).
- State: unexplained.

### U7. Repeated factors of the triangular structure (source: `swarm/M63/result.md` Sec. 9-10; `swarm/M63/REVIEW.md`)

- Observation: in the stage-L columns of the fibre directions (L = 9, 10, 11; exact), the non-harmonic parts carry the
  same factors 2(h+2s) (K: z^1 rows against the z^2 pivot) and 12(h+2s) (X0: z^2 against z^3) at every stage. The
  third-generation pivot is (8/3) h s f_xxxy. The invisible direction F8 = (chi = (2h+s) f, u = s grad f),
  f = Im zeta^n, has no known meaning, and 2h + s = 0 is one of M40's degree-drop planes.
- Why it matters: a hand derivation of these factors would complete the proof of the structure by hand and might show
  a symmetry or normalisation behind F8.
- State: unexplained.

### U8. Many degenerate stage-9 fibres at small primes (source: `swarm/M63/result.md` Sec. 8; `swarm/M63/runs/e6_census_p43.txt`)

- Observation: 40 of 110 random F_43-points with h0 g0 s0 != 0 had a stage-9 fibre of vdim 535/534 or a non-reduced
  one (mod 47: 23 of 70). That is about a third, more than the four known drop planes give (about 4/p).
- Why it matters: censuses at small primes (K54) lose a third of their points, and the drop locus may be larger than
  known.
- State: unexplained (not looked into).
