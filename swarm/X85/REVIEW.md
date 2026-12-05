# X85 review

Referee: Claude Opus 5.5, 5 Dec 00:50-01:20, cores 8-11, 2 GB. Read: `BRIEF.md`, `BRIEF_NOTES.md`, `result.md`,
`NOTES.md`, `constant_curvature.md`, `level5_structure.md`, every script of the lane, and the inputs it names
(`swarm/M23/theorem.md` Sec. 0-3 and 6, `swarm/X28/theorem.md`, `swarm/M141/lane/engine_hel.py`,
`swarm/M141/review/hel_direct.py`, X82 and M141 reviews, X31 `result.md`).

**Independent derivation.** The lane's two exporters (X28's recurrence through M141's `EngineHel`, and its own
`boozer_direct.py`) share one ring, one derivation and the coefficient extraction (`cc_jets.py`). I wrote a third
exporter from the five Boozer equations, importing nothing from the lane, M141 or M23
(`review/indep_rows.py`). Different jet variables: sigma and the torsion jets tau^(j), not P and T. I derived the
first-order Riccati equation with current from [E2]_2 (it comes out as (k^2/2)(sigma' + nu(1 + sigma^2 + k^-4) +
2(tau - I2)k^-2)). I also derived G2 and G4 from the theta-means of E5, and the X28 response -nu d n(n-1)/(n+1) of
c1 to f_n (n = 2, 3, 4). I re-derived E5 itself by hand from J x B = grad p in Boozer form. The six rows Q2, C3, Q3,
C42, C43, Q4 are **identical** to the lane's as exact polynomials, with all 18 constants, k and nu symbolic
(`review/compare_rows.txt`). All the decisive deductions were then recomputed from my rows with my own face,
series and elimination code (`review/indep_faces.py`). The conic is decided by a Groebner basis rather than by the
lane's linear elimination. The level-5 matrix was derived separately for variable curvature (`review/indep_level5.py`).
Runs and times: `review/timings.txt`; everything takes 2 s or less. The lane's two certificates reproduce their
transcripts exactly (`review/rerun_cc_certificate.txt`, `review/rerun_rank_certificate.txt`).

## Verdicts

**1. (CC_p).** Statement: on X28's phi-independent particular beta branch (Theorem B: I0 = 0, beta independent of
s with zero theta-mean), with B0 = eta = 1, arclength s and nu != 0, every germ satisfying levels <= 5 whose axis has
constant curvature kappa = k != 0 on an arc is Killing. This holds for complex data (holomorphic germs, complex
constants) and real data, at all 18 profile constants, with no symmetry and with arbitrary torsion. T = 0 and
P^2 + T^2 = 0 are included. Levels used: Riccati, Q2, C3, Q3, and Q4 only on the bounded-T face; C42 and C43 are not
used. **ACCEPTED** (exact). I read the proof line by line, re-derived the rows independently, and recomputed every
step below in my own code:
- (a) **Algebraicity**, from Q2 and C3. The coefficient of T'' in Q2 is (8/3)T. R = C3 reduced by the Q2 flow has
  U-degree 3, and DR has U-degree 4. Their top forms at weights (x, T, U) = (1, 1/2, 3/2) are free of the constants:
  -3v^3 + 13v^2 - 28v + 9 and (30v^4 - 129v^3 + 229v^2 - 264v + 44)/2. Their resultant is -1538193267/8. The graded
  Sylvester argument applies, so T is algebraic over C(x) at every value of the constants.
- (b) **Growing T at a pole of x.** My envelope check confirms that the top set is uniform on each open interval.
  - 0 < a < 2: the face is H^2(a-1)(4a+1)/2. At a = 1, R/x^5 -> -9H(H^2+1).
  - a = 2: the face is k^4(mu-1)^2(40mu^2 - 23mu + 1)/(16nu^2), against R/x^8 -> -31k^6 mu(mu-1)^3/(16nu^3). Both
    hold also at mu = 0.
  - a > 2: the top of T*acc is -U^2 alone.
  - Poles of T over finite x: again -U^2 alone.
  So the only growth left is T = Jx + o(x), J^2 = -1.
- (c) **Bounded T**, the only use of level 5. In the undivided rows, with weight j on D^jT, the top weights are 6
  and 10. The limits are A3 = 13k^2 I2 - 14k^2 T* - 37nu and A4 = -91k^2 I2 + 98k^2 T* - 61nu, with no level-5
  constant at the top. So 7A3 + A4 = -320nu != 0, including T* = 0 and T identically 0. A3 is M141's R0, so the
  identity is consistent with M141's family.
