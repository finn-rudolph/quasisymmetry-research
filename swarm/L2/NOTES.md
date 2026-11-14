# L2 notes: closed toroidal field lines around a regular axis, weak definition (W)

## SUMMARY (11-14 01:30) -- read this first
Definition met by everything here: (W) only (symmetry-field / triple-product; with closed lines: all lines of a
surface carry the same |B| profile up to a shift). Not the Boozer form.
1. Reformulation (proved, sympy-checked): MHS + (W) + closed lines <=> map X(rho,th,z) with d_z|X_th|^2 = 0,
   d_th g_thz = 0, d_th Jac = 0, d_th d_z g_rho,th = 0, plus the z-mean radial balance (Bianchi identity).
2. Branches at a regular closed axis (by hand): B0 = |B| on the axis constant -> shift may wind, QS-like near the
   axis, only constants per order beyond the Boozer form (Garren-Boozer count: overdetermined from order 3);
   B0 varying -> no winding, lines close after ONE turn (M >= 2 forces a straight axis), curvature ~ dB0/dl
   (inflection points), and NO symmetric member. Lead 2 = the second branch.
3. Tower (hand, identities and counts confirmed by code): order-n condition Phi_n on X_1..X_{n-1}, its top
   harmonic vanishes identically, n-1 function conditions per order; free functions 1/2 per odd/even order;
   cumulative count 3,3,1,-1,-5 after Phi_2..Phi_6 (general), planar reflection-symmetric axis: 2,2,1,0,-2.
   Galerkin rank vs nf at random points reproduces these numbers exactly (R4). Plus pointwise conditions at the
   inflection points (order 2: Z.Z'' = 0, Z = A - iB).
   => (W)-QS with closed lines around a regular axis is formally overdetermined from order 4 (non-planar axis)
      or order 5 (planar axis). Heuristic (nonlinear genericity not proved), like Garren-Boozer for QS.
4. Not achieved: a nonlinear numerical confirmation. Galerkin solves exist but ignore the inflection-point
   conditions (not smooth approximants); oversampled least squares is truncation-limited at order 1 already;
   the hidden-identity rank test at Galerkin solutions (hidden_id.py) is spoiled by ill-conditioning there.
Files: closed_line_near_axis.md (write-up), reform_check.py, first_order_check.py, tower.py, run_tower.py,
gn_tower.py, rank_random.py (+ rank_random.txt), hidden_id.py (+ hidden_id_nf*.txt), diag_tower.py.
5. Shell pivot (report lead 8), numerical, linear collocation, resolved: twisted elliptic pinch bent on a
   shell is obstructed at first order in the curvature unless the twist is uniform and locked (helical
   control); untwisted bendings along planar curves of varying curvature are formally solvable to 2nd order,
   but they have J.B = 0 (excluded class). R7, R8 below; shell_bend*.py, shell_jb.py, shell_bend*.txt.
Next (if resumed): (i) a smooth solver for the tower (frame components, exact ODE solves per order, data =
axis + B0 profile as unknowns, inflection points handled analytically) to see the order-4 obstruction as a
resolved floor; (ii) shell with other straight seeds (C1's homogeneous stream functions r^(m+1) h(th), i.e.
non-elliptic loops; the linear elliptic pinch needs lam = const), and a check that the J.B != 0 twist modes die
at second order (add a twist null vector to Y1 in shell_bend2.py).
STATUS (11-14 01:35): lane finished (returned to orchestrator). Run log below is chronological.

Status (11-14 00:40, superseded): structure + count done and confirmed by rank (R4): overdetermined from order 4/5.
Oversampled least squares is truncation-limited already at order 1 (fig-8: 2e-4 at nf=8, 5.6e-5 at 12):
not usable yet. Running instead: nonlinear Galerkin test, general class, N=4+Phi_5, nf=8 (discrete count +1,
should solve) vs nf=10,12 (discrete count -3,-7, floor expected if no identity on the solution set).
LM with L2_XS=1 (x_scale='jac') is much faster (N=3 nf=8: 132 evals). Memory: N=4 nf=8 needs SW_MEM_GB=6;
L2_CHUNK=128 computes the Jacobian in column chunks (less memory).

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

