Last updated 2026-12-01 by the brief writer of X59 (Claude Opus 5.5)

# X59 brief notes: the degenerate-axis problem (M126, open question 2)

Statement: `statements/degenerate_axis.md`. Dictionary and checks: `statements/degenerate_axis.dictionary.md`. The
brief contains the statement verbatim, so nothing has to be attached.

## Closest earlier work

- **M126** (`swarm/M126/lane/result.md` Sec. 7f; `swarm/M126/REVIEW.md` verdicts 17-22, open questions 2-3, next
  step 1).
  - M126 derived the small-W limit system (Props 7.10, 7.12(a)).
  - Its linearisation at the circle: first-order rigidity except at exceptional (a_F, nu); Prop 7.12(b), ACCEPTED.
  - The second-order obstruction there (Prop 7.14, ACCEPTED).
  - Theorem 12 (isolation of the circle under a frequency bound) and Theorem 13 (bounded fields on a tube), both
    accepted in outline.
  - Code: `small_w.py`, `thin_tube4.py`, `thin_tube6.py`, `nbhd_symbol.py`, `resonance_scan.py`.
- The graph has nothing on this system. Q8 [4b1dee36] is the related open question. Not solved.

## What is new in the problem

- **Reduction (exact, new).** M126's E2 and E3 follow from E1, the conservation law and J:
  - P2 + i P1 = -4u (p' + p^2) I';
  - u P3 + 4 Re P1 = 8u Im(p' + p^2) I' + 8 m u J.

  These are exact identities over Q (`brief/reduce.py`), confirmed independently at 50 digits on an explicit curve
  (`brief/check_statement.py`, V1). So the system is one conservation law (I constant) and one complex ODE
  (Phat = 0), affine in p'''' with coefficient 8u^2 conj(p). It is overdetermined by one real equation, not by four as
  the six equations of Prop 7.14 suggest. alpha_0 is eliminated by J, and W|_axis is normalised to 1 by a scaling and
  a reflection. That leaves 7 constants, and the polynomial has 129 terms with integer coefficients.
- **Helices solve it locally** (exact, V3), with a_F = a_G = d_FG = d_GG = a_FFF = 0. So the system has
  non-circular local solutions, and closedness must enter.
- **Hyperbolic form.** mu = m + iu satisfies mu' = -2iu p. This is M126's level-2 hyperbolic picture in the limit.

## First test

1. **The statement against M126's code** (`brief/check_statement.py`, about 1 min; all pass).
   - V1: on an explicit curve, at 50 digits, M126's E1, E2, E3 (from its `thin_tube4.py`) agree with the statement,
     and the two identities above hold.
   - V2: the statement linearised at the unit circle gives exactly M126's exceptional polynomial Q_nu(a_F^2), times
     512 nu^2. It is consistent at nu = 4, a_F^2 = 4 + 4/sqrt3, and inconsistent for a_G != 0 at random points.
   - V3: helices solve the system. V4: the circle condition.
2. **Local solutions away from circles** (float64, evidence).
   - Where p != 0, Phat = 0 is an ODE in (p, ..., p''', u, m). With the 7 constants that is 17 unknowns, up to scale.
     The constraints are I^(k)(0) = 0.
   - At helices the Jacobian of I^(1..K+1)(0) has rank exactly 8 for every K = 8, ..., 28 (`brief/helix_jac.log`).
     Its kernel is 9-dimensional: the 4-dimensional helix family plus 5 further first-order directions.
   - So the linearisation does not isolate the helices: there may be non-helical local solutions, and the problem is
     then a global one.
   - Two searches for nonlinear branches were stopped unfinished (a run stopped by a limit is not a result):
     - from random starts (`brief/local_flow.py`);
     - from helices along the 5 extra directions (`brief/helix_branch.py`, `helix_branch2.py`).

     Float64 Levenberg-Marquardt on Taylor coefficients up to order 18-24 took more than 15 minutes per start.
     Whether the extra directions integrate is open.
   - What the test shows about reach: the system is small and checked, and the near-circle linear and quadratic
     analysis is known. Nothing local settles the question: helices, and possibly more, solve it on arcs. So the
     lane needs a global (closed-loop) argument, which is what the brief asks for.

## Likely failure point

- **High frequencies near the circle.** Phat = 8u^2 conj(p) p'''' + 2u p''' + (lower order). The highest derivative
  carries a coefficient of the size of the deviation, so near the circle the problem is a singular perturbation.
  - Fast WKB oscillations with local wavenumber of order 1/|p| have the frozen symbol 1 + 4u conj(p) d/ds. That
    symbol is real-characteristic where Re p = 0, that is, at critical points of kappa. This is M126's
    `nbhd_symbol.py` item (4) in reduced form.
  - The only extra equation is the conservation law, so there is little overdetermination to kill such modes.
  - Linear and second-order analysis per frequency (known results 1-2) cannot see them. This is exactly why
    Theorem 12 needs the frequency bound.
- **The global question is not settled locally.** Helices are local solutions, and the linearisation at helices
  has extra directions. A proof has to use closedness: the periodicity of m, i.e. the loop integral of
  tau/kappa^2 = 0, and the closing of the curve.

## How this relates to Theorems 12 and 13 (for the user)

- The first target is Theorem 12 without its frequency bound **at W = 0 and c1 = 0**: the limit system itself.
  - Theorem 12 proper has small W != 0 and c1. There the circles themselves have Q != 0, and the top-order
    degeneracy sits at nu ~ 1/W.
  - For elliptic axes, |W| and |c1| are bounded by sup|tau| (M126 Cor. 11.1), so they are of the size of the
    deviation.
  - So an argument for the limit system transfers if it is robust under perturbations of that size, for instance
    an integral identity with a margin. An argument that uses exact algebraic structure of the limit may not
    transfer.
- Theorem 12 without the frequency bound would give Theorem 13 with the tube hypothesis replaced by bounds on the
  sextupole and octupole on the axis. Theorem 13 uses the tube for two things: those bounds, and analyticity. Only
  the analyticity becomes unnecessary. So the tube hypothesis is weakened, not removed.

## Recommendation

- **Launch.** The problem is well posed. Its statement is checked against M126's code. It is small: two equations
  for two functions, 129 terms. And it matches the user's geometric steer.
- **Changes against the problem as given:**
  - The system is stated in reduced form: I constant and Phat = 0. M126's E2 and E3 are consequences (identities
    above).
  - alpha_0 is eliminated and W is normalised to 1.
  - The variables are the Frenet invariants (p = kappa'/kappa + i tau, u = kappa^-2, m), so the lane sees a system
    for space curves.
  - The first target uses C^k-closeness (k of the lane's choice) and bounds M on m and the constants, as in
    Theorem 12 without its frequency hypothesis.
  - Known results are limited to three exact statements: linear rigidity up to the exceptional set, no formal
    branch, isolation under a frequency bound. There are no certificates, stages or history.
- **Status of known result 3.** It is M126's Theorem 12 at W = 0. Theorem 12 is accepted in outline for small
  W != 0, and its compactness proof covers W = 0 (dictionary). This case has not been refereed separately.
- **Rules.**
  - `rules/BRIEF_INDEPENDENT.md` asks for a statement with "nothing else". Here the remarks inside it (hyperbolic
    form, helices) are part of the statement. They are exact facts that frame the question.
  - The launcher copies only BRIEF.md, so a long statement has to sit in it. Here that is 79 lines, most of them
    the polynomial.
