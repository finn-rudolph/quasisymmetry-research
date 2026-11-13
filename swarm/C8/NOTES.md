# C8 NOTES (non-analytic, glued and weak solutions)

Status (11-12, after restart 22:20): junction lemma written with proof; closed-form search for a compactly
supported non-isodynamic axisymmetric torus is DEAD (polynomial class); now building it numerically
(free-boundary Grad-Shafranov, linear profiles, B Lipschitz). Sync every 10 min.

Notation: GS = Grad-Shafranov, Delta* psi = -R^2 P(psi) - G(psi), P = p', G = F F', B = grad psi x grad phi + F grad phi.

## Results

- R1 LEMMA (proof: LEMMA_junction.md). C^1 equilibrium, nested tori, finitely many shells each (a) Killing-
  symmetric and determinate (p' != 0 or lambda' != 0 densely), (b) Beltrami/vacuum, (c) B = 0. Two (a)-shells with
  non-proportional Killing fields are always separated by a (c)-shell (open set with B = 0). Steps: symmetric
  shells have rotation symmetry and invariant boundary tori; a torus is not invariant under two rotation
  groups; Beltrami shells in between inherit both symmetries by unique continuation and then vanish.
  For weak solutions only "(a)|(a) adjacent is impossible" survives; (a1)|vacuum shell|(a2) with current sheets
  is not excluded (the vacuum shell would have to be a non-symmetric QS vacuum field: lane C7).
- R2 (by hand; n = 2 case confirmed by sympy, polysearch.py, polysearch_n2.txt) No closed form psi = w^n with w
  polynomial in (R^2, Z): the quartic case reduces to w = w(R^2 + lambda Z) or a quadric of revolution
  c0 + c1 R^2 + c3 Z^2 + c6 Z; higher degree is excluded because the top-degree part would make w_top^n a
  homogeneous solution of Delta* = 0, which has only simple factors. No closed toroidal zero level.
- R3 (by hand) Reparametrisation freedom is exactly the Palumbo geometry: if Delta* w = alpha(w) + R^2 beta(w) and
  |grad w|^2 = gamma(w) + R^2 delta(w) (gamma' = 2 alpha), then for every h and constant kappa
  B = h'(w) grad w x grad phi + sqrt(kappa - h'^2 gamma) grad phi is an equilibrium, |B|^2 = h'^2 delta + kappa/R^2.
  kappa = 0: Gavrilov / Constantin-La-Vicol cutoff, isodynamic. kappa != 0: not isodynamic, but B tends to the
  vacuum field sqrt(kappa) grad phi where h' = 0, never to 0. So "B = 0 on the boundary + this freedom" = isodynamic.
  For any other foliation h is fixed up to 2 constants; the boundary is a free boundary.
- R4 (by hand, standard) Stress-tensor identities for a field with compact support away from the axis
  (T = BB - (p - p_out + B^2/2) I, int T : grad V = 0): V = e_R/R gives  int (B_phi^2 - B_R^2)/R^2 dV = 0.
  So swirl is necessary (no compactly supported axisymmetric equilibrium with F = 0; known for Euler), and the
  leading-order hoop-force balance of a thin torus is  int B_pol^2 dA = 2 int B_tor^2 dA.  Virial:
  int (p - p_out) dV = -(1/6) int B^2 dV (the outside pressure is higher).
- R5 (by hand) Regularity ladder for B = 0 on the boundary curve (distance d): psi ~ d^2 with RHS(psi=0) != 0 gives
  B Lipschitz; psi ~ d^k needs RHS ~ psi^(1-2/k) (C^(k-2,1)); psi ~ exp(-1/d) needs RHS ~ psi log^4(1/psi)
  (C^inf, Osgood integral converges). All exact in a cylinder (any compactly supported B_theta(r), B_z(r)).
- R6 (by hand) Linear model for a solid torus: Delta* psi + (k^2 + b R^2) psi = beta R^2 - g
  (p = -beta psi + b psi^2/2, F^2 = k^2 psi^2 + 2 g psi), overdetermined psi = d_n psi = 0 on the unknown boundary.
  Planar limit: disc of radius a = j_11/k_e (first zero of J_1), k_e^2 = k^2 + b R0^2, c = beta R0^2 - g,
  psi0 = (c/k_e^2)(1 - J0(k_e r)/J0(j_11)). Solvability of the m = 1 mode (hoop force) at first order in a/R0:
  1.5 c + 2 g = 2 (b R0^2/k_e^2) c. F^2 >= 0 needs g >= 0, k^2 >= 0, hence 0.75 <= b R0^2/k_e^2 <= 1: the R^2 psi
  term (b > 0) is necessary. Simplest member (k = 0): Delta* psi + b R^2 psi = beta R^2 - g, g = c/4, beta R0^2 = 5 g.
