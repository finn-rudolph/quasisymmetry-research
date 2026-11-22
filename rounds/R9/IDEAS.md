Last updated 2026-11-22 09:22 by the R9 IDEAS cleanup agent (Claude Opus 5.5)

# Round 9: ideas and unexplained regularities (closed)

Format and policy: `rounds/template/IDEAS.md`, `rules/ORCH.md` ("A round's life", "Keeping the files clean"). The
round started from round 8's unfollowed ideas and unexplained observations (collected 20 Nov from `rounds/R8/panel/`,
the round-8 REVIEWs and `rounds/R8/RESULTS.md`; round 8 had no IDEAS.md); I7-I10 were written in
`rounds/R10/IDEAS.md` and stay there. Closed 22 Nov: every entry is tested (verdict and pointers), set aside (reason)
or carried over to round 10 (`rounds/R10/IDEAS.md`, same number; the entry there holds the text and its round-9
history).

## Ideas

### I1. Differentiate along the symmetry line before expanding stage 10 (source: `rounds/R8/panel/answer_astra.md` Sec. 4)

- Idea: carry first-order Taylor coefficients along the symmetry line through the stage-9 line calculation, so that
  the stage-10 obstruction appears in a smaller form than the full stage-10 expansion.
- State: tried by X39: partly: four of the five stage-10 functionals are d_x-lifts of stage-9 ones (all five on
  (5h+4s)(g-4h+4s) = 0; [[7ba570a5|Line and axis lifts of the frozen obstruction tower (X39)]]), but stage 10 takes
  no smaller form and nothing is decided. Details `swarm/X39/result.md`, `swarm/X39/REVIEW.md` verdicts 1-4, 10.

### I2. Stage-10 obstructions in the finite stage-9 algebra (source: `rounds/R8/panel/answer_astra.md` Sec. 3)

- Idea: on a fibre the stage-9 variety is finite; reduce the stage-10 polynomials in its quotient algebra, record the
  surviving dimension, and lift a short successful subset to an identity over Q.
