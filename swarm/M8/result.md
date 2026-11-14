# M8 result: P1's hidden condition O_2 (class (b))

Status 14 Nov. All rank statements exact mod p (67108859 and 33554393) unless marked float. Scripts in `swarm/M8`.

## 1. O_2 in Cartesian form (the V(B) system)

P1's kernel of M_N (linearised flatness for h = d_s g with h(B,.) = 0, tr h = 0) is, degree by degree, the space of
h = L_zeta g with zeta in

    V(B) = { zeta : div zeta = 0,  (sym grad zeta) B = 0 }          (C4's linV; 4 first-order equations, 3 unknowns)

modulo Killing fields (exact Saint-Venant on homogeneous polynomials; delta pi = 0 <=> h(B,.) = 0). Only the direction
n = B/|B| enters and the equations are LINEAR in B, so the jet matrix A_L (zeta-jets of degree <= L, equations to
degree L-1; 480 x 495 at L = 8) is linear in the Taylor coefficients of any polynomial B (e.g. rho B for axisymmetric
fields: no 1/R^2). v(x0) = d_s(E,F)(x0) is the strain S_zeta(x0) (traceless, n in its kernel: 2-dim).
Dictionary: P1's M_6 = A_7 + the 21 Raychaudhuri rows at degree 5, and these rows are exactly the left kernel of the
frozen symbol on the degree-7 rows of A_8. Hence ker M_6 = projection of ker A_8 to degree <= 7, and
**P fails at J (kernel vector with v(x0) != 0) <=> the 7-jet of n lies in Z_2 := {n : A_8(n) has a kernel vector with
non-zero strain at 0}.**  Checked: seed A (`t_counts.py`) and M9's non-symmetric class-(b) jet (`m9check.py`, float:
u = d_s x satisfies A_8(B) u = 0 to 9e-16, rank A_8 = 471 with gap 2e-7 / 1e-16, strain of u (-.34, 0, .34)).

## 2. Universality (`t_counts.py`)
Seed A, random axisymmetric (Psi, F) without force balance, and RANDOM non-symmetric polynomial fields give identical
counts: level 7: rank 336 (no syzygy), strain projection 2 (the v0-family exists for every direction field);
level 8: rank 472 (8 syzygies), strain projection 0, rank O_2 = 2.

## 3. O_2 is a 10 x 2 matrix, and {O_2 singular} has codimension 9 (not 1)
A_8'' := A_8 on the columns with zero strain at 0 (generic rank 470), coker A_8'' is 10-dimensional; O_2 := projection
of the two strain columns to coker A_8'' (10 x 2; in P1's terms coker M_6'' modulo the 60 Bianchi identities).
P1's 8 "extra syzygies" (68 = 60 + 8) are the 10 - 2 directions of this cokernel missed by the strain columns; they are
forced by the column count (rank M_6 <= 163 by Lemma S), not identities, and they do not persist on {rank O_2 = 1}.
**Proposition.** Z_2 is an irreducible subvariety of codimension 9 of the 240-dim space of 7-jets of direction fields.
Proof (exact ingredients). Witness map: (n, zeta) with zeta in ker A_8(n), S_zeta(0) != 0 forces div zeta = 0 and
det S_zeta = 0 to degree 7, and n = ker S_zeta (S_zeta(0) traceless with det 0 has rank 2). So Z_2 is the image of
W' = {zeta : div zeta = 0, det S_zeta = 0 to degree 7, S_zeta(0) != 0}: a tower of affine bundles (at degree d both
conditions are linear in zeta_{d+1}, of full rank: div and (S_d)_nn) over the irreducible 4-dim cone
{S0 traceless, det 0}: irreducible of dim 495 - 240 = 255. Fibres contain an open part of ker A_8(n), of dim
>= 23 (6 Killing + 12 frozen degree-8 + 5 Lemma S) + 1, so dim Z_2 <= 231; at F_p-points of W' (zpoint.py, seeds
0-4, both primes) rank A_8 = 471 (fibre 24), so dim Z_2 >= 231. Tangent check at those points: left kernel 9, the
conditions w^T A_8(dB) zeta have rank 9; the degree-7 coefficients of B alone already span all 9 (an order-7 system).
Level 9: rank 635, codim 25 (`zpoint.py 2 9`); count codim Z_L = 4 C(L+2,3) - 3 C(L+3,3) + L + 16 = 9, 25, 48:
the generic determinantal value at every level.
**Accidents.** Z = {rank A_8 <= 471} also has hypersurface components (a fully random line: content of degree 40,
including |B(0)|^2; they involve only the <= 3-jet of n, lines varying degrees 4..7 miss them); at the F_p-root
rank O_2 = 2 (zero-strain extra kernel vector): accident type, P holds (`zline.py`, `zline_full*.py`).

