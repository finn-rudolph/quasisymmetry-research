# C2 notes (zero parallel current, B = g grad h)

Status (round 1, 11-12): main structural result found by hand (axis rigidity, see below); proof being
written to `proof_axis_rigidity.md`; sympy checks pending.

## Structure of a J.B = 0 equilibrium (all derived by hand, short proofs in proof file)
- [J,B] = 0, L_J B^flat = 0, div J = 0. If |B| is not constant on the surfaces, all J-lines are closed
  (else dense on the torus and |B| = const there). u~ := T(p) J / 2pi (T = period) generates a circle
  action; u~ preserves B, B^flat, vol, p. Strain S = sym grad u~ satisfies S B = 0, tr S = 0.
- B-lines are geodesics of the flux surfaces; J-lines are their geodesic parallels; |u~| is the Jacobi field.
- Symmetric iff S = 0.
- Regular axis (B != 0 on it): impossible on a closed axis (u~ = 0 on axis, S t = 0 gives grad(u~.t) = 0,
  so the J-loops are untilted and grad_perp |B| = 0, i.e. curvature 0).

## MAIN RESULT (CLAIM until written and checked): axis rigidity
Hypotheses: J.B = 0 equilibrium, C^2, closed axis Gamma with B = 0 on it, normal linearisation
B = M x_perp nondegenerate elliptic.
1. S = 0 on Gamma (B/|B| takes all normal directions) => u~ = U0 t, U0 const, grad u~ = rotation Omega.
2. First normal derivative of S: S_1(x) (M x) = 0, traceless => S_1 = q (gradP (x) t + t (x) gradP), P = p^(2).
   Then d_i d_j u_k = d_i S_jk + d_j S_ik - d_k S_ij on Gamma gives kappa' = 0, omega_t' = 0,
   kappa (U0 tau - omega_t) = 0: axis is a helix; closed => round circle, and u~ = xi + O(r^2), xi = d/dphi.
3. Induction (cross-section ellipse not a circle, alpha != gamma): if delta = u~ - xi = O(r^n) then
   delta_n = c(phi) P^{n/2} e_phi (n even) or 0; next order: strain e of delta_perp,(n+1) must be polynomial,
   which forces c' = k(phi) c; period normalisation gives mean(c) = 0; so c = 0. Hence delta is flat on Gamma.
4. Analytic => u~ = xi everywhere => axisymmetric. Smooth non-analytic: only "flat" follows (open, lane C8).

## Open in my lane
- circular cross-section at the axis (alpha = gamma): induction step needs Saint-Venant instead of divisibility.
- degenerate axis (B vanishing to higher order), toroidal shell without axis, non-analytic smooth.

## Dead ends / trivial cases checked by hand
- B-lines straight (h = distance function, leaves parallel surfaces): only theta-pinch (leaves planes).
- leaves h = const spheres: axisymmetric poloidal only. Leaves planes: ruled, not toroidal.

## Next
- write proof file; sympy check of the divisibility step and of the strain form; post LEMMA.
- then: circular case; shell case (S^1 action without axis); read src/jet2d_secular.py for the phi^2 mode.
