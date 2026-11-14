# M8 NOTES (hidden condition O_2 of class (b))

STATUS (14 Nov, ~13:30). Main results (write-up result.md; details R1-R8 below; all exact mod 67108859 and 33554393):
1. P1's O_2 lives in the Cartesian system V(B) = {div z = 0, (sym grad z) B = 0} (only the direction n enters, linear
   in B): P fails at J  <=>  7-jet of n in Z_2 := {A_8(n) has a kernel vector with non-zero strain at 0}. Validated at
   seed A and at M9's non-symmetric class-(b) jet (u = d_s x is the witness, rank A_8 = 471).
2. Counts are UNIVERSAL (random non-symmetric fields = seed A). O_2 is a 10 x 2 matrix, not 2 x 2; P1's 8 extra
   syzygies are count-forced. Z_2 is IRREDUCIBLE of CODIM 9 (witness parametrisation zeta: div = 0, det S = 0,
   n = ker S); codim 25 at level 9. Hypersurface parts of Z = {rank M_6 <= 162} are accidents only (P holds).
3. Theorem A extends: rigid set = complement of closure(Z_2) (codim 9) instead of R; class (b) = n-jets in
   closure(Z_2) everywhere (not det O_2 = 0, one PDE).
4. M4's route (ker O_2 = (0,1), U_s = 0, C6 Lemma 2) FAILS: M9's class-(b) jet has ker O_2 = (E_s,F_s) = (1, 3.108).
Next (if continued): Sym lines (zline_sym.py) for strain-survival hypersurfaces in Sym (expect none); witness /
strong-QS formulation of class (b) (C4's Conjecture T) as the real target.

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

## R1. zeta-formulation reproduces P1/C4 and the structure is UNIVERSAL (exact mod 67108859; t_counts.py)
zj.py (V(B) jet matrix, linear in B) + seeds.py. Level L: rows 4*binom(L+2,3), cols 3*binom(L+3,3).
Seed A (P1's Solov'ev, Btil = grad Psi x xi + F xi), random axisymmetric (Psi, F random, no force balance) and a
RANDOM non-symmetric polynomial field give IDENTICAL counts:
  L=7: 336x360 rank 336 (no syzygy), ker 24, proj on K-jets [3,8,8,8,8,8,13,24], strain projection 2.
  L=8: 480x495 rank 472 (8 syzygies), ker 23, proj [3,6,6,6,6,6,6,11,23] (Killing only), strain projection 0.
So the v0-family (2 strains) exists at level 7 for EVERY direction field and P1's step N=5->6 = level 7->8.
rank O_2 := rank A_8 - rank A_8'' (A'' = columns with zero strain at 0) = 2 at all three.
Dilation covariance: entry (row deg r, col deg d) has B-weight r-d+1, so {rank O_2 < 2} is weighted-homogeneous
in the B-jet (weight of a degree-k coefficient = k); it is also invariant under B -> f B and rotations.

## R2. Lines B0 + lam*B1 (B1 homogeneous of degree k, B0 random), exact pencil (zline.py)
F = gcd of two random compressions det(R A_8(lam) C) (content of the 472-minors on the line), G = same for A_8''.
k = 7, 6, 5, 4 (random non-symmetric B0): F and G are CONSTANT (compressions have degree 6/14/.. but no common
factor): no codimension-1 degeneracy of rank A_8 met; rank O_2 = 2 on the whole line over the algebraic closure.
So a hypersurface component of {rank O_2 < 2} cannot involve the jet coefficients of degree 4..7. k = 3,2,1 next.

## R3. {O_2 singular} has CODIMENSION 9, not 1 (exact mod p; zpoint.py) -- P1's "square O_2" reading is wrong
Z_2 := {7-jets of direction fields n : V(n) at level 8 has a solution with non-zero strain at 0}.
Witness map: (n, zeta) with zeta in ker A_8(n), S_zeta(0) != 0  <=>  div zeta = 0 and det S_zeta = 0 to degree 7
(S_zeta n = 0 forces det = 0; S(0) traceless with det 0 has rank 2, so n = ker S_zeta is determined up to a unit).
So Z_2 = image of W' = {zeta deg<=8 : div = 0, det S = 0 to deg 7, S(0) != 0} under zeta -> ker S_zeta.
W' is a tower of affine bundles (both conditions are linear in the top part: div and (S_d)_nn) over the irreducible
cone {S0 traceless, det 0}: irreducible, dim 495 - 240 = 255. Fibre over n in Z_2 = ker A_8(n) (dim 23 + 1 = 24).
Image dim 231 in the 240-dim space of direction-field 7-jets: codim 9 (= 480 - 472 + 1, the generic determinantal
codim of a 480 x 472 matrix: the structure linear in B does NOT lower it).
Check at an exact witness point (zpoint.py 0): A_8(B) zeta = 0, rank A_8 = 471, rank A_8'' = 470 (rank O_2 = 1),
left kernel 9, tangent conditions w^T A(dB) zeta (w in left kernel) have rank 9 of (9 x 360); f*B directions are
tangent. So Z_2 is irreducible and smooth of codim 9 there.
Reading: P1's 8 "extra syzygies" at N = 6 (68 = 60 Bianchi + 8) are forced by the column count (rank <= 163 by
Lemma S), they are not identities persisting along Z; the obstruction on the v0-family is 9 x 1 (P1: 15 x 7 on
ker M_5), so class (b) imposes NINE independent conditions on the 7-jet of the direction field at every point
(at level 8), not one scalar PDE.  Equivalent statement: class (b) <=> u is an admissible non-Killing symmetry
(div u = 0, det S_u = 0, B || ker S_u; Burby et al.), and Z_2 is the level-8 shadow of that.