- (d) **Isotropic direction.** In Q2 with T = Jx + h, the maximal base weight for each h-degree is {0: 2, 1: 3,
  2: 2, 3: 0}. On -1 < t < 1 the face is (4/3)JH(t-1)(2t+3) != 0. Hence h = O(1/x), x^2 + T^2 is bounded at every
  pole of x and regular elsewhere, so it is a constant A on the smooth projective model.
- (e) **The conic, including A = 0.** I took the Laurent coefficients at a pole from my own series: S_j = Q^(1+j)T_j
  with S_(j+1) = (1 + c0 Q^2 + cQ S_0)((1+j)S_j - Q S_j'). The lane's displayed values for [x^2]Q2, [x]Q2, [x^3]C3
  and [x^-2]Q2 agree exactly. Over Q(i), the five raw coefficients [x^2]Q2, [x]Q2, [x^-2]Q2, [x^3]C3 and [x^4]Q3,
  with k nu != 0 imposed, generate the unit ideal: the Groebner basis is [1]. Unknowns: A, I2, b20, b02, pp, b11.
- (f) The global steps are sound:
  - Rows are identities in the function field with D = (Dx)d/dx.
  - Every place over finite x or x = infinity is classified.
  - Constant x forces constant T through (K) (c = 2nu/k^2 != 0), which gives a Killing germ.
  - The proof needs only a smooth arc: the reduced ODE is analytic where Dx T != 0.
  Files: `constant_curvature.md`, `cc_certificate.py`, `review/indep_rows.py`, `review/indep_faces.py`.
  Missing: nothing.

**2. Level-5 coefficient matrix, variable curvature** (`level5_structure.md`, "The matrix"). Statement, for any germ
of levels <= 4 with k nu != 0 (no symmetry): the new-constant parts of C42, C43 and Q4 are M1/(5nu h), M2/(5nu h)
and M3/(5h), with the displayed M1, M2, M3 in (a, b, c, d, e, r). The j4 column is zero, and the (a, b, e) minor is
-1080 nu^6. **ACCEPTED** (exact).
- My own variation computation, `review/indep_level5.py`: the full sources are computed with all lower constants
  symbolic, and their part linear in the new constants is taken. It reproduces the lane's intermediate claims:
  - dG4 = -pp2/4;
  - d beta_3 = -2 pp2 q v/nu;
  - dZ4 = 0, dX4 = a(dB4 + pp2 q^2/4);
  - f_4 enters only c0 and c1.
- The X28 ODE form with f = 0 equals (n-1) nu c0 after f.
- M1, M2, M3 and the second form of L_a hold identically in kappa-jets.
- On constant curvature the new-constant parts of my full rows equal the same matrix (`review/delta_cc_check.py`).

**3. Orbit ranks** (table in `level5_structure.md`). The ranks are 3 at fixed points and 6 for constant k with P
moving. With k moving they are 6 when both slopes u +- i nu h move, and 5 when one of them is constant. **ACCEPTED**.
I checked every case by hand:
- The constant-k reduction gives K = -(15nu^2/2 + 7h + 2h^3 + 2hG/nu^2), and constant G is excluded by mu = 3/2 in
  40mu^2 - 23mu + 1.
- The distinct-root case gives the u-coefficient -15(4v0 + v1^2)d/(2nu).
- The stationary-slope kernel: the Du, u^2 and u terms cancel, which leaves e = (lambda^5/nu^5 +
  5lambda^3/(2nu^3))d.

The rank-5 line is conditional: no variable-curvature level-<=4 orbit with a stationary complex slope is known (the
lane says so). Real moving orbits always have rank 6.

**4. Rational recovery** ("Rational recovery"). On a chart where the reduced level-<=4 flow is rational, level 5 is
equivalent, on a full-rank subarc, to constancy of r* rational functions of the lower state (r* = 6, 5 or 3), with
explicit formulas on moving constant curvature (guards Dx != 0, G' != 0). **ACCEPTED**.
- The row-space argument is standard and correct: a D-stable subspace has a constant reduced-echelon basis, and
  three derivatives suffice.
- I checked the constant-curvature formulas by hand. The coefficient of r after eliminating a is K, and K' =
  -(2h/nu^2)G'.
- The lane's symbolic check (`rank_certificate.py`, `recovery()`) reproduces.
- These are first integrals in the sense of [d5aef20e]: Phi constant along the orbit iff level 5, not invariants of
  the flow.

**5. Tube corollary** (`constant_curvature.md`, last section; `result.md`). With X82 verdict 4: for an analytic
Euclidean full-profile tube with a closed elliptic axis, the area criterion reduces to constancy of kappa on an arc,
provided the tube's normalized germ lies on X28's particular branch with eta nu != 0. **ACCEPTED as a conditional
statement**: (CC_p) gives Killing, hence constant sigma, which is X82's second function up to a constant. The
condition is X82's open question 5, and it is not checked. eta != 0 and nu != 0 should be stated with it (see
Errors).

**6. Sharpness.** Level 4 does not suffice, because of M141's 3-dimensional helical family (M141 REVIEW, verdicts 1,
2, 8, ACCEPTED). **ACCEPTED.**

