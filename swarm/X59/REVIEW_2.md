Last updated 2026-12-01 by the referee of X59's resumed turn (Claude Opus 5.5)

# X59 review 2: the resumed turn (a_F = a_G = 0, arbitrary d_FG, d_GG)

Refereed: `RESUME_1.md`; what is new or changed in `lane/result.md` since 967efd6 (now 560 lines; `git diff 967efd6`),
`lane/check.py` (one new block), `lane/check_real.py` (new), `lane/NOTES.md`, `lane/INBOX.md`. The turn-1 parts were
refereed in `REVIEW.md` and are not re-graded. Compared with `REVIEW.md` and with the graph index (still no node for
the limit system, M126's (N) facts, X59 or X60; the related open node is Q8 [4b1dee36]).

Every computation ran through `swarm/sw run X59` on cores 0-7; peak 107 MB, about 7 min in total. My files are in
`review2/`; `rerun.sh` regenerates `rerun.log`. Nothing there imports the lane's scripts. The polynomial is read from
`statements/degenerate_axis.md` by the first referee's loader (`review/common.py`); the lane reads an identical copy
from its `BRIEF.md` (checked: same 2266 characters).
- Lane scripts on a scratch copy whose sha256 sums match `lane/SHA256SUMS.txt`: `check.py` (all four blocks), 1.1 s;
  `check_real.py` (all three blocks), 0.6 s. Both pass.
- `series_check.py` (6 s): the decisive exact claims by a second route.
  - It solves "E constant + imaginary first integral" as an exact power series over Q at random rational data.
  - It then evaluates Phat on the jets of the series, and S, H, T, K from their smooth definitions.
  - Results: Im Phat = 0, and Re(Phat)/8 - a_FFF/2 = K' through s^7, in 3 trials. K' is not identically 0. Negative
    control: 2cm -> 3cm fails.
  - Also: eta and a_FF drop out at a_F = a_G = 0; the jet-free part of Phat there is 4 a_FFF; and the a_G = 0 balance
    behind (21) holds on series solutions with a_F != 0 (2 trials, negative control fails).
- `check_local.py` (17 s), all from the definitions:
  - the stop lemma: energy conditions, Phi, Psi + m Phi = C/6, the jets in h, Im(conj p' p'') = 2h^2 Phi, and the
    h = 0 contradiction;
  - every leading coefficient of the algebraic-trajectory theorem's pole analysis, with generic subleading terms and
    H from its smooth definition:
    - higher pole of omega, r = 1, 3, 4, 5, 6, including the decisive -45/4 against -3/2 at r = 4;
    - zero of w, n = 3, 4, 5;
    - pole of w, n = 3, 4;
  - the cubic identity and the gradient of log(|P|^2/u^3);
  - |F| = E, F' = bG' and G' = t x F;
  - the identities (16) and (19), S' = Rb', H = 2E^2 - bS, and the k_1 identities used in the energy bound.
- `elimination.py` (about 1 s per run; the invariance runs 1-3 min): my test of whether the a_F = a_G = 0 system is of
  finite type (Verdict 11).
  - Validated first: its polynomials N1, N2, N3 agree mod p with an independent exact series evaluation at a rational
    point (`validate`).
  - Positive controls: two conditions instead of three, and the helix point c = d = g_0 = k = 0.

## Summary

- **Decisive exact claims: all confirmed.**
  - At a_F = a_G = 0, Re(Phat) is a total derivative modulo the imaginary equation. So every closed solution has
    a_FFF = 0 and a second first integral T' = w(k + 2cm - dq/2) (exact | ACCEPTED, by a second route).
  - The algebraic-trajectory theorem: if w = kappa^2 and w' satisfy any polynomial relation on an open interval, the
    solution is a circle, for any d_FG, d_GG (proved | ACCEPTED). I read every case and recomputed every leading
    coefficient from the definitions.
- **Analytic results: correct as far as I checked, all perturbative.** They cover weak forcing at bounded energy,
  small oscillation of kappa^2 at bounded forcing, a curvature-ratio version, and an energy bound. All are ACCEPTED,
  with terse spots noted. The best of them answers REVIEW.md open question 4 at a_F = a_G = 0: isolation of the
  circle in C^0 of kappa alone, independent of known result 3.
- **The three requested corrections were made** (section "Corrections").
- **No mathematical error.** The overstatements are minor (scope of a_FFF = 0, solution-dependence of D_0, closure
  used by the uniform theorems).
- **Candid verdict on progress.**
  - Two pieces are real progress: the real first integral and the algebraic theorem.
  - The rest of the turn (about 210 of the 370 new lines) is patchwork. It perturbs the two solved cases (D_0 = 0 and the
    circle) and is not converging.
- **Idea that would close a_F = a_G = 0 (mine; evidence only).**
  - The system is overdetermined. Three real equations hold for two functions kappa, tau.
  - At a_F = a_G = 0 the lane's (19) turns the real equation into b' = G(state). The imaginary one is then an extra
    algebraic condition C_1 = 0 on a 4-dimensional flow per energy level.
  - Prolonging it (C_2 = C_1', C_3 = C_2') cuts every energy level down to a curve. I checked this at 7 parameter
    points and 2 primes, including the stellarator slice; the control with two conditions leaves a surface.
  - So every orbit lies on an algebraic curve, and the lane's algebraic theorem makes it a circle.
  - Stronger, at the sampled constants: C_4 = 0 empties that curve. So, with I = a_FFF = 0 (forced by periodicity),
    there is no non-stationary solution at all, closed or not.
    - The constants tested are generic ones, the stellarator slice d = k = 0 and the slice g_0 = c = 0.
    - Positive control: at the helix point c = d = g_0 = k = 0 the same test finds invariant sets.
    - So non-circular solutions, even local ones, can only exist for constants on a proper algebraic subset.
  - What is missing: the elimination exactly, for all parameters. That is a finite computation.
- **Recommendation.**
  - One short lane (2 h) to make the elimination exact: worthwhile.
  - More lane time on analytic estimates for this question: not worthwhile.
  - The route as a whole only pays off near W = 0 with bounded constants (through M126's Theorem 12 or X60's
    regularised limit). It should not grow beyond closing a_F = a_G = 0 unless the same finite-type test succeeds for
    the full system.

## Verdicts

Notation as in result.md: w = kappa^2, u = 1/w, p = x + iy, R = |p|^2, E = R + w/4, q = m^2 + u^2, d = d_FG,
g_0 = d_GG, f = a_FFF. On a regular arc, (7) is nabla_s v = -grad w/2 + b J v. Phi = S'' and Psi = T' are the
right-hand sides of (10).

1. **Real first integral and a_FFF = 0** (l. 192-224).
   - Statement: let a_F = a_G = 0, with any d, g_0, f, eta, a_FF. Put H = 2E^2 + w^2/16 - |p' + 2iyp|^2,
     T = uH - mS', e = S'' - w(c - dm - g_0 q/2) and K = uT' - 2cm + dq/2. Then, on E constant,
     Re(Phat)/8 = f/2 + (K + ume)' - 6u^2 y e.
   - Consequences:
     - every solution with periodic kappa, tau, m has f = 0 and T' = w(k + 2cm - dq/2);
     - conversely, for f = 0, E constant and (10) give both parts of Phat = 0.
   - **exact | ACCEPTED.**
     - The lane's check uses the magnetic parametrisation (7). My route (`series_check.py`) uses exact series
       solutions and jets by differentiation, and is independent of (7)'s substitutions.
     - The stationary case: the jet-free part is 4f (symbolic).
     - K is smooth and periodic, so integrating K' = -f/2 gives f = 0.
   - Scope: only periodicity of kappa, tau, m is used.
2. **Normalisation (12), the primitive of the dilation moment, (13)** (l. 226-239). **proved | ACCEPTED**
   (elementary; rechecked by hand).
   - Centering with ∮mw = 0 gives c = g_0 rho^2/2 and k = d rho^2/2. The matrix of (12) has determinant
     D_0^2 = d^2 + g_0^2 rho^2, whence m/u = (g_0 T - dS')'/D_0^2.
   - (13) uses the three Killing identities on a regular loop (∮b'w = 0, ∮b'qw = ∮mw = 0, ∮b'mw = ∮w/2).
   - d = ∮w'(b')^2/(4∮w) follows from ∮b'S'' = -∮R((b')^2/2)' = -∮w'(b')^2/8.
3. **The bound (14) and the Cauchy-Schwarz test** (l. 241-264). **ACCEPTED** (Wirtinger + Cauchy-Schwarz). Regular
   loops only.
4. **Stops** (l. 266-281). At a stop of a nonconstant solution with D_0 > 0, Phi != 0, p' and p'' are the displayed
   functions of h != 0, and the stop is an ordinary semicubical cusp of mu, where b has a simple pole.
   - **proved | ACCEPTED.** I read the argument and recomputed every jet relation symbolically (`check_local.py` 1).
   - Corollary (correct): a stellarator-symmetric solution cannot stop at a symmetry section.
5. **Real analyticity, including at stops** (l. 283-296). **proved | ACCEPTED.**
   - This is the standard regular-singular argument: tU' = F(t, U), and a smooth solution is the bounded analytic one
     through the integral equation.
   - It is needed to spread an identity from one arc to the loop (Verdict 8).
6. **Uniform rigidity at a_F = a_G = 0** (l. 298-373). For closed solutions with L^2 E <= A:
   - (1) L^5 D_0 < delta(A) gives a circle;
   - (2) L^5 D_0 <= B and L^2 osc(kappa^2) < delta(A, B) give a circle.

   Stops are allowed.
   - **proved | ACCEPTED.** I traced every step:
     - the lower bound on w from ∫w >= 4 pi^2;
     - (15) and the compactness argument through (16) and (17);
     - the limit system F_* M_*' = -U_*/2, U_*'' = -d_* w_* M_*;
     - the local contradiction near a maximum of R through (19).

     The identities (16) and (19) are confirmed symbolically.
   - Terse spots that I re-derived:
     - the term bounds after (17) are O(eps^2/sqrt t + eps/sqrt t);
     - "Centering sharpens the bounds" uses osc q = O(ell).

     A second reader of these 75 lines would not hurt.
   - Scope: these use closure of the space curve (∫kappa^2 >= 4 pi^2/L), not only periodicity.
7. **Extensions of Verdict 6** (l. 375-416). **proved | ACCEPTED** (traced step by step, including the eps >= 1 case).
   - Curvature ratio: max w/min w <= K and L^3 D_0/min w < c(K) give a circle.
   - Energy bound: under alpha <= w <= beta and D_0 <= B, E is bounded. The proof uses k_1 = w(b - 2y),
     k_1' = wb' and 2x' = -k_1 m' - w/2, all confirmed symbolically.
   - Small oscillation without curvature bounds: for every B there is delta(B) such that L^5 D_0 <= B and
     L^2 osc(kappa^2) < delta(B) give a circle.
   - Corollary: at a_F = a_G = 0 the first target holds with closeness in sup|kappa - 1| alone (any k >= 0),
     independently of known result 3. This answers REVIEW.md open question 4 for a_F = a_G = 0.
8. **Algebraic-trajectory theorem** (l. 418-467). Let a_F = a_G = 0 and (d, g_0) != 0. If w and w' satisfy a nonzero
   polynomial relation on some open interval, the closed solution is a circle. This covers mu on an algebraic curve,
   tau algebraic over C(w), and w algebraic over trigonometric or elliptic functions of s.
   - **proved | ACCEPTED.** I read every case.
     - The function field is C(w, w', y, m), with D = d/omega, omega = dw/w'. Identities transfer from the real arc
       by the identity theorem on the connected compact Riemann surface.
     - The places are exhaustive:
       - omega holomorphic with w finite, with a pole, or with a zero;
       - omega with a simple pole, or with a higher pole.
     - The case w finite nonzero needs only: a pole of S gives Phi a pole of order > 2.
     - The three decisive leading-order computations are recomputed from the definitions with generic subleading
       terms (`check_local.py` 2):
       - T ~ E n(n-1)u/t^2 at a zero of w;
       - S'' of pole order 3n/2 + 2 at a pole of w;
       - at a higher pole of omega, x ~ r/(2v), S ~ -wy/4, H ~ -3w^2/16 and (Psi + m Phi)/w ~ -3r/(8v); at r = 4,
         Phi/w -> -15Y/2, and P(m) ~ -45/(4v) against the required -3/(2v).
     - Simple roots of P: three distinct real projective roots of Re((alpha - i beta)(1 + is)^3). Correct.
   - Scope: only periodicity of kappa, tau, m plus analyticity (Verdict 5) is used.
   - The temporal variant (l. 469-477): tau, m or S'' algebraic over a differential field of transcendence degree 1.
     **accepted in outline.**
     - The three local expansions at the place u = 0 of K(u) are right (I redid them by hand).
     - Missing for ACCEPTED: one sentence on why the derivation extends to Puiseux series over K-bar. It extends
       because Du has valuation < 1, so the series converge.
9. **Force and torque balances, L^2 projection, convex potential** (l. 479-509, 545-558).
   - Grades:
     - |F| = E, F' = bG' and G' = t x F: exact | ACCEPTED (`check_local.py` 4);
     - the six closure conditions, EL = ∮b'(mw - gamma·G), and the projection bound: ACCEPTED (elementary);
     - the potential log(|P|^2/u^3), a sum of three Busemann functions, strictly convex with minimum at i rho:
       accepted in outline (the gradient formula is checked; convexity is the standard Hessian of a horofunction).
   - None of these is used for a conclusion.
10. **Period balance (21) at a_G = 0** (l. 511-539). **exact | ACCEPTED.**
    - The polynomial identity is the lane's `check.py` block 4, and my `series_check.py` B on series solutions with
      a_F != 0. The integration by parts I redid by hand.
    - In the stellarator geometry (m odd, I = 0) it reads f L = ∫3a_F^2(3m^2 + u^2) + 3a_F∫(4uE + u'')m'. The last
      integral has no sign, as the lane says. Nothing follows from it yet.

**My addition (Verdict 10 above is the lane's; this is the referee's experiment).**

11. **The a_F = a_G = 0 system is of finite type with one-dimensional fibres (CLAIM: evidence at sample parameters).**
    - Setting.
      - On a regular arc with Q := bR + Ey != 0, the lane's (19) and T' = Psi give b' = G. Explicitly
        G = -[(w^2/2)P(m) - (d + g_0 m)/4 + xH]/Q, with H = 2E^2 - bS and S = Rb + wy/2.
      - With E fixed, the state (x, y, m, b) moves by x' = (2y - b)y - w/4, y' = (b - 2y)x, m' = 2y/w, b' = G,
        where w = 4(E - R).
      - The imaginary equation is then the extra condition C_1 := (RG)' - Phi = 0 (because S' = Rb').
      - Every orbit lies in V = {C_1 = C_2 = C_3 = 0}, where C_{j+1} = C_j'.
      - If Q vanishes identically on the orbit, then b = -Ey/R. The real equation becomes NG = 0 and the imaginary
        one (Rb')' = Phi.
    - Test (`elimination.py`).
      - Numerators N1, N2, N3 have degrees 20, 29, 40 in F_p[x, y, m, b].
      - A 2-dimensional component would project dominantly onto some coordinate plane. So for each of the 6 coordinate
        pairs I fix the pair at random values and ask Singular whether (N1, N2, N3, z wQ - 1) is the unit ideal.
    - Results:
      - unit ideal for all 6 pairs, at 7 parameter points:
        - generic (3 runs);
        - d = k = 0, the stellarator-symmetric slice at a_F = 0 (2 runs);
        - g_0 = c = 0 (2 runs);
      - primes 32003 and 1000003;
      - positive control: (N1, N2) alone has finite nonempty fibres (24-83 points), as dimension 2 requires;
      - the Q ≡ 0 branch has dimension <= 1 in (x, y, m) at every point tested;
      - validation: N1, N2, N3 agree mod p with an independent exact series evaluation (physical Phi and Psi, smooth
        S) at a rational point.
    - Invariance (`inv`). An orbit lies in V(N1, ..., N4) as well (N4 = N3'), and it projects non-constantly to some
      coordinate. So for each single coordinate I fix a random value and compare the ideals.
      - Results, at the generic point, on the slice d = k = 0 and on the slice g_0 = c = 0:
        - (N1, N2, N3) has finitely many points (dimension 0; 426-452 points generic, 232-349 for g_0 = c = 0), so V
          is a curve;
        - with N4 the ideal is the unit ideal, for all four coordinates;
        - the Q ≡ 0 branch behaves the same way with A1'.
      - Positive control at c = d = g_0 = k = 0 (helices): the fibres have dimension 2 with and without N4, and the
        dimension test reports dimension >= 2.
      - Meaning: at these constants, with I = a_FFF = 0, no non-stationary solution exists, closed or not.
    - Consequence, if exact for all parameters: every orbit of a closed solution lies on an algebraic curve. Then w and
      w' = 2xw are algebraically dependent, and Verdict 8 gives a circle.
      - The invariance test locates the only constants where any non-circular solution can exist: a proper algebraic
        subset.
    - Grade: CLAIM (mod p, sample parameter points). A slice says nothing about exceptional parameter values.

## Errors and overstatements

No mathematical error found.

1. l. 3, "Every closed solution has a_FFF = 0": this holds at a_F = a_G = 0 only (for a_F != 0 the circle itself has
   a_FFF = 3a_F^2 q). The paragraph's context implies it; the sentence should say it.
2. l. 3-10 and l. 300: D_0 is computed in centered coordinates, so it depends on the solution (through the centering
   shift and through rho). "Small L^5 D_0" is not a condition on d_FG, d_GG alone.
   - Under sup|m| <= M and bounded u it is comparable to |d_FG| + |d_GG|.
   - l. 400, "no a priori control ... on the centered m", overstates slightly: D_0 <= B bounds rho|g_0|.
3. l. 298-416: the uniform theorems use closure of the space curve (∫kappa^2 >= 4 pi^2/L, l. 307). The algebraic
   theorem and all turn-1 classes need only periodicity of kappa, tau, m (REVIEW.md, error 4). This scope should be
   stated.
4. l. 7, "require no assumed derivative bounds": correct, and worth keeping. It is the answer to REVIEW.md open
   question 4 at a_F = a_G = 0.
5. l. 543, "Any remaining counterexample would have w and w' algebraically independent": correct. With Verdict 11 it
   can be sharpened. Such a counterexample needs a component of dimension >= 2 of the prolonged system, invariant
   under the flow, on one energy level.

## Corrections requested by RESUME_1.md

All three were made.
- "The near-circle target holds given known result 3 and inherits its 'in outline' status": l. 14 and l. 543.
- "Constant curvature and m = f(u) use only the first equation": l. 17.
- "The reflection class is mirror symmetry, not stellarator symmetry": l. 20, the section title "Mirror symmetry",
  and l. 136, which adds that stellarator symmetry makes kappa and tau even.

The only other turn-1 change is the removal of the obstruction paragraph (old l. 182-191), now superseded.

## Stellarator symmetry

The symmetric limit system has a_G = d_FG = 0 and I = 0, with m odd and hence centered (REVIEW.md).
- **At a_F = 0** it is the slice d = 0, k = 0 of this turn's case, with c = d_GG rho^2/2.
  - Every result of this turn applies to it: facts 9-12, and stops cannot sit at a symmetry section (Verdict 4).
  - At the sampled constants of that slice, Verdict 11 finds no non-stationary solution at all.
  - Open, as for the whole case: an exact proof for all constants (open question 1).
- **At a_F != 0** (the stretch goal) the turn has only the balance (21) with m odd:
  f L = ∫3a_F^2(3m^2 + u^2) + 3a_F∫(4uE + u'')m'. It has no sign, and the case stays open.

## Relation to the graph

The graph still has no node for the limit system. REVIEW.md's proposed facts 1-8 are not merged; Q8 [4b1dee36] is the
related open node. Every result below is new and none contradicts a fact. "The limit system" means
`statements/degenerate_axis.md` (M126's small-W limit; dictionary checked in REVIEW.md).

Proposed entries, to sit with REVIEW.md's facts:

9. **Real first integral and a_FFF = 0 at a_F = a_G = 0 (X59).**
   - Statement: at a_F = a_G = 0, with any d_FG, d_GG, eta, a_FF, every solution with periodic kappa, tau, m has
     a_FFF = 0, E constant, and
     S'' = w(c - d_FG m - d_GG q/2), T' = w(k + 2c m - d_FG q/2)
     with real constants c, k, T = uH - mS' and H = 2E^2 + w^2/16 - |p' + 2iyp|^2.
   - Conversely, at a_FFF = 0 these two equations and E constant imply Phat = 0.
   - After centering (∮m kappa^2 = 0): c = d_GG rho^2/2, k = d_FG rho^2/2, and
     m/u = (d_GG T - d_FG S')'/D_0^2.
   - Grade: exact | ACCEPTED.
   - Evidence: `swarm/X59/lane/check_real.py`; `swarm/X59/review2/series_check.py` (second route).
10. **Algebraic-trajectory rigidity at a_F = a_G = 0 (X59).**
    - Statement: at a_F = a_G = 0 with any d_FG, d_GG, a solution with periodic kappa, tau, m is a circle if w = kappa^2
      and w' satisfy a nonzero polynomial relation on an open interval. In particular, it is a circle if an open arc of
      mu = m + iu lies on a real algebraic curve.
    - Grade: proved | ACCEPTED.
    - Evidence: `result.md` l. 418-467; `review2/check_local.py`.
    - Temporal variant (tau, m or S'' algebraic over a differential field of transcendence degree 1): proved |
      accepted in outline.
11. **Uniform and C^0 rigidity at a_F = a_G = 0 (X59).**
    - Statement: let D_0 be the centered forcing size. For closed solutions at a_F = a_G = 0:
      - for every B there is delta(B) > 0 such that L^5 D_0 <= B and L^2 osc(kappa^2) < delta(B) give a circle;
      - for every K there is c(K) > 0 such that max kappa^2/min kappa^2 <= K and L^3 D_0/min kappa^2 < c(K) give a
        circle.
    - So, at a_F = a_G = 0, the circle is isolated in C^0 of kappa alone. This is the first target with k = 0,
      independently of M126's Theorem 12.
    - Grade: proved | ACCEPTED.
    - Evidence: `result.md` l. 298-416; `review2/check_local.py` 5. Scope: closed curves.
12. **Stops (X59).**
    - Statement: at a_F = a_G = 0 with D_0 > 0, every zero of p of a nonconstant solution is an ordinary cusp of mu.
      There S'' != 0, and b has a simple pole. Solutions are real analytic.
    - Grade: proved | ACCEPTED.
    - Evidence: l. 266-296; `review2/check_local.py` 1.
13. **Finite type at a_F = a_G = 0 (X59 referee 2).**
    - Statement: at the sampled constants, the prolongation (C_1, C_2, C_3) of the system confines each energy level
      to a set of dimension <= 1, the branch Q ≡ 0 included. If this holds for all constants with D_0 > 0, then every
      closed solution at a_F = a_G = 0 is a circle, by fact 10.
    - Moreover, at the sampled constants (generic, d = k = 0, g_0 = c = 0) C_4 = 0 leaves no point. So the reduced
      system with I = a_FFF = 0 has no non-stationary solution at all, even locally.
    - Grade: CLAIM (mod 32003 and 1000003, 7 parameter points including d = k = 0 and g = c = 0).
    - Evidence: `review2/elimination.py`, `review2/rerun.log`.
14. **Period balance at a_G = 0 (X59).**
    - Statement: f L = ∫[12V^2 - 6a_F mV + 3a_F^2 q + 3a_F(4uE + u'')m'] ds, with V = I + a_F m.
    - Grade: exact | ACCEPTED. Evidence: `lane/check.py`; `review2/series_check.py` B.
    - Incidental: no conclusion yet.

## Open questions

1. **Finite type for all parameters.** Let a_F = a_G = 0 and D_0 > 0. Is {C_1 = C_2 = C_3 = 0, wQ != 0} of dimension
   <= 1 on every energy level, and likewise the Q ≡ 0 branch?
   - Scaling sets E = 1. The shift sets d = 0 if g_0 != 0 (parameters c, g_0, k), or c = 0 if g_0 = 0
     (parameters d, k).
   - Where the dimension jumps, does C_4 (or higher) cut it down again?
   - A yes settles a_F = a_G = 0 entirely, including the stellarator-symmetric limit system at a_F = 0.
   - Which constants admit any non-stationary solution at all? That is the locus where V(C_1, ..., C_4) is nonempty;
     at the sampled constants it is empty.
2. **The stretch case a_G = d_FG = 0, a_F != 0.**
   - E is no longer constant, and there is no real first integral, only (21).
   - Is the system of finite type with one-dimensional fibres here too?
   - If so, what replaces the algebraic theorem? Its proof uses E constant: y^2 = E - w/4 - x^2, and (10).
3. **a_G != 0 off geodesics** (REVIEW.md open question 3): the same two questions.
4. **Transfer to small W != 0** (REVIEW.md open question 5). It is now more interesting: the C^0 isolation of fact 11
   would give Theorem 12 without frequency or derivative hypotheses at a_F = a_G = 0, if it survives the
   perturbation.

## What it answers

- **The resumed question** (a_F = a_G = 0, arbitrary d_FG, d_GG, a_FFF: is every closed solution a circle?).
  - Not answered.
  - Answered for a_FFF: it must be 0.
  - Answered for weak forcing, for nearly constant curvature, and for algebraic trajectories.
  - The lane says so plainly (l. 543), which is correct reporting.
- **The stretch goal**: not reached. (21) is a necessary condition without a sign.
- **The stop rule.** The lane had an identity controlling ∮b' m/u: (12) makes m/u an exact derivative, and (14)
  bounds the pairing. So it was entitled to continue. But (14) controls the integral only at small forcing, which is
  where the patchwork began.
- **Premise.** The question was the right one and well posed (one essential parameter, contains the symmetric slice).
  The hint to use Re(Phat) was decisive: it produced the second first integral, and with it the overdetermined
  structure that Verdict 11 exploits.
- **For the equilibrium problem.**
  - Nothing direct. These are statements about the W -> 0 limit system with bounded constants.
  - Through M126's Theorem 12 (in outline) they would give neighbourhoods near W = 0 free of elliptic QS axes.
  - Fact 11 removes the derivative hypotheses at a_F = a_G = 0.

## Progress or patchwork?

- **Real progress (exact or global, about 140 lines):**
  - the real first integral and a_FFF = 0;
  - the reduction of a_F = a_G = 0 to magnetic motion with two position-dependent forcing laws, organised by one real
    cubic P with three real roots;
  - the stop lemma and analyticity;
  - the algebraic-trajectory theorem.

  The last is the turn's best idea. It is a transcendence argument: the dilation drift is replaced by "S has no pole
  on a compact Riemann surface". It needs no smallness.
- **Patchwork (about 210 lines):**
  - the uniform estimates of Verdicts 6-7;
  - the force and torque balances;
  - the L^2 projection;
  - the convex potential;
  - the Cauchy-Schwarz test.

  Each is correct as far as I checked. But each perturbs one of the two solved cases (D_0 = 0, or the circle), and the
  lane's own account shows why they cannot converge: (14) fails at large forcing, and (19) has no sign. More lane time
  in that direction would produce more regimes, not a proof. The C^0 isolation is a useful by-product (fact 11), not a
  step toward the global question.
- **What the lane missed.** Its last paragraph (l. 560, "a third is to ask if (19) and its propagation under the
  magnetic equation force an algebraic relation between w and w'") names exactly the idea that works. Verdict 11 tests
  it in one hour of referee time. Testing it should have come before the uniform estimates.
- **The single idea that would close a_F = a_G = 0**: the overdetermined system is of finite type with
  one-dimensional fibres, so orbits are algebraic, so the algebraic theorem applies.
  - The evidence is strong, with controls and at the special slices, but not a proof.
  - At the sampled constants one more prolongation even leaves no non-stationary solution at all.
  - Making it exact is a finite elimination problem with three parameters.
- **Is the degenerate-axis route worth more lane time?**
  - Yes, for one short lane on open question 1: a concrete computation with an expected positive outcome. It would
    close a theorem, including the stellarator-symmetric limit system at a_F = 0.
  - No, for further analytic estimates.
  - For a_F != 0 or a_G != 0: first run the cheap finite-type test (open questions 2-3), and continue only if it is
    positive and a replacement for the algebraic theorem is in sight.
  - The route's value for the project is bounded. It yields neighbourhood statements near W = 0 with bounded constants,
    not progress on (AX), (AX0) or (AX_p). Close a_F = a_G = 0, then stop unless the finite-type test generalises.

## Tools and techniques

- **First integrals from both parts of Phat** (fact 9). At a_F = a_G = 0 the level-4 equation is equivalent to two
  Killing-type forcing laws S'' = Phi(mu) and T' = Psi(mu). They are organised by a real cubic P with
  T' + zS'' = P(z)/u - (2i/3)P'(z).
- **Transcendence instead of estimates** (fact 10). An identity holding on a real arc of an algebraic orbit continues
  to a compact Riemann surface, where a quantity without poles is constant. This is the only global tool of the turn.
  It should transfer to any limit system with enough first integrals.
- **Prolongation of an overdetermined ODE system** (Verdict 11). It turns "is every solution trivial?" into a dimension
  count for an explicit variety, plus a transcendence step. One more prolongation (N4) tests whether any orbit exists
  at all: fix one coordinate, and check the unit ideal. The fibre test (fix random values of every coordinate
  pair; check the unit ideal with a Rabinowitsch guard) is cheap (0.1 s per fibre here). Unlike a full saturation, which
  did not finish in minutes, it scales.
- **Cusp analysis at stops** (fact 12): stops are cusps with a simple pole of b. This is useful wherever the magnetic
  coefficient blows up.

## Important

- **No accepted fact is shown wrong.** Every result is new; the limit-system facts of REVIEW.md are still unmerged.
- Every file result.md cites is in git: `check_real.py` was committed with the collection in b033778, and the sums in
  `SHA256SUMS.txt` match. `REVIEW_2.md` and `review2/` are not committed (I do not commit).
- **The candid verdict.**
  - The turn's analytic half is patchwork.
  - Its algebraic half (fact 10), together with the finite-type structure (Verdict 11, CLAIM), very likely closes
    a_F = a_G = 0.
  - One short lane should make the elimination exact; nothing more on estimates.
- **For the running lanes X61 and X62** (orchestrator's call whether to tell them).
  - Verdict 11 says that at generic constants case B (a_F = a_G = 0, D_0 > 0) has no non-circular solution, not even
    a local one, once I = a_FFF = 0. The same holds on the stellarator slice at a_F = 0.
  - So:
    - X61's case-B search at generic constants should find nothing, and that is the predicted outcome, not a failure.
      Its count for case B should come out "overdetermined: nothing".
    - Solutions, if any, sit on a proper algebraic set of constants, which a random search misses.
    - X62: the first integrals at a_F = a_G = 0 reflect overdetermination, not integrability. An integrable structure
      would have to live on that special set of constants.
  - This is CLAIM-level evidence (mod p, sample points).

## Next steps

1. **Lane (about 2 h, computer algebra): open question 1.** Prove that at a_F = a_G = 0 the prolonged system
   (C_1, C_2, C_3) and the branch Q ≡ 0 have dimension <= 1 on every energy level, for all constants with D_0 > 0.
   Alternatively, compute the locus of constants where (C_1, ..., C_4) has solutions, and treat it explicitly.
   - Start from `review2/elimination.py` (the vector field, b' = G from (19), the fibre test).
   - Normalise E = 1 by scaling; set d = 0 (g_0 != 0) or c = 0 (g_0 = 0) by the shift.
   - Do the elimination over Q(c, g_0, k), then find the exceptional parameter set and treat it with C_4 if needed.
   - Write the conclusion with fact 10 as a theorem.
   - Independent lane: give it statements/degenerate_axis.md, facts 9-10 as known results, and Verdict 11's setup.
     Do not give it the patchwork.
2. **A one-hour test before any lane on a_F != 0** (stretch goal, stellarator-symmetric limit system).
   - With J = c and the real equation written through (21)'s balance, both conditions are linear in b''. Eliminating
     b'' gives a first-order relation for b'.
   - Then run the same fibre test in (x, y, w, m, b, b') for the prolonged conditions.
   - If the dimension drops to 1, the remaining task is an algebraic theorem without constant E.
3. **Graph merge:** REVIEW.md facts 1-8 and facts 9-14 above, together with M126's and X60's (N) facts, under Q8.
4. **Not recommended:** further work on (14), (19) signs, projections or potentials for this question.
