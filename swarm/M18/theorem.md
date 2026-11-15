# M18: proved statements (vacuum witness system, jets at a point)

Setting (M16, accepted by the referee): chi harmonic, B = grad chi, u a vector field;
witness system  E:  Delta chi = 0, div u = 0, [u, B] = 0, u.B = 1.  Jets at 0: chi_k (degree k) has level k,
u_{k-1} (degree k-1) has level k; stage L = all unknowns and equations of level <= L (div u and [u,B] through
degree L-2, u.B - 1 through degree L-1); Z_L = stage-L solution set; Sigma_L = symbol at level L (depends on
B0 = B(0), u0 = u(0) only); P_d = homogeneous polynomials of degree d in (x, y, z).  F = |B|^2.

## Lemma 1 (the genuine conditions are the Taylor coefficients of Delta(u.grad F))

Let L >= 4 and X in Z_{L-1} (real or complex jet; B0 != 0, u0.B0 = 1).  Then X extends to a stage-L jet
(i.e. the level-L equations are solvable for chi_L, u_{L-1}) if and only if

    Phi_{L-4}(X) := [ Delta (u . grad |grad chi|^2) ]_{L-4} = 0        (C(L-2,2) conditions),

where the bracket is the homogeneous degree-(L-4) part, computed from the polynomials chi (degree <= L-1) and u
(degree <= L-2) of X.  In particular the 28 stage-10 conditions of M16 are the 28 coefficients of
[Delta(u.grad F)]_6 on Z_9: a polynomial (cubic) map of the stage-9 coefficients, no projector or level-10 unknowns.
Equivalently: the degree-8 part of u.grad F computed from a stage-9 jet must be a harmonic polynomial.

Proof.
(a) Identity. For any u and any curl-free B (dB^flat = 0), u.grad F = B.grad(u.B - 1) + B.[u,B].
Indeed B.[u,B] = B.(u.grad)B - B.(B.grad)u = (1/2) u.grad F - B.(B.grad)u, and
B.grad(u.B) = B.(B.grad)u + u.(B.grad)B = B.(B.grad)u + (1/2) u.grad F, using u_i B_j d_j B_i = u_i B_j d_i B_j.
(b) For polynomial chi, u take the degree-(L-2) part.  If X in Z_{L-1} is extended by arbitrary level-L
unknowns y = (chi_L, u_{L-1}), then e_dot := u.B - 1 vanishes through degree L-2 and e_br := [u,B] through
degree L-3, so  [u.grad F]_{L-2} = B0.grad [e_dot]_{L-1} + B0.[e_br]_{L-2} =: Cop(E_L(X; y)), a fixed linear
functional of the level-L equation values E_L(X; y) = N_L(X) + Sigma_L y.
(c) Delta Cop Sigma_L = 0.  Linearising (a) at the constant background (B0, u0) (where it is still exact):
Cop(Sigma_L y) = 2 (u0.grad)(B0.grad) chi_L, and Delta of this is 2 (u0.grad)(B0.grad) Delta chi_L = 0.
Hence Ccal := Delta o Cop : (level-L equation space) -> P_{L-4} annihilates im Sigma_L, and by (b)
Ccal(E_L(X; y)) = Phi_{L-4}(X) for every y (the level-L unknowns do not enter Phi_{L-4}).  So Phi_{L-4}(X) = 0
is necessary.
(d) Syzygies are automatic: div[u,B] = u.grad(div B) - B.grad(div u) for curl-free B (the two first-order
products cancel), so with Delta chi = 0, Syz(E) := div e_br + B.grad e_div = 0 identically; on Z_{L-1} its
degree-(L-3) part is the functional Syz_L(E_L) = div [e_br]_{L-2} + B0.grad [e_div]_{L-2}, which therefore
vanishes on E_L(X; y).
(e) Sufficiency.  The rows of Ccal (C(L-2,2)) and Syz_L (C(L-1,2)) lie in the left null space of Sigma_L.
By rotation and the two scalings take B0 = e_z.  Then Ccal = Delta(d_z e_dot + e_br,z) and
Syz_L = div e_br + d_z e_div are integer matrices independent of u0, and `phi_lemma.py` checks that
[Ccal; Syz_L] has full row rank C(L-2,2) + C(L-1,2) mod p = 67108859 for L = 4..10 (hence over Q).  X12's symbol
lemma (`swarm/X12/extension_certificate.md`: kernel of Sigma_L exactly L+5 for all B0, u0 != 0) gives
dim coker Sigma_L = #eq - #unk + L + 5 = C(L-2,2) + C(L-1,2) (e.g. 64 at L = 10).  So [Ccal; Syz_L] spans the
cokernel, and N_L(X) in im Sigma_L iff Ccal(N_L) = 0 and Syz_L(N_L) = 0; the latter holds by (d).  QED.

Checks (`phi_lemma.py`, log `runs/phi_lemma_L10.txt`, exact mod p): Ccal Sigma_L = 0, Syz Sigma_L = 0, ranks and
spanning at random (B0, u0) and at B0 = e_z for L = 4..10; the identity (a) as a series identity at a random jet
through degree 8.  The full-rank statement for L > 10 is not needed here (it is the same computation).

Remarks.
1. The level-L unknowns enter [u.grad F]_{L-2} only through 2 (u0.grad)(B0.grad) chi_L, which maps the harmonic
   polynomials of degree L onto those of degree L-2 (kernel: harmonic polynomials independent of z or of the
   u0-direction, 4-dimensional); so "stage L solvable" = "the lower part of [u.grad F]_{L-2} is harmonic".
2. The transfer (how level L-1 enters the level-L conditions, M16's T_L) is read off from Phi:
   T_L(chi_{L-1}, u_{L-2}) = Delta[ 2 u0.grad(grad chi_{L-1} . H x) + 2 (U x).grad(B0.grad chi_{L-1})
   + 2 u_{L-2} . (H B0) ],  H = Hess chi(0), U = grad u(0)  (only the 2-jet enters, as M16 found).
   On the "stream" part of the symbol kernel (B0 = e_z: chi_{L-1} = 0, u_{L-2} = (psi_y, -psi_x, 0), psi(x,y))
   this is 2 (H13 d_y - H23 d_x) Delta psi, onto P_{L-4}(x, y) when H B0 is not parallel to B0
   (grad F(0) = 2 H B0; in X3's normal form H13 != 0 iff G0 != 0).
