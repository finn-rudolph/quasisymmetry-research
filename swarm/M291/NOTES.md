STATUS 12:10 | URGENT: BRIEF_NOTES' design reading (M13 floor ~1e-8 at aspect 6) has a units slip: M13's rho is in units of Delta = 0.087 R, the floor is ~1e-4 in E at the edge; precise QA is 3.4-9x and precise QH 2.5x above the basin laws there | now: result.md written and proofread; literature check (the non-QS sigma equation is the known omnigenous one, Plunk-Landreman-Helander 2019) | since last: identity (T) in the Boozer measure matches VMEC iota0 to <= 0.5% on precise vacuum designs (identity.txt); near-circle O(delta^2) transform form with axis closure (omega3/4.txt): QS through degree 2 at first order carries no transform (checked by field-line integration, omega_check.txt); Gamma_min ~ c(e) sqrt|w0|, c = 0.79 round, 0.53 at elongation 2.7 (crude, omega5.txt) | next: final sync and return

# M291 notes (started 10:36 EST 20 Dec, deadline 14:36)

## Plan (route chosen, 10:55)
1. Units first: M13's floor "3e-5 rho^4" uses rho in units of Delta (outboard axis-boundary distance of the DESC
   precise QA at phi=0, M5 NOTES l.88: Delta = 0.0854 with R ~ 1). BRIEF_NOTES multiplied 3e-5 by (a/R)^4. If rho
   is in Delta units the edge floor is ~3e-5 in |B| rms, not 1e-8. Verify, then build the design table.
2. Rigorous: make the soft steps (three-radius sampling, Taylor remainder) explicit in the Boozer-disk setting,
   isolate the P5 jet gap Gamma as the one nonconstructive number. State what a quantitative P5 would need.
3. Parameter dependence: w0 -> 0 rate (near-circle vacuum: transform is second order in non-circularity),
   resonances 1/2, 1/3 (method artefact vs. onset radius), nfp, helicity.

## Log
- 10:40-10:50 units. geom.py/geom.txt: LP precise QA (wout lowres) R = 1.01, a = 0.168 (A = 6.0), outboard
  Delta = 0.0879 = 0.087 R. M13's rho is in Delta units (M13 MISSION/result: "rho_i Delta from the actual axis").
  M13 b10/rho = -0.13 against precise-QA b1/sqrt(s) = 0.105-0.11, so rho ~ (0.81-0.85) sqrt(s).
- 10:50-11:00 m13_E.py/m13_E.txt: M13 spectra -> E = ||K(1/|B|)||/||1/|B|||. E/rho^4 at the edge of each optimised
  region: 2.0e-4 (.0375), 1.8e-4 (.075), 1.5e-4 (.15), 1.3e-4 (.3). E/rms ~ 5-6 (high-n modes (4,4),(5,5),(6,5)
  matter; my first hand sum gave 3.1 and was wrong).
- 11:00-11:12 design.py/design.txt, table.py/table.txt (mirror units eps_B = b_(1,N)/B00 on the surface):
  M13 QA basin E/eps^4 = 0.54 (W15b), 0.62 (W075), 0.68 (W0375); QH basin (M5 H1, M13 QW125) E/eps^3 = 0.18-0.22,
  E/eps^4 = 1.8-8.8 (third order). Public: precise QA E_edge/eps^4 = 2.4 (QAlp) / 4.5 (LPQA), QA reactor 8.2, QH
  reactor 3.0 (E/eps^3 0.51), QH 5% beta 11, HSX 520, NCSX 550, LSP53 690, QAasym 2800, LS54 9800.
  table.py's second B2b line (0.25) is invalid: B2b's lines stop at rho = .175.
- 11:05 circle.py/circle.txt (exact, sympy): first-order near-circle residual of B = grad(phi + delta chi):
  K(1/b) = delta R (R chi_R - chi_phiphi). Low-degree kernel of "residual O(rho^4)": dim 0 for |n| >= 2, rigid
  motions only for n = 1, constant (and the uniform vertical field, which opens the axis) for n = 0.
- 11:10 vander.py/vander.txt: explicit sampling constants c_samp = sqrt(lambda_*/3): .0305 (1/3,2/3,1), .0347
  (1/4,1/2,1), .0596 (1/9,1/2,1), .082 (axis + two at (0,.52,1), optimum). The m = 0 block always limits.
- 11:17 torsion.py/torsion.txt: transform-torsion bound |w0| <= T* = oint l'|tau| kappa^-2 / oint kappa^-2 on six
  design axes: |w0|/T* = 0.56 (QA lowres, QA reactor), 0.73 (QH reactor), 0.72 (HSX), 0.68 (LS54), 0.47 (NCSX).
  sigma equation with etabar from the b1 slope reproduces |w0| to 4% (QA), 1.6% (QH), 2.6% (HSX), 2.9% (LS54),
  9% (NCSX, finite beta). Sign of iota is flipped against VMEC (Z -> -Z orientation convention), magnitudes match.
