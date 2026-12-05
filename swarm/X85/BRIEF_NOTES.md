# X85 brief notes (brief writer, 5 Dec)

**Closest earlier work.**
- X73 (vacuum, M126's chart): the constant-curvature theorem [90f798f4], ACCEPTED. It proves algebraicity at level 4
  and then excludes the places over x = infinity, with level 5 needed on the bounded-ratio faces.
  Files: `swarm/X73/constant_curvature.md`, `constant_curvature_certificate.py`, `review/cc_indep.py`.
- M141 (pressure, M23's chart): the helical case (kappa and T constant) is a 3-dimensional level-4 family that dies at
  level 5. ACCEPTED, with no symmetry needed (`swarm/M141/REVIEW.md`, verdicts 1, 2, 8; `lane/engine_hel.py`,
  `helical_level5.py`, `review/hel_direct.py`). M141's symmetric censuses at p = 11 and 13 have no constant-curvature
  leftover outside that family (CLAIM per prime, symmetric only).
- X82: on analytic Euclidean filled tubes with a closed elliptic axis, Killing iff kappa and Hess Psi(N, L) are
  constant; open questions 4 and 5 ask for this theorem.
- Not solved anywhere. No lane or graph fact treats constant curvature with varying torsion with pressure.

**What is new.**
- The varying-torsion case with pressure, at all constants and without symmetry.
- P5's structural question (level 5 with pressure as first integrals of the level-<=4 flow), at least on this class.

**First test** (exact, about 30 s of computation in total; `swarm/X85/brief/`, outputs in `runs/`).
- **The constant-curvature reduction is small.** M141's reduced system on constant curvature becomes a flow on
  (P, T, T') with T'' of 40 terms and two level-4 relations: R1 (268 terms) and R2 (1622 terms).
  - Control: M141's helical family satisfies all three identically at three points mod 10007. Perturbations break
    it.
- **Algebraicity holds uniformly in the constants.**
  - The weighted top forms have full T'-degree, and their resultant is (16188868197/8) k0^-6 P^22 T^12.
  - So T is algebraic over C(P) on every non-helical orbit, at every value of the constants.
- **Places over P = infinity: X73's vacuum polynomials reappear.**
  - Q2 gives (4a + 1)(a - 1) for 0 < a < 2, then R1 gives tau^2 + 1.
  - At a = 2, Q2 gives (mu - 1)^2 (40 mu^2 - 23 mu + 1) against R1's mu (mu - 1)^5.
  - a > 2 is excluded by Q2 alone.
  - So every face where T grows is excluded at level 4, except the complex isotropic sub-face T ~ +-iP.
- **Where the pressure constants enter.** On the bounded-T faces (a <= 0) they appear at top order.
  - At a = 0 they enter only through (k0, nu, I2, beta = 4 b20 - 2 b02 + pp).
  - The first resultant of the top-order conditions leaves one hypersurface in those four parameters, so the face
    survives top order on a set of codimension about 2.
- **The stratum S = 0** (T = +-iP identically, complex only) survives level 3 on three conditions.

**Likely failure point.** The bounded-T faces (a <= 0, T -> T* or T -> 0) and the isotropic cases (S -> 0 or S = 0).
- There the pressure constants enter at top order, or the reduced flow (which divides by T and S) degenerates.
- In vacuum the analogous faces needed level-5 rows with constant-free leading coefficients. With pressure, level 5
  brings seven new constants, against five in vacuum.
- If a positive-dimensional set of (k0, nu, I2, beta, ...) survives level 5 on a face, the lane stalls: level 6 is
  not built (EngineP lacks the order-5 sources). That set would still be an exact, small object: either a new
  candidate or a precise exceptional set.
- A second risk: a full symbolic level-5 engine does not fit 2 GB. A class-specialised engine (as EngineHel), with
  the orbit variables (P, T, T'), should fit, and the cluster is there.

**Recommendation: launch.** The first test shows the X73 route working at level 4 with the same mechanism, and it
names the faces left, each with few parameters.
- What success gives:
  - (CC_p) at all constants without symmetry;
  - with X82, [5c4e1065] reduced to the constancy of kappa alone (modulo X82 open question 5);
  - the first brick of a pressure (R5) by the X73/X75 chain.
- The critic's question:
  - **Where a counterexample still lives:** germs with non-constant curvature. That is the bulk of a pressure (R5),
    so the theorem alone removes one explicit class.
  - **What we learn:** the vacuum chain went on from this theorem to algebraic orbits [c398917b]. Item 2 (level 5 as
    first integrals with pressure) is what that chain needs next, which is why it is in the brief.
- What the brief changed against the problem as given:
  - It narrows the open case to T non-constant, since the helical case is ACCEPTED (M141).
  - It gives the faces already closed at level 4.
  - It asks for the structure item only as far as it fits, with (CC_p) first.
  - It adds the S = 0 and T = 0 strata explicitly, since the reduction divides by both.
