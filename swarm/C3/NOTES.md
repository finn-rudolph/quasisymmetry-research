# C3 NOTES (|B| constant along closed field lines; Schief / Gavrilov class)

Status (11-12, round 1): MAIN LANE DEAD BY PROOF. Resonant quasisymmetry (B.grad|B| = 0) on nested pressure
tori implies isodynamic; impossible around a regular axis. Proof: `lemma_resonant_isodynamic.md`.
Now on the only survivor: force-free (grad p = 0) resonant fields = unit-speed steady Euler flows with
closed lines. After that: non-resonant closed-line pivot.

## Reduced equations (derived, consistent with Schief 2003 as remembered; not yet checked against the paper)
B = b t, t.grad b = 0  =>  div t = 0, kappa n = grad P / b^2, P = p + b^2/2; b, P, p constant on lines.
Lines are geodesics of the P-surfaces. Coordinates (s, beta, P), B = grad beta x grad P, s = arclength,
gauge r_beta perp t. Then r_beta = b kappa binormal: with dT = b dbeta at fixed P,
    r_T = r_s x r_ss   (vortex filament eq. = potential Heisenberg spin eq.; each P-surface is a Hasimoto surface)
    r_ss . r_P = 1/b(T,P)^2   independent of s   (Jacobian condition).
4 equations for 3 unknowns. Freedom P -> Ptilde(P), i.e. B -> f(P) B (Gavrilov), ptilde = int f^2 dP - f^2 b^2/2.
r_P = alpha t + beta n + gamma binormal with kappa beta = w := 1/b^2, alpha_s = w  (alpha = w s + alpha0(T)).
Linearised LIE in the Frenet frame (derived by hand, to be machine-checked):
    alpha_T = -2 kappa tau beta - kappa gamma_s + kappa_s gamma
    beta_T  = -gamma_ss - 2 tau beta_s - tau_s beta + (kappa_ss/kappa) gamma
    gamma_T = beta_ss + kappa^2 beta - (kappa_ss/kappa) beta - 2 tau gamma_s - tau_s gamma
With beta = w/kappa, gamma = kappa h:  h_s = -(w_T s + alpha0' + 2 w tau)/kappa^2,
    h_T + 2 tau h_s = w [1 - 2 kappa_ss/kappa^3 + 2 kappa_s^2/kappa^4];
cross-differentiation gives one extra PDE on (kappa, tau) of each leaf, beyond NLS.

## Done
1. LEMMA (proved, `lemma_resonant_isodynamic.md`): for closed lines with B.grad b = 0, dL = -(L/b^2) dP on
   the space of lines (first variation of length + kappa n = grad P/b^2). Hence b = b(P), p = p(P):
   isodynamic wherever grad p != 0; if grad p = 0 then b L = const. Toroidal theorem: nested pressure tori +
   B.grad b = 0 => isodynamic; no regular axis possible.
   Remark: the symmetric members of the class are isodynamic anyway (axisymmetry + B.grad b = 0 => b = b(psi)
   or purely toroidal field, which has no toroidal equilibrium).

## Dead ends
- Non-isodynamic resonant QS with grad p != 0, on a solid torus or a shell: dead (Lemma). The mission's
  "p and P independent, lines = intersections of p-tori and P-ribbons" cannot happen with closed lines.

## Next
1. Force-free resonant sub-case: unit vector field t, div t = 0, (t.grad)t = grad phi (phi = ln b), closed
   lines, solid torus with regular axis, no symmetry. Reduced: r_T = r_s x r_ss, r_ss.r_phi = 1, L = Gamma e^-phi.
   Vacuum sub-sub-case: chi harmonic with grad chi . grad |grad chi|^2 = 0 (harmonic and infinity-harmonic;
   level sets are minimal surfaces with lapse constant along normals). Known: chi = a phi + b z.
2. Literature: Schief 2003; unit-speed Euler flows; Palumbo uniqueness.
3. Pivot: non-resonant closed lines (rational iota, B.grad B != 0).
