Last updated 2026-12-01 by the brief writer of X59 (Claude Opus 5.5)

# degenerate_axis.md: dictionary for referees and brief writers

## What it states

The "degenerate-axis problem" of M126: `swarm/M126/lane/result.md` Sec. 7f, "What this says" 6(iii), and the system
of Proposition 7.14; `swarm/M126/REVIEW.md`, open question 2 and next step 1. No graph fact states it. It is
related to Q8 [4b1dee36] (near-axis closed curves at third order). The first target is the limit-system case of
M126's Theorem 12 without its frequency hypothesis ||dev||_9 <= Lambda ||dev||_8.

## Conventions (statement -> M126)

- M126's limit system (Prop 7.14): K' = -2 conj(K) Q, G' = -2 conj(G) Q, Im(conj(K) G) != 0, D0 I3 = 0, J = 0,
  E1 = E2 = 0 (complex), E3 = 0 (real), real constants aF, aG, al0, dFG, dGG, eta, aFF, aFFF (aFFF is M126's
  h_FFF in the limit; aFF = lim h_FF/eps^2; dFF does not occur).
- K = kappa e^{i Theta}, Theta' = tau. The statement's p = kappa'/kappa + i tau = K'/K. Then
  Q = -K'/(2 conj K) = -(p/2) e^{2i Theta}.
- w := Im(conj(K) G) is a nonzero constant. It is normalised to w = 1 by two symmetries, both checked exactly:
  - the scaling G -> lambda^2 G with weights (aF, aG, al0, dFG, dGG, eta, aFF, aFFF) -> (-2, -4, -4, -4, -6, 4, 2, 0)
    (`swarm/X59/brief/scaling.py`; it also confirms an arclength scaling);
  - the reflection (tau, w) -> (-tau, -w) with the same constants: E1 -> -conj E1, E2 -> conj E2, E3 -> -E3
    (`mirror.py`).
- G = K mu with mu = m + i u, u = kappa^-2. Then G' = -2 conj(G) Q is m' = 2 u tau (and mu' = -2 i u p). So m is
  M126's Re(G/K), and periodicity of G/K on a closed axis is periodicity of m.
- The statement's I is M126's I3 (Prop 7.10) at w = 1. "I constant" is D0 I3 = 0.
- J = 2 aG I3 + al0 = 0 only defines al0, which is then eliminated: Phat := 4i (kappa^-6 E1 - c J), where c is the
  coefficient of al0 in kappa^-6 E1, namely 2 m u - i(3 m^2 + u^2). On solutions (J = 0), Phat = 4i kappa^-6 E1.
- **E2 and E3 are consequences** (new, found here). With P1 = kappa^-6 E1, P2 = 6 kappa^-3 e^{-3i Theta} E2,
  P3 = E3, and I' the derivative of I3:
  - P2 + i P1 = -4u (p' + p^2) I';
  - u P3 + 4 Re P1 = 8u Im(p' + p^2) I' + 8 m u J.
  Both are exact polynomial identities over Q (`reduce.py`). So {D0 I3 = 0, J = 0, E1 = 0} implies E2 = E3 = 0, and
  the statement's system is equivalent to Prop 7.14's.
- So circles, the linearisation and Props 7.12(b), 7.14 transfer unchanged. On the unit circle, M126's
  (k0, gamma, Gamma) are (1, m0 + i, 1).

## Checks (scripts in `swarm/X59/brief/`; run each with `swarm/sw run X59 <script>`)

- `limit_system.py` builds E1, E2, E3, M3 by exec of M126's `thin_tube4.py` (its own engine, as asked). It then
  substitutes the Frenet form and asserts: the weights (0, 3, 0), M3 = 2 kappa^4 I3', and I3 in Frenet form.
- `to_log.py`, `appendix.py`, `reduce.py`, `p1form.py`, `statement_poly.py` produce statement_P.txt, which is
  pasted into the statement verbatim.
- `check_statement.py` is the independent route. It uses sympy calculus on the explicit curve
  kappa = 1 + (3/10) cos s + (1/5) sin 2s, tau = (2/5) sin s + (1/10) cos 3s, at s0 = 7/10 with random rational
  constants, in mpmath at 50 digits. Results:
  - (V1) M126's I3 equals the statement's I, and 4i kappa^-6 E1 (M126 polynomial, J = 0) equals Phat, both to
    1e-35. The two identities above hold at a point with I' != 0.
  - (V2) The statement linearised at the unit circle: the consistency condition at aG = 0 is
    512 nu^2 Q_nu(aF^2), where Q_nu is M126's polynomial. It is consistent at nu = 4, aF^2 = 4 + 4/sqrt3, and
    inconsistent at four random points with aG != 0. This reproduces Props 7.11(b) and 7.12(b).
  - (V3) Helices solve the system. (V4) The circle condition.
- Not re-checked on this form: Prop 7.14 (the second-order obstruction). It transfers by the equivalence above.
- Known result 3 of the brief is M126's Theorem 12 at W = 0, c1 = 0. Theorem 12 is accepted in outline for small
  W != 0. Its compactness proof uses only Props 7.12(b), 7.14 at the limit circle, so it covers W = 0. A referee has
  not checked this case separately.
