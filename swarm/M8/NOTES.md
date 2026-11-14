# M8 NOTES (hidden condition O_2 of class (b))

STATUS (14 Nov, start): reading done; building O_2 in the zeta-formulation (below). No results yet.

## Key reformulation (by hand, to be checked numerically first)
P1's kernel of M_N = linearised flatness for h = d_s g with h(B,.) = 0, tr h = 0 (delta pi = 0 <=> h(B,.) = 0).
Formally h = L_zeta g (Saint-Venant, exact degree by degree), so ker = V(B)/Killing,
V(B) = {zeta : div zeta = 0, (sym grad zeta) B = 0} (C4's linV, 4 first-order eqs, 3 unknowns).
- Only the DIRECTION of B enters, and the equations are LINEAR in B: with B any polynomial field (e.g. axisymmetric
  Btil = grad Psi(rho,z) x xi + F(rho,z) xi, xi = (-y,x,0), rho = x^2+y^2: no 1/R^2) the jet matrix has entries
  linear in the Taylor coefficients of B. No flatness constraint on the background: every direction-field jet is a
  legitimate background, so "squareness at non-symmetric jets" can be tested at random jets.
- v(x0) = d_s(E,F)(x0) <-> strain S_zeta(x0) (traceless, B in kernel: 2-dim). E = g^{psi psi}:
  E_s = -2 S(grad psi, grad psi) (raised), U = g_ss = (E + C^2)/b so U_s = E_s / b. M4's direction (0,1) <=> E_s = 0
  <=> grad psi is a null direction of the strain (principal axes of S at 45 deg to grad psi).
- P1's row truncation (2nd-order rows to N-2, Raychaudhuri to N-1) = V(B) to degree N (zeta to N+1) plus the first
  integrability condition of V(B) (the Raychaudhuri combination, which does not see zeta_{N+2}) to degree N-1.
  C4's level L (zeta-jets of degree L, eqs to L-1; 480 x 495 at L = 8): d(K) = 8 at L = 7 (v0-family alive),
  6 = Killing at L = 8. So O_2 = obstruction from level 7 to level 8 in the zeta-formulation.
- Canonical test: A_L = jet matrix, A'' = A_L restricted to columns with zero strain at x0 (keep rotations),
  a_s = images of two strain basis vectors. rank O_2 = rank[A''|a_s] - rank A''. det O_2 != 0 iff difference = 2.

## Plan
1. zj.py: V(B) jet matrices mod p (B polynomial, base point 0). Reproduce C4 (L = 7, 8) and compare with P1 seed A.
2. O_2 at symmetric seeds; det O_2 along lines (polynomial in lambda via determinants of random compressions,
   gcd of two compressions; separate accident factor = gcd of minors of A'').
3. Random (non-symmetric) direction fields: does the v0-family exist at level 7 for every B? squareness; zeros of
   det O_2 on random lines; ker O_2 (strain direction S_*) there.
4. M4's question: at det O_2 = 0, is grad psi a null direction of S_*? (needs u, psi: for QS, u from C4 Lemma L7.)