**7. Remark: (R5) fails with pressure** (`result.md`, `constant_curvature.md` last paragraph). There is a real,
non-closing, non-Killing germ of levels <= 5 with varying curvature: X31's unique physical point on its new
component, which passes X31's "fourth order" (= level 5 here) and fails level 6. **Accepted in outline**, as a
citation of [1c5c866f]; its fourth-order decision rests on the characterisation H = 0, accepted in outline there.
M23 Theorem 7's real curves F4 = D4 = 0 on the zero-quadrupole class are a second source, also accepted in outline.
Their orbits are algebraic.

## Errors and overstatements

No mathematical error found. The statements are as scoped as the proofs. Minor points:
- `constant_curvature.md`, last section ("For an analytic Euclidean full-profile tube..."), and `result.md`
  paragraph 4: the tube corollary also needs eta != 0 and nu != 0 for the tube's germ. "Normalized germ lies on this
  branch" implies this, but the graph text should say it. The Hessian computation (-b/d = -sigma) is correct but not
  needed: (CC_p) already gives Killing on the germ.
- `level5_structure.md`, title and opening: "level 5 as rational functions constant along an orbit". Correct. As in
  [d5aef20e], these are not first integrals of the level-<=4 flow; they are constant exactly on level-5 orbits.
- The brief (`BRIEF.md`, "If it succeeds") says "A pressure (R5) then holds iff every germ of levels <= 5 has
  constant curvature". This is true but vacuous: the right side is false by [1c5c866f] (verdict 7). The lane noticed
  this; the brief did not. See Important.

## Relation to the graph

M141's helical result and X82's results are not yet in the graph (round 16 not merged). I cite their reviews.

**(CC_p): new.** It is the pressure analogue of [90f798f4]. It contains the level-5 part of M141's helical result,
as [90f798f4] contains [828a3af9]'s. Proposed fact:
- Title: "(R5_p) for constant curvature: germs of levels <= 5 with pressure and constant curvature are Killing
  (X85)". Group with the pressure near-axis facts (next to [1c5c866f], [e9ddaa30]); kind theorem; status proved.
- Statement: In X28's near-axis hierarchy with pressure and current (Theorem B, on the phi-independent particular
  beta branch; I0 = 0), with B0 = eta = 1, arclength s and nu != 0, every germ satisfying levels <= 5 (the Riccati
  equation, Q2, C3, Q3, C42, C43, Q4) whose axis has constant curvature kappa = k != 0 on an arc is Killing (kappa,
  tau, sigma constant). It holds at all profile constants, with no stellarator symmetry, for complex and for real
  data, with arbitrary torsion, including T = tau - I2 + nu/k^2 = 0 and P^2 + T^2 = 0. Only Q2, C3, Q3 and Q4 are
  used. Q4 is used only where T stays bounded at a pole of P = -nu sigma; that step is 7A3 + A4 = -320nu, with A3 and
  A4 the bounded limits of Q3/P^6 and Q4/P^10. Level 4 is not enough: M141's helical family (M141 REVIEW, verdicts
  1, 2, 8) has constant curvature.
- Evidence: [exact | ACCEPTED] (X85 REVIEW, verdict 1).
  - Proof: algebraicity of T over C(P) at level 4 (top-form resultant -1538193267/8); every place classified; the
    only growth left, T ~ +-iP, forces P^2 + T^2 constant (a regular function on the projective curve); no such conic
    passes level 4.
  - Independent re-derivation: the referee's own E1-E5 exporter in the variables (sigma, tau^(j)) gives rows
    identical to the lane's two exporters. All face, series and conic computations were redone in the referee's own
    code, and the conic was decided by a Groebner basis [1] over Q(i) with k nu != 0.
  - Files: `swarm/X85/constant_curvature.md`, `swarm/X85/cc_certificate.py`, `swarm/X85/cc_certificate.txt`,
    `swarm/X85/review/indep_rows.py`, `swarm/X85/review/indep_faces.py`, `swarm/X85/review/indep_faces.txt`,
    `swarm/X85/review/compare_rows.txt`.