- State: tried in parts (M51, M52, M63, M67's census): partly: the surviving dimension is 5 at every invariant
  stage-9 jet with h g s != 0 (M63, exact), and four constant-coefficient rows already have no common zero at any
  F_p-point tested (I24); the lift to a fibre identity over Q is set aside, as it decides one fibre only (K20; M43
  has the exact slice at p0). Details `swarm/M51/REVIEW.md` verdicts 4-5, `swarm/M63/REVIEW.md` verdicts 6, 9,
  `swarm/M67/PRIOR_ART.md`.

### I3. Tangent cone along the symmetric family (source: `rounds/R8/panel/answer_opus.md` Sec. 5)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`).

### I4. Generic fibre plus finitely many special lines for (AX)(i) (source: `swarm/M60/REVIEW.md`; `rounds/R8/RESULTS.md` Sec. 6)

- Idea: decide (AX)(i) over the generic point of a plane, then the finitely many special lines where that fails.
- State: tried by X38: partly worked: in a mod-p form (line certificates interpolated to a plane certificate, the
  residual closed by F4) it decided the plane h0 = 3 at stage 11 mod two 31-bit primes ([[97c10cc1|(AX)(i) at stage
  11 on the plane h0 = 3 (X38)]], CLAIM, about 100 core-h); stage 10, other planes and Q are open (I25, U13, carried
  over). Details `swarm/X38/result.md`, `swarm/X38/REVIEW.md` verdicts 4-11; method K67.

### I5. A stage-9 criterion with an explicit, small failure set (source: `swarm/M51/REVIEW.md`; `rounds/R8/RESULTS.md` Sec. 6)

- Idea: a criterion decidable at stage 9 that implies (i) and fails only on an explicit set, which is then closed at
  stage 10; M40's (R_A) was the candidate.
- State: tried by M63, M64, M65 and M67's census: did not work as a route: no criterion lighter than the five
  stage-10 functions on the stage-9 cover was found ((R_A) fails over R), and the subset whose failure set looks
  empty, the four constant-coefficient functions (I24), is as hard to prove as (i) (K63, K71). Details
  `swarm/M64/REVIEW.md` verdict 12 (count: k functions fail on a set of expected dimension 3 - k),
  `swarm/M65/REVIEW.md` verdicts 2, 4 and Errors 1 (real failures for k = 1-3), `swarm/M67/PRIOR_ART.md`.

### I6. M60's structural reduction (R1)-(R3) of the Q != 0 part of (AX)(i) (source: `swarm/M60/MISSION.md`, `result.md`)

- Idea: reduce the chart Q != 0 of CORE10 by structure (M60's criteria: (R1) to statements in two parameters, (R3) a
  lighter criterion with an explicit failure set) instead of by F4.
- State: set aside at the close: it names goals, not a mechanism, and round 9's structural lanes looked for exactly
  these: no grading or group action removes a parameter (`swarm/M64/REVIEW.md` verdict 10; R10 I9), and (R3) is I5.
  K71; `swarm/M60/PRIOR_ART.md`.

### I11. Chart AN of (ii-a) over the function field F_p(h0, g0) (source: `swarm/M52/result.md` Sec. 8, N1; `swarm/M52/REVIEW.md`)

- Idea: reconstruct the rational univariate representation of the stage-9 variety V9 over the generic point of the
  (h0, g0)-plane from point evaluations, show that the informative stage-10 rows have no common zero on it, and close
  the exceptional curves one by one.
- State: set aside by M61's prior-art check (measured; M61 not yet refereed): the representation has t-degree >= about
  675 on a generic line, so the plane needs >= 2.3 x 10^5 point evaluations, and one informative row's special curve
  has degree about 4000. `swarm/M61/PRIOR_ART.md` ("Reading of the I11 numbers"), `swarm/M61/result.md` Sec. 1
  item 11, Sec. 4 item 4.

### I12. Weighted F4 on (ii-a)'s chart AN (source: `swarm/M52/result.md` Sec. 8, N2)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`).

### I13. X37's first chart on more lines at stage 10, with time (source: `swarm/M52/REVIEW.md` verdict 13)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`).

### I14. Harmonised exact identity for the (AX0) pipelines (source: `swarm/M62/result.md` Sec. 11; `swarm/M62/REVIEW.md`)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`).

### I15. Axis-derivative tower of the essential conditions (source: `swarm/M63/result.md` Sec. 10, I-a)

- Idea: read the five stage-10 functions as axis derivatives of one essential condition per stage 5-9; if these
  close up as an ODE system along the axis, (i) becomes a statement about that system.
- State: tried by X39: did not work as posed: there is no invariant obstruction at stages 6-8, and the tower closes
  only in a frozen sense (finitely generated over constant-coefficient operators off h = s, not on h = s;
  [[97381efd|Finite generation of the frozen obstruction tower, and its failure on h = s (X39)]]), which decides
  nothing. Details `swarm/X39/PRIOR_ART.md`, `swarm/X39/result.md`, `swarm/X39/REVIEW.md` verdicts 4-10.

### I16. The obstruction count at general (non-invariant) axis jets (source: `swarm/M63/result.md` Sec. 10, I-b)

- Idea: check M63's bookkeeping at general axis-type jets (predicted stage-10 cokernel 14 = 5 invariant + 9 odd) and
  carry the structure to (AXG_10) / (A*_10).
- State: tried by M66: worked for the structure, no decision: the count holds and the obstruction is named (nine
  fibre directions with complex pivots, 14 functionals, stage L+1 the prolongation of stage L along the re-centring
  vector at every axis-type jet; [[c437be02|General re-centring identity at axis-type jets (M66)]],
  [[eed8cb38|Stage-10 obstruction at general axis-type jets: nine directions, complex pivots, 14 functionals
  (M66)]]); the premise was mis-posed, since Theorem G needs (AXG'_10), which contains no invariant jet (K5). Details
  `swarm/M66/result.md`, `swarm/M66/REVIEW.md` verdicts 1-6, 12.

### I17. (ii-a) without the row c17 and without nr2-pivots (source: `swarm/M63/result.md` Sec. 7, 10, I-c)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`; merged there with the line test M67 proposed for (i)).

### I18. The (transversal degree, z-exponent) bigrading as elimination weights (source: `swarm/M63/result.md` Sec. 10, I-d)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`).

### I19. U3 test: CORE10's pivots against the jet-side leading coefficients (source: `swarm/M63/result.md` Sec. 10, I-e)

- Idea: check that CORE10's 18 pivot monomials are products of the leading coefficients of the fibre directions at
  stages 5-10.
- State: tried by M64: worked in the exponent-and-row form (as posed it is vacuous for monomials): every pivot is a
  single 2-jet block entry times earlier pivots over stripped guards ([[cf78fbd6|Source of CORE10's monomial pivots
  (M64)]]). Details `swarm/M64/REVIEW.md` verdicts 2, 4.

### I20. Transport of the obstruction on the actual stage-9 cover (source: `swarm/X39/result.md`, "Remaining work"; `swarm/X39/REVIEW.md`)

- Idea: keep X39's moving chart off a = 0 on actual stage-9 jets approaching the crossing; a transport that stays
  regular through a = 0 would be a new route to (i).
- State: tried by X40: did not work as a route, partly as explanation: every sheet of a smooth crossing fibre is a
  bounded limit of regular stage-9 jets ([[e6dbe69f|Bounded stage-9 continuation at smooth crossing fibres (X40)]],
  proved), so closure excludes nothing, and the image jump persists on an actual arc (U11). Follow-ups I26, I27
  (carried over). Details `swarm/X40/result.md`, `swarm/X40/REVIEW.md` verdicts 1-7, 11.

### I21. The potential E as an exporter (source: `swarm/M64/result.md` Sec. 9, J4; `swarm/M64/REVIEW.md`)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`).

### I22. Two charts instead of the guard line 8h0 + g0 = 0 for (ii-a) (source: `swarm/M64/result.md` Sec. 9, J1)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`).

### I23. (AX)(i) on h0 = 0 through its low-stage functions (source: `swarm/M64/result.md` Sec. 9, J2)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`).

### I24. A census of triples and quadruples of the five stage-10 functions (source: `swarm/M64/result.md` Sec. 9, J5)

- Idea: by M64's count, triples of the five functions vanish together on the stage-9 cover only over isolated
  parameter points and quadruples nowhere; an exhaustive F_p census tests this.
- State: tried by M67's prior-art check (no lane): worked as evidence: at the six primes 29-47 the quadruple
  core[5, 6, 8, 9] (= span F1..F4) has no common zero at any of 331 032 parameter points, with pair hits (about p per
  prime) and isolated triple hits as controls (CLAIM; evidence that (i) holds without the jet-dependent F5, never a
  proof). No lane: proving emptiness is the K63 elimination; M67's optional line test is carried in I17. Details
  `swarm/M67/PRIOR_ART.md`, `swarm/M67/prior/summary.txt`; outcome table `swarm/M65/REVIEW.md`, last section.

### I25. X38's plane route on further planes, at stage 10, or over F_p(h0) (source: `swarm/X38/REVIEW.md`, Open ends)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`).

### I26. The prescribed contact derivative on the smooth stage-9 family (source: `swarm/X40/result.md` Sec. 7 item 4; `swarm/X40/REVIEW.md`)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`).

### I27. Full-jet closure at singular crossing fibres (source: `swarm/X40/result.md` Sec. 7 item 5; `swarm/X40/REVIEW.md` verdict 2)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`).

### I28. (i) on the non-rigid surface H as four collinearity conditions (source: `swarm/M65/result.md` Sec. 4.4, 7 N1; `swarm/M65/REVIEW.md` verdict 6)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`).

### I29. Certified real exclusion of stage-10 jets on compact boxes of D_ell (source: `swarm/M65/result.md` Sec. 7 N2)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`).

### I30. Isotropy audit of the general family (source: `swarm/M65/result.md` Sec. 2.2, 7 N3, N4; `swarm/M65/REVIEW.md` verdict 8)

- Idea: in the general family ((AXG'_L), (A*_L), M36's Y') the pivots are genuine complex numbers: is Y' attached to
  an isotropic cone over C, and is Y'(R) only the pitchfork branch through H_R? (N4: does the cover or do the five
  functions simplify in the second conformal structure that the flux form defines on D_ell?)
- State: tried by M66: partly: the general pivots are W0, sigma = u11 + i s2, eta = -P + i h and sigma eta (exact),
  over R the structure degenerates only on S = 0, eta = 0, W0 = 0, and Y'-type branches leave the invariant family at
  real points of H (numerical), but whether Y'(R) is only that branch is undecided (carried over as I31). N4 was not
  tried and is set aside: no real mechanism inside D_ell (K66). Details `swarm/M66/result.md` Sec. 3, 5;
  `swarm/M66/REVIEW.md` verdicts 3, 9-11.

### I31. Y' from H, exactly: certify the pitchfork (source: `swarm/M66/result.md` Sec. 5.2-5.3, 9 J7; `swarm/M66/REVIEW.md` verdicts 9-10)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`).

### I32. Certified exclusion on boxes of Y' with the odd weight (source: `swarm/M66/result.md` Sec. 4.2, 6.3, 9 J2, J5; `swarm/M66/REVIEW.md` verdicts 6, 12)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`).

### I33. The odd constant-coefficient towers as a filter (source: `swarm/M66/result.md` Sec. 2.5, 9 J3)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`).

## Unexplained regularities (ledger)

### U1. Stage 10 is generated by few functions over the stage-9 ideal (source: `swarm/M51/REVIEW.md` verdicts 4-5; `swarm/M52/result.md` Sec. 7 item 4, O1)

- Observation: (AX)(i): exact identities among CORE10's stage-10 rows (core[14] = (2h0 - g0) core[2] and two more;
  ACCEPTED), and 7 of the 14 stage-10 polynomials lie in I_9, the other 7 having rank 5 modulo I_9 (CLAIM, M51, M50).
  (ii-a): 6 of the 13 stage-10 rows of M52's chart AN vanish on the stage-9 variety V9 (CLAIM).
- Why it matters: stage 10 might be replaced by a few explicit functions on the stage-9 variety.
- State: explained by M63: the rank 5 is the cokernel of the triangular invariant stage-10 system at every invariant
  stage-9 jet with h g s != 0, with five explicit functionals ([[f306189d|Stage-10 obstruction at invariant crossing
  jets: five functionals (M63)]]; `swarm/M63/REVIEW.md` verdicts 1-7, exact); it decides nothing (K71). Not carried
  over: which of CORE10's rows are redundant and the affine factors of the identities are export-level details that
  no decision needs (M64's syzygy accounts for the rank: `swarm/M64/REVIEW.md` verdict 5, Errors 3). This was also
  R10 I7.

### U2. Stage 9 fails on exceptional sets (points, curves), stage 10 repairs it, again and again (source: `knowledge/` K7; `swarm/M52/result.md` O3)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`; merged there with R10 I8).

### U3. Pivots are constants times products of a few fixed forms (source: `knowledge/` K42, K59; `swarm/M50/REVIEW.md`; `swarm/M52/result.md` O2)

- Observation: in the top-down eliminations every pivot is a constant times a monomial in the parameters (CORE10's 18
  pivots in h0, g0, s0; M48's in h, s, g_1) or in a few fixed linear forms (M52: h0, g0, 8h0 + g0); in M52's (ii-a)
  core the non-unit coefficient factors are affine in s1.
- Why it matters: such pivots usually come from a grading or a group action, which could remove a parameter.
- State: explained for CORE10 by M64 (exact): a parameter-free dictionary between the line unknowns and M63's fibre
  directions makes each stage's block triangular with single 2-jet leading entries, and every CORE10 pivot is such
  an entry times earlier pivots over stripped guards ([[892a2711|Dictionary between M31's line rows and the jet-side
  fibre columns, stages 5-11 (M64)]], [[cf78fbd6|Source of CORE10's monomial pivots (M64)]]); no group action, no
  parameter reduction; M52's N17 is Omega_0 ([[c6e4bc52|CORE10's and M52's stage-10 rows as jet functionals
  (M63)]]). Details `swarm/M64/REVIEW.md` verdicts 2-4, 8, 10; this was also R10 I9. The unexplained rest (M52's
  factor L and the other s1-affine factors) is carried over to round 10 (`rounds/R10/IDEAS.md`).

### U4. Real zeros of det S where stage 10 still excludes the jet (source: `swarm/M56/REVIEW.md`)

- Observation: det S vanishes at real invariant stage-9 jets of (i) on (h, g) = (1, 6) (certified), yet v is not in
  Pi there, so M40 Theorem 2 still excludes them at stage 10.
- Why it matters: it separates transversal rigidity (false over R) from the condition (R_A).
- State: explained by M65: det S = 0 with v not in Pi is the generic point of the real surface H, and (R_A) itself
  fails on a real curve E_T(R) in D_ell, at whose certified point stage 10 still excludes the jet ([[45dd7b17|(R_A)
  over R]], [[13aaadad|Stage 10 excludes the real E_T jet (M65)]]; `swarm/M65/REVIEW.md` verdicts 4-5). The reading
  of (R_A) as four collinearity conditions on H is heuristic and carried over as I28. This answers the first half of
  R10 I10.

### U5. No exceptional F_p-point at any prime tested (source: `swarm/M41/REVIEW.md`, `result.md`)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`; merged there with the second half of R10 I10).

### U6. Two low conditions are multiples of the first one (source: `swarm/M62/result.md` Sec. 10; `swarm/M62/REVIEW.md` verdict 7)

- Observation: in every symbolic export of (i), (ii-a), (ii-b), D[1,1,0] = h0 D[0,0,1] and D[0,3,0] = (8h0 - g0)
  D[0,0,1] exactly ([[383be15b|D[1,1,0] and D[0,3,0] are multiples of D[0,0,1] (M62)]]).
- Why it matters: the low stages carry fewer independent conditions than labels.
- State: explained by M64: the degree-1 and degree-2 parts of the syzygy between T and D, which makes about half of
  the raw rows of every stage redundant modulo the lower stages ([[d3987f71|T and D as residuals of the slaved field
  u = N/W, and their syzygy (M64)]]; `swarm/M64/REVIEW.md` verdict 5).

### U7. Repeated factors of the triangular structure (source: `swarm/M63/result.md` Sec. 9-10; `swarm/M63/REVIEW.md`)

- Observation: the non-harmonic parts of the stage-L fibre columns carry the factors 2(h+2s) and 12(h+2s) at every
  stage, the third-generation pivot is (8/3) h s, and the direction F8 is invisible.
- State: partly explained: the factors recur at every stage L >= 9 ([[eaaacfba|Fibre image at invariant crossing
  jets, every stage L >= 9 (X39)]]); they are the invariant trace of one shear with vector lambda = eta + 2 sigma,
  and F8 is the invariant member of the invisible pair G(nu c) - SH(sigma c) (M66, exact; `swarm/M66/REVIEW.md`
  verdicts 3, 5); M64 found no hand derivation (`swarm/M64/REVIEW.md` verdicts 3, 10). The open part (why lambda, a
  derivation) is merged into U17, carried over to round 10 (`rounds/R10/IDEAS.md`).

### U8. Many degenerate stage-9 fibres at small primes (source: `swarm/M63/result.md` Sec. 8; `swarm/M63/runs/e6_census_p43.txt`)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`).

### U9. The transfer plane 5h + 4s = 0 (source: `swarm/X39/structure.md` Sec. 3, 5; `swarm/X39/REVIEW.md` verdicts 1, 3)

- Observation: at invariant crossing jets with h g s != 0, on 5h + 4s = 0 every d_x, d_xx and d_yy lift of the frozen
  obstruction tower transfers ([[7ba570a5|Line and axis lifts of the frozen obstruction tower (X39)]]); the plane is
  no CORE10 guard and no stage-9 drop plane.
- State: partly answered: the plane is not special for the stage-9 cover at the one point tested (X40: no resonance
  of the level-1/3 block, a reduced fibre with 536 sheets at (4, 3, -5) mod 65521, CLAIM; `swarm/X40/REVIEW.md`
  verdicts 2, 8), and it is the invariant trace of the complex factor 5 eta + 4 sigma (M66, exact;
  `swarm/M66/REVIEW.md` verdict 5); "9 zeta' = 5 R_d" is no meaning (`swarm/X39/REVIEW.md`, Errors 2). The open part
  (why this factor) is merged into U17, carried over to round 10 (`rounds/R10/IDEAS.md`).

### U10. h = s three times (source: `swarm/X39/plane_audit.md`; `swarm/X39/REVIEW.md` verdicts 6, 14)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`).

### U11. Off the crossing the obstruction quotient tends to the zero-strain one (source: `swarm/X39/moving_audit.md` Sec. 9; `swarm/X39/REVIEW.md` verdict 13)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`).

### U12. Five free low unknowns against five level-5 equations (source: `swarm/M64/result.md` Sec. 6.3, 9; `swarm/M64/REVIEW.md` verdict 11)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`).

### U13. Two certificate orders share the conic 48 g0 s0 = (g0 - 24)(g0 + 42) on h0 = 3 (source: `swarm/X38/result.md`, `quadric_records.md`; `swarm/X38/REVIEW.md` verdicts 7, 13)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`).

### U14. Small stage-10 rows and sensitive sheets at non-rigid real jets (source: `swarm/M65/result.md` Sec. 7 O4, O5)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`).

### U15. The real non-rigid curves on h = 1 reach s = 0 (source: `swarm/M65/result.md` Sec. 7 O1-O3)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`).

### U16. On eta = 0 two new directions restore the filtration (source: `swarm/M66/result.md` Sec. 3, 9 O3; `swarm/M66/runs/d1_strata.txt`, `d2_eta0.txt`)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`).

### U17. The shear vector lambda = eta + 2 sigma and the factor 5 eta + 4 sigma (source: `swarm/M66/result.md` Sec. 2.4, 9 O1, O2, J6)

- State: carried over to round 10 (`rounds/R10/IDEAS.md`; with the open parts of U7 and U9).