## Code results
R1. reform_check.py: Bianchi identity d_z Q4/lam = d_r Q2 + d_th F_zr for a generic map (sympy, exact), and the
    twisted elliptic pinch satisfies (a) (b) (c) (d') (e) exactly (g_thz = ab rho^2 alpha'(z): C varies per line).
R2. tower.py (+ run_tower.py): Galerkin near-axis tower, Cartesian components, th-modes <= nf, z-harmonics,
    residuals = original equations (a) (b) (c) Q4 through order N + Phi_{N+1}. Top harmonic of Phi_n vanishes for
    random X to 1e-14 (n = 2..5): identity confirmed. Planar peanut axis r = 1 + eps cos 2phi (eps = .35, 4
    inflection points), sigma from w = mu exp(-beta kappa), X1 explicit: N=1+Phi_2 and N=2+Phi_3 solve to 1e-15
    (nf = 6). N=3+Phi_4 also solves: 1.7e-14 (nf = 6, after a slow start; run_tower_s1_nf6.txt). Count +1 there: as expected.
    N=4+Phi_5 (count -1 general, 0 planar): LM (general class, from the planar N=3 solution) crawled
    9.2e-4 -> 1.6e-4 in 1500 evals (killed). Gauss-Newton with full SVD steps (gn_tower.py, planar class)
    jumped to a bad local minimum |r| = 0.88 (do NOT use full GN steps). LM planar class running:
    run_tower_sym1_N4_nf6.txt. Restart: env L2_START=<npy>,N; L2_SYM=1 planar subclass; L2_M=1 limacon axis.
    LM planar class: stuck at |r| = 0.877 (ftol) at the same point as GN.
R3. CORRECTION (00:15): Galerkin residuals (th-modes <= nf) do NOT test smooth solvability: at every inflection point
    (kappa = 0 = sigma') equation (a)_n gives pointwise conditions on lower orders that Galerkin ignores (its
    solutions then approximate singular ones). Order 2, by hand: with Z = A - iB (X_1 = Re Z e^{iz}),
    Z.Z'' = 0 at each inflection point (2 real conditions each; data must be tuned). So the 1e-15 'solutions' above
    are not evidence. Redo with oversampled residuals (all th-modes up to 3 nf: env L2_MEQ=3) and look for
    spectral decay in nf: run_tower_ov3.txt.
R4. COUNT CONFIRMED (rank_random.py, rank_random.txt): Galerkin Jacobian rank at random points, null dimension
    vs nf (it changes by 2 x (function count) per unit of nf; exact up to numerical rank, gaps 1e9-1e11):
      general, through Phi_4 (N=3):  null 22, 26, 30 at nf = 6, 8, 10        -> +1 function
      general, through Phi_5 (N=4):  null 5, 1, 0 (+3 excess at 10)          -> -1 function
      planar,  through Phi_5 (N=4):  null 9, 9, 9                             ->  0
      planar,  order 5 without Phi_6: null 12, 12; with Phi_6: 12 rows absorbed, excess 12 -> 20 -> -2 functions
    So no algebraic identities beyond the top harmonics (+ O(1) constants): the hand count of H3 is right.
    Heuristic conclusion: (W) closed toroidal lines around a regular axis with B0 varying is formally
    overdetermined from order 4 (non-planar axis) / order 5 (planar axis, reflection-symmetric), plus pointwise
    conditions at the inflection points. Not a proof (nonlinear genericity).
R5. first_order_check.py (sympy): kappa.A_perp = -c_a sigma'/sigma^3 (C1 item 10 confirmed), Jac^(1) = j1,
    Phi_2 = 2 j1 tau_v - beta^2 q' for the explicit first-order solution.