## R4. M4's route (ker O_2 = (0,1), i.e. U_s = 0, then C6 Lemma 2): FAILS pointwise
M9's class-(b) jets (M2's chart jets at X-degree 9, 10 converted to P1's coordinates; rank M_6 = 162, M_6 v = 0 and
M_7 v = 0 to round-off, v = d_s(E,F)) have E_s(0) = 1 (M2's normalisation e_s(0) = 1, m(0) = 1) and |v(0)| = 2.0-3.3.
So at class-(b) jets the kernel strain is NOT the direction (0,1): U_s = E_s/b != 0. In zeta-terms: at n in Z_2 the
kernel strain S_* is determined by the 7-jet of n, but grad psi ~ n x u(x0) depends on the 0-jet of the witness
(Killing translations), i.e. on the QS structure, not on n: no pointwise reason for E_s = 0.

## R5. Degree structure and growth with the level (zpoint.py seed L; exact)
- L = 8 (seed 1): codim 9 again; the 9 tangent conditions restricted to dB of a SINGLE degree k have rank
  [3, 9, 9, 9, 9, 9, 9, 9] for k = 0..7: the degree-7 coefficients alone span all 9 conditions (a PDE system of
  order 7 in n), so lines varying one degree miss Z_2 generically (R2 consistent).
- L = 9 (seed 2): rank A_9 = 635 = 660 - (24 structural + 1), left kernel 25, tangent rank 25 = codim of Z_9,
  equal to the count codim(Z_L) = 4 binom(L+2,3) - 3 binom(L+3,3) + L + 16  (9, 25, 48 at L = 8, 9, 10) = the
  generic determinantal codimension (rows - rank + 1). By degree k = 0..8: [3, 9, 18, 25, 25, 25, 25, 25, 16].
  So the flexible locus is a "generic" determinantal set at every level: no hidden structure lowers it.

## R6. Dictionary validated at M9's non-symmetric class-(b) jet (m9check.py, float64, scale R = .3)
swarm/M9/jets_Z_M2deg10.npz (M2's stage-10 chart jet in P1's normal form, rank M_6 = 162): Cartesian B = d_t x and
u = d_s x after series inversion (residual 1e-16).  A_8(B) u = 0 to 8.6e-16 (relative; every row degree 0..7 at
round-off); singular values sigma_471/sigma_1 = 2.2e-7, sigma_472/sigma_1 = 1.2e-16: rank A_8 = 471, so the jet is
in Z_2 with u itself as the witness; strain of u at x0: eigenvalues (-.344, 0, .344), B in its kernel (3.7e-17).

## R7. Z_A = {rank A_8 <= 471} = Acc u Z_2: hypersurfaces only of ACCIDENT type (zline_full.py, zline_full_roots.py)
Fully random line (B1 of all degrees, B(0) moving): content F of the 472-minors has degree 40, F_p-factorisation
degrees (mult) (1,2),(2,1),(2,1),(3,3),(3,3),(5,2),(6,1); |B(0)|^2 (complex isotropic cone) is one factor. Weighted lines
of degree 4..7 saw nothing, so these hypersurfaces involve only the <=3-jet of n. At the F_p-root (lam=27997635):
rank A_8 = 471, rank A_8'' = 469, rank O_2 = 2: extra kernel vector with ZERO strain (accident), P holds.
Consistent with: Z_2 = image of the irreducible witness variety W' (every (n, zeta) with S_zeta(0) != 0 is a witness),
so Z_2 is irreducible of codim 9 and has no hypersurface component; all codim-1 parts of Z are accidents.
Second prime 33554393: t_counts (A, rand) identical; zpoint seeds 3, 4 at L = 8: rank 471, tangent rank 9.

Over Q (proof sketch, all ingredients exact): dim W' = 255 (conditions at degree d linear in zeta_{d+1} with full
rank: div and (S_d)_nn; base cone {S0 traceless, det 0} irreducible of dim 4); every fibre of W' -> Z_2 contains
ker A_8(n) minus a proper subset, dim >= 23 (structural: 6 Killing + 12 frozen degree-8 + 5 Lemma-S) + 1, so
dim Z_2 <= 231; at an F_p-point of W' rank A_8 = 471 (fibre 24), so the generic fibre over Q has dim <= 24 and
dim Z_2 >= 231. Hence codim Z_2 = 9 exactly (in the 240-dim space of direction-field 7-jets), Z_2 irreducible.