## 4. Consequences
0. **Theorem A with a codim-9 exceptional set.** P fails exactly on Z_2, and v(x) in ker M_6(J(x)) for every solution
   (P1's identity). Hence v(x) = 0 wherever the 7-jet of n is outside Z_2, and if at one point x1 it is outside the
   closure of Z_2 (an irreducible variety of codim 9), then v = 0 near x1 (u = k(psi) x Killing there). This replaces
   Theorem A's R (complement of Z, which contains accident hypersurfaces) by the complement of closure(Z_2): accident
   jets are rigid unless they are limits of flexible jets (M6's Prop C* is a local criterion for exactly that), and
   class (b) is precisely: the direction-field 7-jet lies in closure(Z_2) at every point where u is not Killing.
   In Cartesian form the statement uses only u in V(B) (C != 0, label with S_u B = 0, u of class C^8): if the 7-jet
   of B/|B| at x1 is outside closure(Z_2), u is Killing near x1 (no further use of force balance; cf. C4's remark).
1. Class (b) is NOT "det O_2 = 0 at every point" (one scalar PDE): it requires the 7-jet of the direction field to
   lie in the codim-9 variety Z_2 at every point (and in Z_L, codim 25, 48, ..., at the next levels). Equivalently:
   u is an admissible non-Killing symmetry (div u = 0, det S_u = 0, n = ker S_u), Burby et al.'s condition; Z_L is its
   jet shadow. This explains why F_p scans along 1-parameter symmetric families never met a P-failure (codim 9),
   while accidents (codim 1) were met.
2. M4's route fails pointwise: on Z_2 the kernel of O_2 is the 1-dim strain S_*(n), fixed by the 7-jet of n, while
   grad psi ~ n x u(x0) depends on the QS structure; at M9's class-(b) jet (rank M_6 = 162, M_6 v = M_7 v = 0)
   ker O_2 = (E_s, F_s)(0) = (1, 3.108), so U_s = E_s/b != 0. No pointwise reason for U_s = 0.
3. On Sym (`zline_sym.py`, a random line in the space of ALL axisymmetric direction fields, B(0) fixed): the content
   of the maximal minors of A_8 (degree 13) equals that of A_8'' (degree 13), quotient constant; the F_p root is an
   accident (rank O_2 = 2); the linear factor fits L3's accident (affine in third-order Cauchy data). So P-failure has
   no hypersurface component in Sym (codim >= 2 there, <= 9 near any common point with Z_2): there is no
   "det O_2 on Sym" to factor, per Fourier mode or otherwise (the 2D mode system at level 8 is 144 x 135, again a
   non-square count). Generic symmetric equilibria (C != 0) are rigid at every point by S4.0.
4. Next target for class (b): the witness/strong-QS formulation. With L_u n^flat = 0 (normalised label), V(n) for u
   is equivalent to [u, n] = 0; in the twisted case u = (c curl n + n x grad c)/(n . curl n) (C4 L7), so class (b)
   without force balance is the system (curl n).grad c = 0, div u_c = 0, [u_c, n] = 0 for (n, c) (4 equations, 3
   unknowns; C4's Conjecture T), plus |B| and force balance; M9's chart (stage 11) is the force-balance version.

## Files
zj.py (V(B) jets mod p, series), seeds.py, t_counts.py (R1), zline.py / zline_full.py / zline_full_roots.py (lines,
contents of maximal minors), zpoint.py (witness points, tangent codim), m9check.py (M9's jet), zline_sym.py (Sym lines).
