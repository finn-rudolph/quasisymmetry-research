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

## Lemma 2 (the first-generation transfer; its rank is controlled by the strain at the point)

Normal form (rotation and chi-scaling; X3 Lemma 4): B0 = e_z, u0 = (a, 0, 1), H = Hess chi(0), U = grad u(0) with
sym U = [[s, t, 0], [t, -s, 0], [0, 0, 0]] (S_u B0 = 0, tr = 0), D := u0.grad = a d_x + d_z, c := sqrt(1 + a^2).
(i) Symbol kernel. For n >= 2 the level-n symbol kernel K_n (chi_n, u_{n-1}) is the direct sum of
   stream: chi = 0, u = (psi_y, -psi_x, 0), psi in P_n(x, y)                                   (n+1 dims)
   A:      chi = f in P_n(x, y) with f_xx + f_yy = 0, u = (a z f_xx, a z f_xy, -a f_x)        (2 dims)
   B:      chi = g = g(y, x - a z) harmonic (so D g = 0), u = 0                                (2 dims)
   (each solves Delta chi = 0, div u = 0, D grad chi = d_z u, D chi + u_z = 0, by inspection; independent; total
   n+5 = dim K_n by X12's symbol lemma, so this is all of K_n).
(ii) Transfer. By Lemma 1, the level-(n+1) conditions depend on K_n (at fixed lower data) through
   T(chi, u) = Delta[ 2 D(grad chi . H x) + 2 (U x).grad d_z chi + 2 u . H e_z ]  in P_{n-3}
   (the terms of [u.grad F]_{n-1} pairing level n with the 2-jet; level n+1 enters only via 2 D d_z chi_{n+1}).
   stream: T = 2 (H13 d_y - H23 d_x) Delta psi.  Onto P_{n-3}(x, y) if (H13, H23) != 0 (Delta: P_n(x,y) -> P_{n-2}(x,y)
           and a non-zero constant-coefficient derivative P_{n-2}(x,y) -> P_{n-3}(x,y) are onto).
   A:      T(A) lies in P_{n-3}(x, y): the z-dependent terms are z a d_x(H13 f_x + H23 f_y) (first term) and
           2 a z (H13 f_xx + H23 f_xy) (third term); Delta(z h(x,y)) = z Delta h = 0 since f is 2D-harmonic.
   B:      D grad g = grad D g = 0, so the first term is 2 (H u0).grad g, harmonic; the third vanishes; and
           Delta((U x).grad phi) = 2 sym(U) : grad grad phi for harmonic phi. Hence
           T(g) = 4 [ s (d_xx - d_yy) + 2 t d_xy ] d_z g.
   With zeta = i x + c y - i a z (so g_C = zeta^n and its conjugate span B over C):
           T(zeta^n) = -4 i a n(n-1)(n-2) [ -(a^2+2) s + 2 i c t ] zeta^(n-3).
   For m = n-3 >= 2, alpha zeta^m + beta conj(zeta)^m in P(x, y) forces alpha = beta = 0 (set x = y = 0 and
   differentiate in z), so modulo P_{n-3}(x, y) the B-part has rank 2 iff both factors -(a^2+2)s +- 2ict are non-zero.
(iii) Conclusion (n >= 5, i.e. L = n+1 >= 6). If a != 0 and (H13, H23) != 0:
   rank T_L = L-1 if the base-point strain (s, t) != (0, 0) (real data);  rank T_L = L-3 if s = t = 0.
   Over C the rank is L-2 on the quadric (a^2+2)^2 s^2 + 4 (a^2+1) t^2 = 0 minus the origin.
   On U: G0 = B0.grad F = 2 H33 = -2 a H13 != 0 gives a != 0 and H13 != 0. So on U the transfer has the generic rank
   L-1 exactly where S_u(0) != 0; its kernel ("junk", 5 dims) = {psi : (H13 d_y - H23 d_x) Delta psi = 0} (3: Delta psi = 0
   or Delta psi = phi(H13 x + H23 y)) + the A-part corrected by stream elements (2).  The B-part (the symmetric,
   u0-invariant directions) is visible iff the strain is non-zero; at symmetric seeds it is invisible (M16's L-3).
Checks: transfer_sym.py n = 5..9 (exact sympy in all eight parameters: A-part z-free, B-part linear in (s,t) and
independent of h_ij, w; Gram determinant proportional to ((a^2+2)^2 s^2 + 4(a^2+1) t^2)^2 for n = 5..8; generic ranks
n = 5..9 match M16's transfer.py). Logs runs/transfer_sym*.txt.
Remark. Over C the system has a rank-drop locus that is invisible over R. A purely complex-algebraic (Groebner /
Nullstellensatz over Q) nonexistence proof for stage 10 on U may therefore have to cope with complex solutions on
that quadric; a real argument (positivity of (a^2+2)^2 s^2 + 4(a^2+1) t^2) is natural.

## Lemma 3 (no discrete symmetry fixes a point of U)

Let sigma in O(3) fix 0, sigma != id, and let the jet of (chi, u) at 0 be sigma-symmetric: chi o sigma = eps chi + const,
sigma_* u = eps u (eps = +-1; the sign must agree because u.B = 1). Then 0 is not in U = {G != 0, dF^dG != 0}.
Proof. F o sigma = F and G o sigma = eps G (G = B.grad F, B o sigma = eps dsigma B). If eps = -1, G(0) = 0. If eps = +1,
B0, grad F(0), grad G(0) lie in V = ker(dsigma - 1), dim V <= 2. If dim V <= 1, dF ^ dG = 0. If dim V = 2 (a reflection),
W = det(grad F, grad G, B)(0) = 0; but on {dF^dG != 0} the witness is u = (grad F x grad G)/W (u.grad F = u.grad G = 0,
u.B = 1), so W != 0 there. In all cases 0 is not in U. QED.
Consequence: on U no discrete symmetry can produce the coincidences that make the stage-10 conditions solvable at
the stellarator-symmetric points (Section "stellarator" in NOTES): those points have G = 0.

## Proposition 4 (computer-assisted: a non-symmetric rank-two stage-10 jet with G = 0)

There is a real stage-10 jet of the vacuum witness system (chi harmonic to degree 10, u to degree 9; ALL 980
equations of levels <= 10 hold) which is stellarator-symmetric (chi odd, u anti-invariant under the rotation by pi
about e_x), so G(0) = 0, and which has grad F x grad G (0) = (0, .21894..., 1.15950...) != 0, a non-zero strain
component (sym grad u)(0) = -.105193... (so the witness is not Killing to first order), and no Euclidean Killing
symmetry of its chi 4-jet (a 6x6 minor of the matrix of K.chi, degrees 1..4, lies in -.003950723...).
Proof (certify_inv10.py, runs/certificate_inv10.json, 4 s): unknowns = the 390 invariant coefficients. By
I-equivariance the anti-invariant equation components vanish identically on invariant jets. Among the 435 invariant
rows drop the 60 z-bracket rows with positive z-exponent: by div[u,B] = u.grad(Delta chi) - B.grad(div u) = -B.grad(div u),
vanishing div rows and x,y-bracket rows give d_z [u,B]_z = 0 through degree 8, so the dropped rows vanish too. The
retained 375 rows have full rank at the centre; solve for 375 pivoted-QR columns, fix the other 15 invariant
coefficients at the 60-digit decimal centre (mp_refine.py). Interval arithmetic (mpmath, 110 digits) and conservative
IEEE754 gamma_n bounds (as in X3's accepted certify9.py): max retained residual < 1.81e-58, ||C|| < 1.81e6,
Hessian row bound < 2.29e4, ||I - C J(centre)|| < 1.02e-5, radius 1e-40, mapping ratio 1.02e-5 < 1: the Newton map
x -> x - C F(x) maps the box into itself and contracts, so it contains a unique zero. The diagnostics are interval
enclosures over the whole box.  Evidence level: CLAIM, validated computer-assisted certificate (same arithmetic
assumptions as X3's certificate); referee review requested.
Meaning: M16's stage-10 overdetermination is a statement about U only. Non-symmetric rank-two jets reach stage 10 on
{G = 0} (at stellarator-symmetric points), so a proof of rigidity at stage 10 must use G != 0. By inv_branch.py
(float) the stage-10 zero set near this jet is its gauge/junk orbit, all with G = 0.