## R8. O_2 is 10 x 2 (write-up: result.md)
coker A_8'' is 10-dim at generic jets (480 - 470); O_2 = projection of the 2 strain columns to it: a 10 x 2 matrix
(P1: coker M_6'' modulo the 60 Bianchi identities). rank <= 1 locus of 10 x 2 matrices: codim (10-1)(2-1) = 9, as
measured. P1's 8 extra syzygies = the 10 - 2 cokernel directions the strain columns miss (count-forced).

## R9. Sym line (zline_sym.py 0): no strain-survival hypersurface in Sym, accidents only (exact)
Random line in the space of ALL axisymmetric direction fields (Psi, F random, no force balance; B(0) fixed, degree >= 2
in (rho - rho0, Z - Z0) varied): content of the 472-minors of A_8 has degree 13, content of the 470-minors of A_8''
has degree 13, G | F_A, quotient constant. F_p-factor degrees (mult): (1,1),(2,1),(2,2),(2,3) for both (the linear
factor fits L3's accident, affine in the third-order Cauchy data). At the F_p root: rank A_8 471, rank A_8'' 469,
rank O_2 = 2 (accident, P holds). So on Sym the strain-survival set (P fails) has codim >= 2 in Sym (with Z_2
irreducible of codim 9 in the full space: <= 9 near any common point); P1's expected "det O_2 on Sym" has no
hypersurface to factor. Every symmetric equilibrium whose jet surface is not contained in closure(Z_2) cap Sym
(codim >= 2) is rigid at some point (Theorem A', result.md S4.0); generic ones at every point.

## Reproduction (each a few seconds to ~10 min on 4 cores; M8_PRIME=33554393 for the second prime)
swarm/sw run M8 swarm/M8/t_counts.py 8 A raxi rand        # R1 counts
swarm/sw run M8 swarm/M8/zline.py 7 0 rand                 # R2 weighted lines (k = 4..7)
swarm/sw run M8 swarm/M8/zpoint.py 0 8 ; zpoint.py 2 9     # R3, R5 witness points, tangent codim 9 / 25
swarm/sw run M8 swarm/M8/zline_full.py 0 ; zline_full_roots.py   # R7 (content deg 40, accident root)
swarm/sw run M8 swarm/M8/m9check.py 0.3                    # R6 (needs swarm/M9/jets_Z_M2deg10.npz)
swarm/sw run M8 swarm/M8/zline_sym.py 0                    # R9 Sym line (seed 1 at the second prime: zline_sym_1_p2.txt)
R9 at the second prime (33554393), independent line (zline_sym.py 1 -> zline_sym_1_p2.txt): content of A_8 degree 13 =
content of A_8'' degree 13, G | F_A, quotient constant; both F_p roots: rank A_8 471, rank A_8'' 469, rank O_2 = 2.

FINAL (14 Nov ~13:55): lane complete. Summary at the top; write-up result.md.
