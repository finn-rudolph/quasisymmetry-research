# M11 NOTES (Theorem B completed; continues M6, L3)

STATUS (14 Nov, ~15:00). SUMMARY for a successor (details R1-R6, write-up theorem.md):
 1. (A3) PROVED. The top block of P1's M_N (N >= 4) in M8's Cartesian form has, for curvature kappa != 0 and transverse
    shear sigma != 0, dim ker = 5 + [Theta = 0], Theta = |B|^8 kappa^2 (tau + <N, grad_b n>) (torsion + binormal
    derivative of the line direction along the curvature direction); polynomial form without frames in theta.py.
    Symbolic (sympy, all coefficients symbolic) + exact checks (M8's A_8; M6's two exact GS accidents reproduced at
    both primes). On Sym Theta is affine in the free 3rd-order Cauchy data with non-zero coefficient (hand proof), so
    A cap N is the smooth hypersurface {Theta = 0} at every accident with C, grad p, grad P, sigma != 0. Also: the
    accident vector is the plane wave (xi_P.x)^N e_b; Lambda_Q = c dTheta [e_K]; (A4) <=> [e_K] not in im M(J0).
 2. Isodynamic-type points b_t = b_tt = 0 lie on Theta = 0 (exact). Accident hypersurface contains the grad P = 0
    locus: Theta = 2 det(a, d_z^2 B_perp/2) + O(|a|^2).
 3. G1 reduced (Prop. 5): on Sym with kappa, sigma, Theta != 0 a rank drop of M_6 needs a kernel vector starting at
    h-degree <= 2. Codimension of such 'deep' events NOT proved.
 4. grad P = 0: Lemma LR (proved; generalises Prop. C*): local regularity follows from (R1) top-supported kernel, (R2) =
    (A2), (R3) limit image of the Schur complement along every curve avoids im O. At an exact critical-point jet the
    limit image is one fixed 6-dim E along all tested curves (dims 3, 4, 6 at orders 1, 2, 3) and E cap im O = 0.
    Open: curve-independence of the limit image (then grad P = 0 jets are locally regular and B2' (b) follows).
 5. sigma = 0 jets: same as 4 (limit image fixed 2-dim, lifted at order 2, avoids im O; exact, one seed).
 Not done: proofs of curve-independence (4, 5) and of weak G1; helical seeds only by the Remark in theorem.md Sec. 2.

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

## R4. grad P = 0: a criterion and first-order data (gp0.py, gp0b.py; exact mod 67108859)
Lemma LR (proof sketch in NOTES, to go to theorem.md; generalises M6's Prop C*): J0 in Sym is locally regular if
 (R1) ker M(J0) = ker Q(L0) (all kernel vectors top-supported), (R2) = (A2), and
 (R3) D(L0) cap im O(J0) = 0 in coker Q(L0), where D(L0) = span{G(L)c : L in N near L0, c in ker Q(L0)}
      (G = Schur complement of Q(L) in bases adapted to Q(L0)) and im O = classes of M(J0)x with x such that M(J0)x
      vanishes in the rows of weight <= 4 (obstructions of lower-degree near-solutions).
 Proof: Prop C*'s curve selection + induction with an analytic frame of the kernel bundle and v = sum alpha_i b^i;
 the order-n defect of b^i is the C-part [G(Lhat(eps)) c2(eps)]_n, a Taylor coefficient of a curve in D(L0).
 For accidents D(L0) = R [e_K] and (R3) = (A4).
gp0.py seed 21 (GS jet with grad P = 0, L3's crit solve): rank M_6 157, kernel 11, all top-supported (R1 holds);
 rank Q_c 87; first-order defects {dQ(delta) c : delta in T Sym (31 GS params by dual numbers, 13 gauges, scaling),
 c in K0} span 3 dims mod im Q_c and 3 mod im M_c: (first-order D) cap im O = 0. Each random delta already gives 3.
 Reading (Cartesian): first-order defects = Raychaudhuri map of the degree-7 chi-modes under delta a, z-free K-rows
 P_5(x,y) (6) minus the 3 already in im Q_c. Only 3 of the 6 lost kernel directions are lifted at first order.
gp0b.py: full span D(L_c) from random points of Sym (span over N = span over a neighbourhood: identity theorem).

## R5. The crude span criterion (R3') FAILS at grad P = 0 (gp0b.py 21 26, exact)
D(L_c) = span{G(L)c} over random points of Sym grows by 6 per point (4 later) and fills all of C0 (74) after 16
points, so it meets im O (12-dim) in 12 dims: (R3') is useless here. Up to 13 points the span avoided im O
(dimension count 62 = 74 - 12), no information. Needed: the per-curve criterion (R3) (limit image along each curve:
first-order part D1 fixed 3-dim, D1 cap im O = 0; the other 3 lost directions are lifted at order >= 2).
Also theorem.md Sec. 5 (Lemma LR, proof) and Sec. 6 (accident hypersurface contains the critical locus:
Theta = 2 det(a, w2) + O(|a|^2), w2 = d_z^2 B_perp(0)/2).

## R6. grad P = 0, per-curve limit images (zgp0.py, Cartesian = M8's A_8, exact mod 67108859, seed 21)
Cartesian version of Lemma LR (same proof: witness u = d_s x in ker A_8 mod Killing; Lemma D: the top block (zeta-deg
>= 6, rows >= 5) sees only the 2-jet of B; u = Killing + top to order n => B xi-invariant to O(|x|^5)).
At J_c: rank A_8 466 (= 472 - 6), K0 = 23 (11 + 12 frozen zeta_8), dim C0 = 36, dim im O = 22.
Curves in the GS family (fixed axis; f, g, p varied; 2-jet of B polynomial in eps, interpolated exactly):
 2 random lines, 2 random quadratic curves: defect filtration dims [3, 4, 6, 6, 6] (orders 1..5): 3 lost directions
 lifted at order 1, 1 at order 2, 2 at order 3; the limit image Im_inf is the SAME 6-dim space E for all four curves
 (sum stays 6) and E cap im O = 0. So (R3) holds along all tested curves; Im_inf looks curve-independent
 (L -> im G(L) continuous at L_c in Gr(6, C0)). Running: seed 22 at p = 33554393 incl. a curve tangent to the critical
 locus (zgp0_s22_p2.txt).
 RESULT seed 22, p = 33554393: lines and quadratic curves again 3, 4, 6 with the same E; the tangent curve
 (a = O(eps^2)) gives 0, 3, 3, 4, 4 (orders doubled), inside E; E cap im O = 0. Random curves in the FULL 2-jet space
 (non-symmetric, B(0) moving; zgp0_s21_full.txt): the same E. So the limit image looks curve-independent even off Sym:
 if proved, P holds on a neighbourhood of n_c among ALL direction fields (n_c not in closure(Z_2)).
Also theorem.md Prop. 5 (G1 reduction): on Sym with kappa, sigma != 0 and Theta != 0, a rank drop of M_6 needs a
kernel vector starting at h-degree <= 2 (levels 4, 5, 6 are excluded by Prop. 3).

## R7. sigma = 0 jets (zgp0.py with MODE=sigma, seed 23, p = 67108859; zgp0_sigma_s23.txt)
GS jet with transverse shear 0 at x0 (affine solve in (f_2, g_1), checked affine), Theta != 0: rank A_8 470 (2 extra,
top-supported), K0 = 19, dim C0 = 32, dim im O = 22. Line, quadratic curve and a random FULL-2-jet curve: the 2 lost
directions are lifted at order 2 (dims 0, 2, 2), the limit image is the same 2-dim space for all three curves, and it
meets im O in 0. Same picture as grad P = 0: Lemma LR's (R3) holds on every tested curve (CLAIM).

## Next steps (for a successor)
1. grad P = 0: prove that L -> im G(L) (Schur complement of the Cartesian top block, affine in the 2-jet of B)
   extends continuously to the critical locus with value E (the defects at orders 1, 2, 3 come from the Raychaudhuri
   map of the chi-modes under delta a and from the degree-6 modes; identify E by row blocks). Then check
   E cap im O = 0 symbolically (or at two primes) and conclude local regularity at grad P = 0 by Lemma LR.
2. sigma = 0 jets (two extra top-block vectors): same Lemma LR test (zgp0.py with the critical solve replaced).
3. Weak G1: the deep events of Prop. 5 (kernel vectors starting at h-degree <= 2 surviving four levels).
Files: pwave.py (plane wave, symbolic), pwave2.py (all modes, random rational), pwave3.py (block structure,
symbolic; pwave3_N*.txt), pwave_out.txt, mucheck.py (exact vs A_8), theta.py (Theta), gsmu.py (GS jets, M6's
accidents), isotheta.py, gp0.py (first-order defects, P1 framework), gp0b.py (span test, fails), zgp0.py (per-curve
limit images, Cartesian), outputs *_s21.txt, zgp0_s22_p2.txt.
