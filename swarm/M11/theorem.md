# Theorem B completed (M11): the accident set in closed form, and (A3)

Status (14 Nov). Section 1: hand proofs plus symbolic identities (sympy, exact rational arithmetic, all background
coefficients symbolic; scripts named). Section 2: (A3) on symmetric jets, proof. Section 3: exact cross-checks mod p
(two primes, three independent codes). Section 4: what this does to M6's Theorem B', B1', B2'. Section 5: what is open.
Notation: M6 `swarm/M6/theorem.md` Section 0, L3 `swarm/L3/theorem_all_seeds.md`, P1 `swarm/P1/theoremA.md`.

Dictionary used (M8 `swarm/M8/result.md` Section 1, accepted by the referee, round 3): P1's kernel of M_N is, degree by
degree, V(B) = {zeta : div zeta = 0, (sym grad zeta) B = 0} modulo Killing fields, zeta-degree = h-degree + 1, and the
rows of M_N are V(B) to degree N plus the first compatibility (Raychaudhuri) condition at degree N - 1. Hence the top
block Q = Q_N (columns of h-degree N-1, N; M6 Lemma D) is, in Cartesian form, the map
    (z_N, z_{N+1})  ->  ( L0 z_N ,  L0 z_{N+1} + L1 z_N ,  K(L1 z_{N+1} + L2 z_N) )
(homogeneous parts z_m of zeta; V(B) at degrees N-1, N; the compatibility K, defined below, of the degree-(N+1)
equations, i.e. solvability for z_{N+2}). The accident set is A = {dim ker Q >= 6} (M6, Section 0), with N = 6.

## 1. The top block in Cartesian form

**Frame.** Base point 0. Only the direction of B enters (V(fB) = V(B)), so B = (B_x, B_y, 1), B_x(0) = B_y(0) = 0.
Rotate about e_z so that the curvature of the field line through 0, a := (d_z B_x, d_z B_y)(0), is (al, 0). Write
B = e_z + B^1 + B^2 + ... (homogeneous parts),
    B^1 = (p_x x + p_y y + al z,  q_x x + q_y y,  0),    B^2 = (P_2, Q_2, 0),    Q_zz := coefficient of z^2 in Q_2.
For zeta = sum z_m, the V(B) equations at degree d are L0 z_{d+1} + L1 z_d + L2 z_{d-1} + ... = 0, where L_i maps zeta
to (E, D), E_i = sum_j (d_i zeta_j + d_j zeta_i) B^i_j (B^0 = e_z) and D = div zeta (in L0 only).
Transverse shear of the line congruence at 0: sigma = traceless symmetric part of [[p_x, p_y], [q_x, q_y]];
|sigma|^2 ~ (p_x - q_y)^2 + (p_y + q_x)^2.

**Lemma 1 (frozen operator).** On homogeneous polynomials, L0 : (P_m)^3 -> (P_{m-1})^4 (zeta of degree m).
(a) ker L0 = {(-z f_x + chi_y, -z f_y - chi_x, f) : f(x,y) harmonic of degree m, chi(x,y) of degree m+1}, dimension m+4.
(b) K(E, D) := d_z(d_x E_0 + d_y E_1) - d_z^2 (D - E_2/2) - (d_x^2 + d_y^2) E_2/2 satisfies K L0 = 0 and
    K : (P_{m-1})^4 -> P_{m-3} is onto; im L0 = ker K, so K is the complete compatibility of L0.
Proof. (a) With zeta = (a, b, c), L0 zeta = 0 reads c_z = 0, a_z + c_x = 0, b_z + c_y = 0, a_x + b_y + c_z = 0. So
c = f(x,y), a = -z f_x + a0(x,y), b = -z f_y + b0(x,y), and a_x + b_y = -z Lap f + (a0_x + b0_y) = 0 gives Lap f = 0,
(a0, b0) = (chi_y, -chi_x). (b) K L0 = 0 by substitution (E = 2 (sym grad zeta) e_z, D = div zeta); K(0, D) = -d_z^2 D
is already onto. With d = m-1: dim (P_d)^4 - rank L0 = 4 C(d+2,2) - 3 C(d+3,2) + (d+5) = C(d,2) = dim P_{d-2}, so
im L0 = ker K. QED