R6. hidden_id.py: rank of dPhi_5 on the tangent space of the order<=4 solution set at Galerkin solutions:
    nf=8: 57 (random nearby point 64); nf=10: 76 (random 77), but J_A at the solution has no clear rank gap
    (1.6 at nf=10): Galerkin solutions are near-singular (inflection points). Inconclusive.
R7. PIVOT to the shell (report lead 8), shell_bend.py (+ shell_bend.txt): first order in the curvature eps of the
    straight twisted elliptic pinch (a=1.2, b=.8, B ~ rho), circle of curvature eps, shell rho in [.5, 1], no
    boundary conditions, Chebyshev x Fourier x Fourier collocation, linear least squares for the first-order map.
    Untwisted control: residual 5.6e-12 (solvable). Twist alpha = .3 sin s: floor 1.3-1.5e-2 at
    (Nr,Nth,Ns) = (8,12,12),(8,12,16),(10,12,12),(8,16,12) (resolved); alpha1 = .05: 1.7e-3 (about linear).
    So A04's curvature lock is NOT an axis-regularity artefact. With the curvature vector rotating with the
    ellipse (L2_LOCK=1): same floor 1.3-1.5e-2. Controls with uniform twist alpha = s (L2_UNIF=1):
    curvature co-rotating with the ellipse (helical symmetry) 6.4e-12 = SOLVABLE; curvature direction fixed
    (rotating ellipse on a circle) 3.1 = obstructed. (alpha = s/2 is not periodic on my grid: ignore those rows.)
    So on a shell, at first order: non-uniform twist is obstructed even with the curvature locked to the ellipse
    (stronger than A04's first-order lock at an axis, which left the torsion free).
    BUT: untwisted pinch along a planar curve with VARYING curvature kappa = 1 + .3 cos s (or .05): first order
    SOLVABLE on the shell (5.8e-12), while at an axis A04 requires constant curvature. Such a curve has no
    continuous symmetry (N ~ 1/eps field periods only).
R8. shell_bend2.py (second order in eps, + Gauss-Newton on the first-order null space), shell_jb.py:
    circle control: 2nd-order residual 6.8e-10 (|S2| = 55); varying curvature kappa = 1 + .3 cos s: 6.8e-10
    (|S2| = 57): SOLVABLE through second order with the min-norm first-order map. BUT its parallel current is
    J.B = 5e-10 (zero): these shell bendings are the J.B = 0 class (automatically QS, C = D = 0), which the
    user decided not to pursue. The J.B != 0 directions at first order are the 10 twist modes delta alpha(s)
    of the null space (pairs of equal singular values), and twist x curvature is what R7 found obstructed.
    So for (W) proper (J.B != 0) the shell variant dies at first order in this setting (linear elliptic pinch,
    B ~ rho, shell rho in [.5,1]); the survivors are untwisted J.B = 0 shells (report: open point
    'zero parallel current in a shell'; formal to 2nd order here, not pursued further).
    CAUTION: pkill -f with the script name kills your own shell; use TaskStop or pgrep+kill.
    Memory: JAX needs SW_MEM_GB=4 and XLA_FLAGS single-thread, jax.clear_caches() between stages.

## Symmetric (planar, z -> -z) subclass count (hand)
Under the reflection X(th,-z) = R X(th,z) the Phi_n are odd in z: only sin-harmonic conditions survive.
Data 2 (planar curve, sigma); F_n = 0 (odd), 1 (even); C_n = (n-1)/2 (odd), (n-2)/2 (even).
Cumulative after Phi_n: 2, 2, 2, 1, 0, -2, -4 (n = 1..7): overdetermined only at Phi_6 (order 5).

## Files
reform_check.py (R1), tower.py, run_tower.py (R2), run_tower_*.txt/json (outputs).