- Note: With X82 (REVIEW, verdict 4), on an analytic Euclidean full-profile tube with a closed elliptic axis whose
  germ lies on this branch with eta nu != 0, the area condition [5c4e1065] reduces to constancy of kappa on an arc
  (X85 REVIEW, verdict 5; the branch condition is X82's open question 5).

**Level-5 structure with pressure: new.** It is the pressure analogue of [d5aef20e], and holds for variable
curvature too. Proposed fact:
- Title: "Level 5 with pressure: the new-constant matrix, orbit ranks, and level 5 as constancy of rational
  functions (X85)". Status proved.
- Statement: on X28's particular beta branch with B0 = eta = 1, kappa nu != 0 and no symmetry, the level-5 rows C42,
  C43, Q4 are affine in the seven new constants. In the coordinates a = e40 - e22/4 + pp2/8, b = e31 - 2e13/3, c =
  8e22 - 12e04 + pp2, d = e13, e = e22, r = pp2, their new-constant parts are, with h = kappa^-2, u = -nu sigma and
  v = u^2 + nu^2 h^2:
  - (5nu h) dC42 = 24nu^2 a + 18nu u b + v c - 2h r;
  - (5nu h) dC43 = 3nu^2 b + (2/3)nu u c + 5v d;
  - (5h) dQ4 = 12(8nu h T - nu^2 - 2v) a + (18/nu)(Dv/2 - uv) b - 15nu^2 e - (15nu^2/2 + 6h) r;
  - j4 does not enter.

  Ranks:
  - The pointwise rank is 3.
  - Along a level-<=4 orbit, the rank in the new constants is 3 at fixed points, and 6 on every moving orbit except
    one case: variable curvature with u + i nu h or u - i nu h constant, where it is 5 (complex only; no such orbit is
    known).
  - On a chart where the reduced level-<=4 flow is rational, level 5 holds on a full-rank subarc iff a vector of 6
    (5, 3) rational functions of the lower state is constant. The vector is explicit on moving constant curvature.
- Evidence: [exact | ACCEPTED] (X85 REVIEW, verdicts 2-4).
  - The matrix was re-derived by the referee from E1-E5 for variable curvature (`review/indep_level5.py`) and on the
    full constant-curvature rows (`review/delta_cc_check.py`).
  - The rank cases and the recovery were checked by hand. The lane's `rank_certificate.py` reproduces.
  - Files: `swarm/X85/level5_structure.md`, `swarm/X85/level5_matrix.py`, `swarm/X85/rank_certificate.py`,
    `swarm/X85/rank_certificate.txt`, `swarm/X85/review/indep_level5.txt`.

**Note to [1c5c866f]** (no change of status): the unique physical point of X31's component that passes fourth order
is a real non-Killing germ of levels <= 5 with varying curvature. So the pressure analogue of (R5) [4033d044] is
false at level 5, and any pressure rigidity statement for germs needs level >= 6 (X85 REVIEW, verdict 7).

No fact is contradicted.

## Open questions

1. **(R6_p).** Is every germ of levels <= 6 of X28's pressure hierarchy (particular branch, eta nu != 0) Killing?
   Level 5 is not enough ([1c5c866f]; M23 Theorem 7). The known level-5 counterexamples have varying curvature and
   algebraic orbits, so the pressure analogue of [c398917b] also fails at level 5. Does it hold at level 6?
2. **The rank-5 stratum.** Does a variable-curvature (complex) level-<=4 orbit exist with u + i nu h or u - i nu h
   constant? The lane's first test: substitute the linear slope relation into Q2, C3, Q3.
3. **Level 6 with pressure.** What is the rank of the level-6 rows in the level-6 constants along orbits? Is level 6
   again "constancy of rational functions"?
4. **Other branches.** (CC_p) for resonant homogeneous beta modes, for nu = 0 and for eta = 0. These are outside the
   theorem.
5. X82's open question 5 (does every analytic full-profile tube lie on X28's particular branch?) is unchanged. It is
   what the tube corollary (verdict 5) needs.

## What it answers

- **The brief's item 1, (CC_p): answered in full.** It holds at all constants, over C, with no symmetry, at level 5,
  including the strata T = 0 and S = 0 that the brief named. The early failure test at the bounded-T face did not
  fail: level 5 closes it at its first coefficient, for all constants.
- **Item 2: answered on the scale asked.** The new-constant matrix is computed for variable curvature, the orbit
  ranks are classified, and level 5 is equivalent to constancy of explicit rational functions. The lane did not
  write out the zero-new-constant offsets f in general; they are rational on any rational chart, and the theorem does
  not need them in closed form.