**Lemma 2 (Raychaudhuri map).** For k in ker L0 of degree m, Ray(k) := K(L1 k) in P_{m-3} has no z-dependence, and on
the chi-modes Ray = c_m al d_y Lap chi (c_m != 0). Hence for al != 0 Ray maps ker L0 onto the z-free polynomials
P_{m-3}(x,y) (already on the chi-modes), and its kernel S_m (P1's symbol kernel, Lemma S) is 5-dimensional, spanned by
    pw := (0, x^m, 0)  (chi = x^{m+1}: plane wave along the curvature direction, binormal polarisation),
    chi-modes with chi = Re, Im (x + i y)^{m+1},  and two f-modes (f = Re, Im (x + i y)^m, chi-corrected).
Proof. The z-independence of K(L1 k) for all k in ker L0 is a polynomial identity in the symbols of B^1, checked
symbolically (pwave.py: the free kernel coefficients t_j enter only the z-free coefficients of K, for symbolic B^1).
The chi-mode formula is the frozen computation of P1's Lemma S; d_y maps P_{m-2}(x,y) onto P_{m-3}(x,y) and Lap maps
P_m onto P_{m-2}. QED

**Proposition 3 (the top block).** Let al != 0 and N >= 4. Then (z_N, z_{N+1}) is in ker Q iff z_N in S_N and
z_{N+1} = z' + k with L0 z' = -L1 z_N, k in ker L0 and K(L1 z_{N+1} + L2 z_N) = 0. Let o(z_N) be the z-dependent part
of K(L1 z' + L2 z_N) (degree N-1); by Lemma 2 it does not depend on the choice of z' or k, and the z-free part can
always be cancelled by k. Hence
    dim ker Q = 5 + dim ker (o : S_N -> z-dependent part of P_{N-1}),
the 5 being S_{N+1} (z_N = 0). In the basis (pw, chi_+, chi_-, f_+, f_-):
 (i)  o(pw) = N(N-1) mu x^{N-2} z,   mu := 2 Q_zz + al (p_y + q_x)        (no other coefficient);
 (ii) the z^2-rows of o see only the f-modes (block F2); in the z-rows other than x^{N-2} z the chi-modes form a block
      C1'; every 2x2 minor of F2 and of C1' is a rational multiple of al^2 |sigma|^2, and not all are zero.
Consequently, for real data with al != 0 and sigma != 0:  dim ker Q = 5 + [mu = 0], and when mu = 0 the extra kernel
vector is the plane wave pw plus its extension (unique modulo S_{N+1}).
Proof. The first part is Lemmas 1, 2 (z' exists iff K(L1 z_N) = Ray(z_N) = 0). (i), (ii) are polynomial identities in
the symbols of B^1, B^2 (pwave.py: (i) for N = 2..6; pwave3.py: (ii) for N = 4, 5, 6, outputs pwave3_N*.txt). Rank:
order the rows as (z^2-rows; z-rows). If sigma != 0, F2 has rank 2, so rank o = 2 + rank [mu e | C1] on the z-rows,
e = e_{x^{N-2} z}; C1' (rank 2) spans all directions of its two columns, so rank [mu e | C1] = 2 + [mu != 0]. Thus
rank o = 4 + [mu != 0], and for mu = 0 a kernel vector (c_pw, c_chi, c_f) has c_f = 0 (F2), then c_chi = 0 (C1'). QED

**Invariant form.** With n = B/|B|, k = grad_n n = kappa N (curvature), b = n x N, tau the torsion of the line:
    mu = kappa (tau + <N, grad_b n>) = kappa (tau + sigma_Nb - omega/2),   omega = n . curl n,
(in the frame: kappa tau = y'''(0) = al q_x + 2 Q_zz and <N, grad_b n> = p_y). A polynomial version without frames or
square roots (theta.py): with V = (B.grad)B, s = B.V, beta = |B|^2, D1 = grad B, D2 = Hess B at 0,
    Theta := beta <D1 V + D2(B,B), B x V> + <beta V - s B, D1 (B x V)>  =  |B|^8 kappa^2 (tau + <N, grad_b n>).
For an equilibrium kappa = |grad_perp P| / B^2 and, for QS, omega = J.B/B^2 = -(C + D B^2)/B^2.
**So the accident set of the top block is, off {kappa = 0} u {sigma = 0}, the single equation Theta = 0.** It involves
only the 2-jet of the field direction, and it is not tied to symmetry: it holds for every direction field.

## 2. (A3) on symmetric jets

**Proposition 4.** Let J0 be in Sym (axisymmetric; helical and translation seeds: Remark) with C != 0, grad p != 0,
grad P != 0 (kappa != 0) and sigma != 0 at x0. Then
 (a) J0 in A  <=>  Theta(J0) = 0; and then ker Q(L0) = S + span(a) with a the plane-wave vector.
 (b) On Sym, Theta is affine in the free third-order Cauchy data with NON-ZERO linear part. Hence, if (A2) holds at
     J0 (N := SymFlat5 is a manifold near Y0), then A cap N = {Theta = 0} cap N is near Y0 a smooth hypersurface of N:
     **(A3) holds at every such accident jet**, with no Monte Carlo.
 (c) Lambda_Q(delta) = c dTheta(delta) [e_K], c != 0, with [e_K] != 0 in coker Q(L0) (e_K: the K-row of x^{N-2} z):
     rank Lambda_Q = 1 on T N and ker Lambda_Q = T(A cap N), as M6 found at its two accidents. (A4) is the single
     condition [e_K] not in im M(J0).
Proof. (a) is Proposition 3 (Theta = |B|^8 kappa mu, kappa != 0); Theta is Euclidean invariant and a
polynomial in the 2-jet of the direction, hence a function of the low part (the 2-jet of B is fixed by the 2-jet of
the flat metric in adapted coordinates up to a motion).
(b) Use cylindrical coordinates with x0 = (R0, 0, Z0), B = (grad Psi x e_phi + F e_phi)/R, F = F(Psi) != 0 (C = F).
Third derivatives of Psi enter the 2-jet of B only through D2, and D2 enters Theta only through
beta <D2(B,B), w>, w := B x V. At y = 0, B_x = -Psi_Z/R, B_z = Psi_R/R, B_y = F/R; y-derivatives of functions of
(R, Z) at y = 0 add only lower derivatives, and B_y contains no third derivative of Psi. So the third-order part of
<D2(B,B), w> is (1/R) T(v, v, w^) with T the third-derivative tensor of Psi in (R, Z), v = (B_R, B_Z) the poloidal
field and w^ = (w_Z, -w_R) the poloidal part of w turned by 90 degrees. Grad-Shafranov fixes the traces
T_RRk + T_ZZk (k = R, Z) by lower-order data, so at fixed lower-order data T ranges over T0 + H, H the 2-dimensional
space of harmonic cubic forms, and L3's free third-order data (f_3, g_2) parametrise it affinely and bijectively. For
h in H, h(xi) = Re(c zeta^3) (zeta = xi_R + i xi_Z), so h(v, v, w^) = Re(c zeta_v^2 zeta_w^): a non-zero linear
functional of c unless v = 0 or w^ = 0. v != 0 since grad Psi != 0 (grad p = p'(Psi) grad Psi != 0). w != 0 since
kappa != 0; w is orthogonal to B, so w^ = 0 (w toroidal) would force B . e_phi = 0, i.e. F = 0 = C. Hence the linear
part is non-zero, d(Theta o param) != 0 along (f_3, g_2), and since param maps into N, d(Theta|N)(Y0) != 0.
(c) Along L near L0, the plane-wave construction gives a(L) with Q(L) a(L) = c mu(L) e_K (Proposition 3: the only
obstruction is the x^{N-2} z coefficient of K); differentiate at L0 (mu(L0) = 0): dQ(delta) a + Q0 a'(delta) =
c dmu(delta) e_K. If e_K were in im Q0, say e_K = Q0 y, then y_N in S_N with o(y_N) = e (up to the factor), which is
impossible when sigma != 0 (F2 forces the f-part to vanish, then C1' the chi-part, and o(pw) is proportional to mu = 0).
QED
Remark (helical, translation seeds). The same proof applies: B = (K x grad Psi + g(Psi) K)/|K|^2 for the screw field
K = (-y, x, c) (or a translation), the reduced Grad-Shafranov operator is elliptic in the 2D orbit space, the free
third-order data form the kernel of its frozen symbol on cubics (2-dimensional; harmonic after a linear change of
variables), and the coefficient is h(v, v, w^) with v the orbit-space part of B (non-zero iff grad Psi != 0) and
w^ = 0 iff w is parallel to K, which forces B . K = C = 0. M6's helical runs (helacc_p*.txt: along g_2 a degree-1
minor with a true accident at its root) agree.

## 3. Exact cross-checks (mod p)
| check | result | file |
|---|---|---|
| M8's A_8 (= P1's M_6) on random normalised direction fields, p = 67108859 | generic: rank A_8 472, A_8'' 470; mu = 0: 471 / 469 (one extra vector, lowest zeta-degree 6 = top block, zero strain: P holds); sigma = 0: 470 / 468; mu = sigma = 0: 469 / 467 | mucheck.py |
| Theta on M6's exact GS accidents (L3's GS jets in Cartesian form via M8's axi) | seed 11, p = 67108859: Theta affine in g_2, root g_2* = 56229855 = M6's t* (found in P1's adapted coordinates from a degree-1 minor of Q_4); seed 12, p = 33554393: root 18828355 = M6's t*. At the root rank A_8 471 (random g_2: 472), A_8'' 469; dTheta/dg_2 != 0, dTheta/df_3 != 0; sigma != 0 | gsmu.py |
| plane wave, symbolic in all 17 coefficients of B^1, B^2 | obstruction N(N-1) mu x^{N-2} z for N = 2, 3, 4, 5, 6 | pwave.py |
| full top block at random rational backgrounds | rank of o: 5 generic, 4 at mu = 0 (N = 4, 6) | pwave2.py |
| F2, C1' blocks, symbolic | all 2x2 minors = const al^2 ((p_x - q_y)^2 + (p_y + q_x)^2), N = 4, 5, 6 | pwave3.py, pwave3_N*.txt |

## 4. Consequences for M6's Theorem B', B1', B2'
- (A3) is no longer a hypothesis: Prop. C* applies at every accident jet J0 in Sym with C, grad p, grad P, sigma != 0 at
  which (A1) (beyond the top block: ker M(J0) = ker Q(L0)), (A2) and (A4) hold.
- A cap Sym (real, kappa != 0) = {Theta = 0} u {sigma = 0}; {Theta = 0} cap Sym is, over the parameter space of
  Sym, the graph of a rational function of the remaining data in one free third-order datum, hence irreducible, and
  M6's transfer argument (one F_p point where (A1), (A2), (A4) hold) now rests on a proof: their failure set is a proper
  subvariety of an irreducible hypersurface, codimension >= 2 in Sym. {sigma = 0} is two real conditions.
- Theorem B' therefore holds with B_rest = {grad P = 0} u {sigma = 0} u (A \ A*) u G, A \ A* of codimension >= 2 (now
  proved), the first two of codimension 2. Corollary B1' needs no Monte Carlo: a C^9 QS equilibrium with C != 0 cannot
  be symmetric on one side of an accident surface {Theta = 0} of its symmetric part and non-symmetric on the other, at
  points where sigma != 0 and (A1), (A2), (A4) hold.
- Geometric reading: an accident surface of a symmetric equilibrium is where the field lines satisfy
  tau + <N, grad_b n> = 0 (torsion plus the binormal derivative of the line direction in the curvature direction).

## 5. Open (continuing)
grad P = 0 (kappa = 0, the Raychaudhuri map degenerates: ker Q = 11 at N = 6), sigma = 0, G1 (weak), hypothesis (b)
of Corollary B2'. See NOTES.md.
