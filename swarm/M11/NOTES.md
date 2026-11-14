# M11 NOTES (Theorem B completed; continues M6, L3)

STATUS (14 Nov, ~14:30): item 1 DONE: theorem.md Sections 1-4 (closed form of the accident set, (A3) proved on Sym,
cross-checks). Next: grad P = 0 (item 2), then weak G1, B2' (b).

## R1. The accident set in closed form (pwave.py, pwave2.py, pwave3.py symbolic; mucheck.py exact mod p via M8's zj)
Cartesian form (M8, accepted): ker M_N <-> V(B) = {div z = 0, (sym grad z) B = 0}; top block of M_N <-> z of degree
N, N+1 with V(B) at degrees N-1, N and the compatibility K at degree N+1 (solvability for z_{N+2}).
Frame: base point 0, B = (Bx, By, 1) (direction only), curvature of the line a = (al, 0) (rotation),
B1 = (p1x x + p1y y + al z, q1x x + q1y y, 0), Q2_zz = coeff of z^2 in By.
Frozen operator L0 (B = e_z) on homogeneous polys: ker at z-degree m = {(-z f_x + chi_y, -z f_y - chi_x, f)}, f harmonic
deg m, chi deg m+1 in (x,y): m+4 dims; complete compatibility K(E,D) = d_z(d_x E0 + d_y E1) - d_z^2(D - E2/2) - Lap2 E2/2
(onto, K L0 = 0, dim coker = C(d,2): hand proof).
- Plane wave z_N = (0, x^N, 0): extends through the top block iff mu = 0,
      mu := 2 Q2_zz + al (p1y + q1x)   (obstruction = N(N-1) mu x^(N-2) z, N-independent; symbolic N = 2..6)
  Invariant form: mu = kappa (tau + <N, grad_b n>) = <r''', b> + <k, grad_b n>  (k = grad_n n, r''' = grad_n k,
  b = binormal), i.e. kappa*tau + kappa*(sigma_Nb - omega/2), omega = n.curl n, sigma = transverse shear of n.
- The other 4 symbol modes: obstruction block-triangular (z^2 rows see only the f-modes, F2; z rows minus x^(N-2)z
  see the harmonic chi-modes, C1'); all 2x2 minors of F2 and C1' = const * al^2 * |sigma|^2,
  |sigma|^2 = (p1x - q1y)^2 + (p1y + q1x)^2 (transverse shear). Symbolic at N = 4, 6.
  => for al != 0, sigma != 0 (real): dim ker Q_N = 5 + [mu = 0]: A = {mu = 0} exactly; sigma = 0: deeper (>= 2 extra).
- Exact check (mucheck.py, M8's A_8 = P1's M_6, mod 67108859): generic 472/470; mu = 0: 471/469 (extra vector from
  degree 6 = top block, P holds); sigma = 0: 470/468; both: 469/467.
Consequence for (A3): on Sym, mu is affine in the free 3rd-order Cauchy data with coefficient T_harm(v, v, w)/(R|B|)
(v = n_pol, w = rotated b_pol): non-zero functional iff n_pol != 0 (grad psi != 0) and b_pol != 0 (automatic if F != 0).
So A cap N = {mu = 0} is a smooth hypersurface at EVERY accident with al != 0, sigma != 0: (A3) proved (to write up,
and to check d mu on GS jets exactly).

## R2. Closed form on GS jets = M6's exact accidents (theta.py, gsmu.py; exact mod p, both primes)
Frame-free polynomial version (no square roots): V = (B.grad)B, s = B.V, beta = |B|^2, D1 = grad B, D2 = Hess B at 0,
   Theta~ = beta <D1 V + D2(B,B), B x V> + <beta V - s B, D1 (B x V)>  (= beta^4 kappa mu; checked in the frame).
gsmu.py builds L3's GS jets (gs_phi) in Cartesian form (M8's axi) with M6's random parameters:
 seed 11 (p = 67108859): Theta~ affine in g_2, root g_2* = 56229855 = M6's exact accident t* (found in P1's adapted
   coordinates by a degree-1 minor of Q_4); rank A_8 = 471 there (472 at random g_2), A_8'' 469 (P holds);
   d Theta~/d g_2 != 0, d Theta~/d f_3 != 0; shear != 0.
 seed 12 (p = 33554393): root 18828355 = M6's t*; same ranks.
Three independent codes agree (P1/L3/M6 adapted coordinates, M8 Cartesian A_8, closed form).

## R3. Isodynamic-type points are on Theta = 0 (isotheta.py, exact mod 67108859, seed 13)
GS jet forced to b_t = b_tt = 0 at x0 (M6's ISO2 solves): Theta~ = 0 exactly (random: != 0; b_t = 0 only: != 0).
So M6's R4/R9 (|B| constant to 2nd order along the line => accident) is the closed form: on Sym, {b_t = b_tt = 0}
lies in {Theta = 0}. A locally isodynamic region lies entirely in A ((A1) must fail there: kernel grows).

## Plan
1. DONE (theorem.md). Earlier plan: (A3): write-up (theorem.md); exact check of mu at M6's GS accident (seed 11) and of d mu along g_2; helical analogue.
2. grad P = 0 (a_perp = 0): local regularity; then hypothesis (b) of Cor B2' follows.
3. Weak G1.
