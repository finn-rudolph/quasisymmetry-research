# L2 notes: closed toroidal field lines around a regular axis, weak definition (W)

Status (11-13 23:35): started. Plan and first hand results below.

Definition used throughout: (W) = symmetry-field / triple-product form; with all lines closed it means
"all lines of a surface carry the same |B| profile up to a shift" (C1 zero_axis_rigidity.md sec. 0).
NOT the Boozer form (B). Every result below says which form it concerns.

## Hand results so far (to be checked by code)

H1. Reformulation (closed-line coordinates of C1: X(rho,theta,zeta), B = lam(rho) X_theta, theta along the
    lines, zeta labels lines, (W) gauge E = |X_theta|^2 = E(rho,theta)). MHS + (W) + closed lines <=>
      (a) d_zeta E = 0, (b) d_theta g_{theta zeta} = 0, (c) d_theta Jac = 0,
      (d') d_theta d_zeta g_{rho theta} = 0,  (e) zeta-mean of radial force balance.
    Proof of (d'): div J = 0 with J^rho = 0 (from (b)) and Jac J^zeta = -p'/lam + delta gives
    d_zeta delta = -d_theta(Jac J^theta), and Jac J^theta = lam d_zeta g_{rho theta} - d_rho(lam g_{theta zeta}).
    So (d') <=> D = -J.B/B^2-part constant along lines. Same structure as C6/C3 normal form with W = w1(p,t)+w2(p,s).
H2. Near a regular axis with B0 = |B| on axis NOT constant, the shift H(rho,zeta) cannot wind, so lines must
    close after ONE toroidal turn (iota = N integer); M >= 2 forces B1 = 0, i.e. a straight axis. If B0 is
    constant, H may wind: that branch is QS-like near the axis (Garren-Boozer count applies, only constants
    per order). Lead 2 = the non-winding branch; it contains NO symmetric solution (axisymmetric ones are
    in the winding branch), so any solution in it is automatically non-symmetric.
H3. Near-axis tower in closed-line coords, X = r0(theta) + sum r^n X_n(theta,zeta), X_n = P_n + T_n t:
    order 1: sigma T_1 = c_a cos z + c_b sin z (consts), kappa.A_perp = -c_a sigma'/sigma^3, kappa.B_perp =
    -c_b sigma'/sigma^3, Jacobian const: one free function (ellipse angle). (= C1 item 10; sigma = B0/lam0.)
    Order n: (a),(b),(c),(e) determine X_n up to F_n free functions (F_n = 1 odd n, 2 even n), and (d') at
    r^{n-1} with (b) at r^n gives a condition on X_1..X_{n-1} only:
      Phi_n = sum_{m=1}^{n-1} [ m d_z(X_m . d_th X_{n-m}) - n d_th X_m . d_z X_{n-m} ]  is theta-independent.
    Top zeta-harmonic of Phi_n vanishes identically (hand proof: complex amplitudes, sum telescopes), so
    C_n = n-1 function conditions at order n. Phi_2 = A.B' - A'.B = const (linear ellipse ODE; its
    periodicity fixes the on-axis current: closure iota = N is automatic).
    Count (functions of theta): data = axis (2) + B0 profile (1) = 3. Cumulative 3 + sum_{m<n} F_m - sum_{m<=n}(m-1):
    Phi_2: 3, Phi_3: 3, Phi_4: 1, Phi_5: -1, Phi_6: -5. Agrees with a Garren-Boozer-type count in Boozer coords.
    Pointwise conditions at the inflection points of the axis (kappa = 0 where B0' = 0) come on top.
    => heuristic: consistent through order 3, overdetermined at order 4 (Phi_5) by one function.

## Plan
1. Code check of H1 (twisted pinch, an axisymmetric closed-line case), H3 identities and first order (sympy).
2. Numerical tower solver (JAX, Cartesian components, Fourier in theta, trig in zeta): solve through
   Phi_4 (expect solutions) and Phi_5 (expect a resolved floor), vs. number of theta modes.
3. If Phi_5 is solvable: push on, build a candidate, test with A04's moments and qsdiag.

## Files
(none yet)