- 11:25 sigma_sym.py/sigma_sym.txt (exact, sympy): theta-mean of v.d_theta x = 0 at O(r^2) equals
  (c^2/2g^2)[sigma' + (iota-N+chi')(g^4/c^2+1+sigma^2) + 2 l' tau g^2/c] up to Z2(2pi)-Z2(0) = 0; |B|_1 = kappa B0 X1;
  Jacobian gives c = Bbar/B0; QS reduction = Landreman-Sengupta sigma equation with I2 = 0. The last printed line
  (phase-drift identity) is not simplified by sympy (conjugates of real-function derivatives); it is elementary.
- 11:20 jet theorem hypotheses (365e972e): in vacuum d = 4 for every w0 != 0, no resonance exclusion; at w0 = 0,
  E = o(r^3) forces a circle AND N = 0. So the constant must vanish as w0 -> 0 only on the N = 0 (QA) branch;
  for N != 0 a degree-3 gap survives at w0 = 0. cb049dac's trace hypothesis (compact in (-2,2) minus {-1}) mixes
  w0 -> 0 (genuine, QA only) with iota0 in Z \ {0}, 1/2, +-1/3 (artefacts for the true constant).
- 11:27-11:40 identity.py/identity.txt: torsion.py and elong.py had integrated in the CYLINDRICAL angle (errors
  2-10%). In the Boozer measure, dphi_B = (B0/G0) dl, (T) with the measured normal-plane elongation reproduces
  -iota0_VMEC - N' to 0.1% (QA), 0.0-0.5% (QH reactor), 0.0% (LS54), 3% (HSX, chi' dropped), 15% (NCSX, finite
  beta). |w0|/T* = 0.51 (QA), 0.65 (QH), 0.66 (HSX), 0.62 (LS54); for single-signed torsion it equals
  2/<e+1/e>_w as (T) requires.
- 11:40 result.md written and synced (f460e10).
- 11:46-12:02 omega.py -> omega4.py: near-circle O(delta^2) on-axis transform for chi = Re[c e^{in phi}].
  omega/omega2 lacked the O(delta^2) n = 0 field (alpha ln R + beta Z) that closes the axis against the mean drift;
  their trace of G was nonzero (a giveaway). omega3 adds it: trace 0 for n = 1..6, omega = 0 on rigid motions,
  rotating ellipse gives |iota0| = 4 delta^2/n (classical). omega = Hermitian form of degree <= 2 jets, couples
  even (c00, c10, c20) with odd (c01, c11) data. omega = 0 on the wobble (only QS-through-degree-2 low content)
  and on breathing alone; the quadrature cross term is nonzero. Crude Gamma_<=3/sqrt|w0| = 0.81 (n=1), 0.79 (2),
  1.66 (3), 2.45 (4), 2.99 (5), 3.39 (6) (omega4.txt).
- 12:06 omega_check.py/omega_check.txt: direct field-line integration (Newton closed orbit, central-difference
  monodromy, Richardson in delta = 2e-3, 1e-3) reproduces G_tot of omega3 for n = 2: breathing + i wobble
  [[-0.004,-276.49],[-12.51,-0.003]] vs [[0,-276.46],[-12.57,0]]; wobble alone and breathing alone G = 0 (1e-5);
  rotating ellipse iota0 = 7.996e-6 vs 8.0e-6. breathing + i wobble alone is hyperbolic (|S| > |omega|): the
  S-cancelling O(delta^2) n = 0 Hessian is needed.
- 12:09 omega5.py/omega5.txt: elliptical near-axis surfaces (free O(delta^2) n = 0 Hessian, iota0 / cosh eta):
  crude prefactor n = 2: 0.79 (e=1), 0.66 (1.65), 0.53 (2.7), 0.39 (4.5), 0.30 (7.4), 0.18 (20), ~ e^-1/2;
  n = 1 minimum 0.72 at e = 2.7. Gamma_min = c(e_max) sqrt|w0|.
- Literature (quick): the non-QS sigma equation is the omnigenous/QI near-axis one (Plunk-Landreman-Helander 2019,
  Camacho Mata-Plunk-Jorge 2022); no explicit (T1)/(T2) found.
- Not feasible here: an M13-type outward continuation (rho_max .45-.6) to test the rho^4 extrapolation to the edge
  (M13 used 4 cores, 6 GB and 2-4 h per stall); recorded as next step.