- **Item 3: met.** The decisive identities had two internal derivations sharing a ring. This review adds a third,
  independent from the equations on.

**Premise check.** The brief describes success as "the first brick of a pressure (R5) by the X73/X75 chain". It also
says "a pressure (R5) then holds iff every germ of levels <= 5 has constant curvature". The graph already contains a
real non-Killing level-5 germ with varying curvature ([1c5c866f], X31). So pressure (R5) at level 5 is false, and so
is its algebraic-orbit version (M23 Theorem 7's G0 germs have algebraic orbits).
- The X73 -> X75 chain with pressure has to run at level 6.
- (CC_p) at level 5 is then stronger than such a chain needs. Its role changes: constant curvature is excluded
  already at level 5, so a level-6 chain only has to handle varying curvature.
- R16's STRATEGY P5 knew that M23's families die at level 6 and asked "level 5 or 6". The brief dropped that.
- X82's open question 5 should likewise read "a pressure analogue of (R6)".

**For the equilibrium problem.**
- On analytic tubes on the branch, [5c4e1065] reduces to "kappa constant on an arc" (verdict 5, conditional).
- A counterexample with pressure on this branch must have varying curvature on every arc.
- Places a counterexample can still live: varying curvature (where level-5 non-Killing germs exist); nu = 0, eta = 0,
  resonant beta branches; tubes off X28's branch; non-analytic fields.

## Tools and techniques

1. **Bounded places are decided by the Killing class.** In undivided rows, give D^jT weight j and P weight 1. At a
   pole of P where T stays bounded, each row's limit is the top P-coefficient of the same row on the helical class
   (T constant), evaluated at the limit value T*. One helical computation therefore decides every bounded place.
   This works for any algebraic-orbit argument where a quadrupole stays bounded at a pole of another; for example,
   the varying-curvature analysis at level 6 with pressure.
2. **A bounded combination forces an explicit curve.** When the face analysis leaves one growth direction (here T ~
   +-iP), and some polynomial (here P^2 + T^2) is bounded at every pole and regular elsewhere, it is constant on the
   projective curve. The orbit then lies on an explicit curve (the conic), decided by finitely many Laurent
   coefficients. This replaces an unbounded Puiseux search at a degenerate place. It may help in vacuum where X73/X75
   left complex strata (K Kb = 0, one-sided Q = 0; [c398917b] notes), and wherever only an isotropic direction
   survives.
3. **The referee's exporter** `review/indep_rows.py` is a compact direct E1-E5 solver on a class.
   - It is about 350 lines, generic in the degree, and takes 2 s at level 5 on constant curvature.
   - Level 6 needs: B5, beta_4 from E5 at degree 4 (its mean fixes G6), I6, p_psi's q^2 coefficient, and S to degree 6.
   - A variation-only version (`review/indep_level5.py`) gives the matrix of the new constants of any level for
     variable curvature from V1 and dV_n alone. Full symbolic EngineP at order 4 does not fit 2 GB; this does.

## Important

- (CC_p) is ACCEPTED (exact; independent re-derivation from the equations on). So is the level-5 structure: the
  matrix for variable curvature, the orbit ranks, and the recovery.
- **Premise:** pressure (R5) is false at level 5. [1c5c866f] (X31) contains a real non-Killing level-5 germ with
  varying curvature and an algebraic orbit, and M23 Theorem 7 gives more. Any pressure rigidity chain for germs needs
  level >= 6. Read the brief's "first brick of a pressure (R5)" and X82's open question 5 at level 6. No accepted
  fact is wrong.

## Next steps

1. **Level 6 with pressure on classes** (repository lane, about 4 h, workstation).
   - Extend `review/indep_rows.py` to level 6 and validate it on the known level-6 failures (X31's point, M23's G0
     curves; [1c5c866f]).
   - Then compute the level-6 new-constant matrix and its orbit ranks by the variation method, for variable
     curvature (open question 3).
   - This is the base of any (R6_p).
2. **(R6_p) on algebraic orbits**, after 1: curvature poles and zeros on an algebraic orbit with pressure at level 6.
   This is the X73 [58f63063] / X75 [c398917b] route; (CC_p) closes its last step already at level 5. It is a
   multi-lane program, so start with the pole table only.
3. **X82's branch question** (already in Next lanes, the reading task beside the single-point test). It makes the
   tube corollary (verdict 5) unconditional.
4. Low priority: the rank-5 stratum (open question 2). It only changes the rank count on complex germs.