- R7 (by hand) Shell piece (annular cross-section): psi monotone 0 -> psi1 with grad psi = 0 on both curves,
  F^2 = k^2 psi (psi1 - psi), p = P0 psi + P1 psi^2/2: Delta* psi + (P1 R^2 - k^2) psi = -P0 R^2 - k^2 psi1/2.
  Planar limit c/k_e^2 + alpha J0 + beta Y0; three parameters <-> (R0, a, b). A shell with psi = 0 on both sides
  would need a critical circle inside: overdetermined, avoid.
- Literature: Dominguez-Vazquez, Enciso, Peralta-Salas (arXiv:2005.04380): piecewise smooth compactly supported
  axisymmetric Euler flows WITH swirl, discontinuous across the boundary surface (in MHD terms |B| constant on
  the boundary torus, current sheet), not localizable = not isodynamic. No-swirl compact support impossible
  (same paper's context; R4). Gavrilov (arXiv:1810.08020), Constantin-La-Vicol: smooth, localizable = isodynamic.
  Not found in the literature: continuous (B = 0 on the boundary) non-isodynamic compactly supported tori.

- R8 (numerical, in progress) Free-boundary solutions of the linear models exist and converge spectrally:
  solid torus (torus_fb.py, aspect 3): beta = 4.89587 (planar prediction 5), rho_0 = 0.3297, boundary/PDE
  residuals 2e-4 (N=16, M=6) -> 2e-7..8e-7 (N=24, M=14); shell (shell_fb.py, a=0.15, w=0.06, R_c=1):
  P0=-2497.8, P1=4747.8, k2=1367.4 (planar balance), residuals 1e-6..1e-5 at Nr=16, M=8, psi monotone.
  These are approximate solutions of a free-boundary problem (no closed form); evidence for existence =
  spectral convergence + first-order solvability (R6). Fat shells (a=0.3, w=0.12) did not converge from the
  planar guess; slender ones do.

- R9 (numerical) Composite assembled and checked (composite_check.py, composite_check.json): inner solid torus
  (aspect 10, torus_A10_N24: beta=4.99238, boundary residual 7e-13/2e-11, PDE 8e-10) about the z-axis + outer
  shell (a=0.15, w=0.06, N22: residuals 1e-8..8e-8) about an axis tilted 1 deg and shifted 0.01; field-free gap
  of width 0.031..0.066 between them, B = 0 outside. qsdiag on 3 surfaces per piece: div 1e-14/1e-13, force
  residual 3e-12..1.5e-10 (torus), 6e-10..2e-8 (shell), QS residuals at the accuracy of the pieces (axisymmetric),
  Bvar = 2.4%, 1.5%, 0.4% (torus) but only 0.07-0.1% in the shell with F^2 = k2 psi(1-psi).
- R10 (by hand) Why: first-order variation of B^2 on the surface of radius r of a thin compactly supported torus
  is  delta(B^2) = -(2 cos(theta)/(r R0)) I(r),  I(r) = int_0^r (2 B_z^2 - B_theta^2) r' dr'  (from the Shafranov
  shift equation + cylinder force balance); I(edge) = 0 is the hoop-force balance. So the pieces are
  non-isodynamic at first order in a/R0 unless B_theta^2 = 2 B_z^2 pointwise, which happens to hold for the
  sinusoidal thin shell with F^2 ~ psi(1-psi). Fix: F^2 = k2 psi(1-psi)(1+sigma(2psi-1)), sigma=0.6 (running).

## Dead ends

- Closed form via polynomial w (R2). Circular cross-sections (toroidal coordinates): (C-c)^3 divisibility fails.
- Solov'ev with one surface of constant |B| (sharp-boundary piece in closed form): forces the level psi = 0 to be
  R = 0 (hand computation, symmetric quartic).
- Hybrid "isodynamic boundary layer + non-isodynamic core" inside Palumbo geometry: kappa is a global constant.
- Smooth junction with B != 0 between different symmetries (R1).
- Sharp boundary S non-symmetric with B != 0 on both sides: needs closed-line vacuum layers with non-symmetric
  surfaces, which are not QS (|B| = b(psi1, theta_B) depends on both Boozer angles on such a surface).

## Next steps

1. torus_fb.py: numerical free-boundary solution of the k = 0 linear model (solid torus), check B continuous,
   non-isodynamic, force balance; then shell_fb.py; then assemble the composite with tilted axes and run qsdiag.
2. Weak solutions summary file (which of conditions 1-4 hold): WEAK.md.
3. If time: C^k / C^inf version (non-Lipschitz profiles) at least to first order in a/R0.
