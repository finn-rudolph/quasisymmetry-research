# M134: M35 Sec. 0 by hand (the system (S), levels 1-2, (1.1_p), (E0_p), the strain on the line)

Simpler argument for the pieces of M35 `theorem.md` Sec. 0 that Lemma F_p and Theorem A_p use. Everything below is a
hand derivation; `c2_identities.py` checks the vector identities for arbitrary fields and `c3_level2.py` checks the
level-1/2 results against M35's engine, symbolically (both ALL OK).

Notation as in M35: l is the x-axis, w = y + iz, beta = B_y + i B_z, bx = B_x, c_1 = conj(beta) on l, b = |c_1|,
lambda = c_1'/c_1 = k + ih, e_par = B/b, e_perp = e_x x e_par on l, a = -psi_0', q = psi_11 = (1/4) Lap_perp psi on l,
P~_j = P^(j)(psi_0)/b^2, l_j = l^(j)(psi_0), K = k - a P~_0. For two vectors U, V perpendicular to e_x with complex
forms U_c = U_y + i U_z: U.V = Re(U_c conj(V_c)), (e_x x U)_c = i U_c.

## 1. Consequences of (S)

(S): curl B = -P(psi) u - l(psi) B, F u = B + grad psi x B, div B = 0, B.grad psi = 0, F = |B|^2.

- B x (F u) = B x (grad psi x B) = F grad psi - (B.grad psi) B: so B x u = grad psi; u.B = 1; u.grad psi = 0.
- 0 = div curl B = -P' u.grad psi - P div u - l' B.grad psi - l div B = -P div u. **So div u = 0 needs P != 0**
  (i.e. C(p) != 0, which A_p assumes). In vacuum (P = l = 0) div u = 0 is not a consequence of (S) and must be part
  of the system (it is, in the guide's system E).
- (I3) curl(B x u) = [u, B] + B div u - u div B, and curl grad psi = 0: [u, B] = 0.
- (I1) with w = u: 0 = [u, B] = grad(u.B) + (curl B) x u - 2 S_u B = -l B x u - 2 S_u B: S_u B = -(l/2) grad psi.
- (I5): u(F) = 2 S_u(B, B) + 2 B.[u, B] = -l B.grad psi = 0. So Qn := F u(F) = (F u).grad F = 0 on solutions.
- v := c(psi) u, c = exp(int l dpsi), grad c = c l grad psi: S_v B = c S_u B + (1/2)(u (grad c.B) + grad c (u.B))
  = 0; div v = c div u + c l u.grad psi = 0; [v, B] = c [u, B] - B(c) u = 0. So v in V(B) (M26 Def. VB),
  [v, B] = 0, v(psi) = 0. Under sigma: psi even, B anti-invariant, so u, v are anti-invariant (sigma is a rotation,
  det = +1, so sigma_*(grad psi x B) = grad psi x sigma_* B).

(This is M35 REVIEW verdict 1 and M26 Lemma P1; nothing new, written out because Sec. 2-5 below use it.)

## 2. Levels 1 and 2 (gauge c_1 = 1 at the point, so b = 1, e_par = e_y, e_perp = e_z)

The covariant derivative of a coefficient with labels (d, e) at (p, q) is d/dx + d k + i (p - q - e) h (product rule
for c_pq = c_1^A cbar_1^B f_pq, A + B = d, A - B = p - q - e; see `engine_audit.md` Sec. 2).

**Level 1** (C at normal degree 0; unknown b_01 = conj(b_10)). J_c = i (beta_x - 2 bx_wb): at degree 0,
beta_x = k - ih (beta_00 = 1 has labels (1, 1)), bx_wb = b_01. (F u)_c = beta + i(psi_x beta - 2 bx psi_wb) = 1 - ia at
degree 0 (psi_x = -a; bx psi_wb starts at degree 2). F = 1. So C_0 = i(k - ih - 2 b_01) + P~_0 (1 - ia) + l_0 = 0:

    b_01 = (K - i (h + P~_0 + l_0)) / 2,     b_10 = (K + i (h + P~_0 + l_0)) / 2.

**Level 2** (T at degree 1). T = bx psi_x + beta psi_w + cc; the coefficient of w: -a b_10 + 2 psi_20 + q = 0:

    psi_20 = (a b_10 - q) / 2,     Re psi_20 = a K / 4 - q / 2.

## 3. (1.1_p): the witness on the line

On l: B_x = 0, beta = conj(c_1), grad psi = -a e_x, (grad psi x B)_c = -a i beta. So (F u)_c = (1 - ia) conj(c_1),
F = |c_1|^2, u_c = (1 - ia)/c_1, and u_x = 0 (parity). With m_v := c(psi_0) u_c and d/dx c(psi_0) = c l_0 psi_0' =
-a l_0 c:

    m_v'/m_v = -a l_0 - i a'/(1 - ia) - lambda.                                                       (1.1_p)

## 4. (E0_p): the strain on the line

S_u(e_x, e_perp) = (1/2)(e_perp . d_x u + d_perp u_x) on l.
- e_perp . d_x u: d_x u_c = (-i a' - (1 - ia) lambda)/c_1, (e_perp)_c = i conj(c_1)/b, so at c_1 = 1
  e_perp . d_x u = Re(d_x u_c . (-i)) = -a' - h + a k.
- d_perp u_x = d_z u_x = d_z (F u)_x (the numerator vanishes on l, F = 1). (F u)_x = bx + 2 Im(psi_w beta),
  psi_w beta = 2 psi_20 w + q wb + O(rho^2): d_z bx = i(b_10 - b_01) = -2 Im b_10 = -(h + P~_0 + l_0) and
  d_z 2 Im(2 psi_20 w + q wb) = 2(2 Re psi_20 - q) = a K - 4q. So d_perp u_x = -(h + P~_0 + l_0) + a K - 4q.

With k = K + a P~_0:

    s_u := -b S_u(e_x, e_perp) = h + a'/2 + 2q - K a + (1 - a^2) P~_0 / 2 + l_0 / 2.

For v = c u on l: S_v(e_x, e_perp) = c S_u(e_x, e_perp) + (1/2)(u_x (grad c)_perp + (grad c)_x u_perp)
= c S_u(e_x, e_perp) + c a^2 l_0 / (2b) (u_x = 0, (grad c)_x = -c a l_0, u_perp = -a/b). Hence

    s^ := -b S_v(e_x, e_perp)/c = s_u - l_0 a^2 / 2 = h + a'/2 + 2q - K a + (1 - a^2)(P~_0 + l_0)/2.        (E0_p)

## 5. The strain of v on the line has one component; what S_v = O(rho^2) means

Parity (v anti-invariant: v_x odd, v_y, v_z even in (y, z)): on l, S_xx = d_x v_x = 0, S_mn = 0 for normal m, n, and
S_v B = 0 with B = b e_par gives S_(x,par) = 0. So on l the only entry is S_(x,perp) = -c s^/b: S_v = 0 on a segment
iff s^ = 0 there. On l, v = (0, Re m_v, Im m_v), so v|_l is affine iff m_v'' = 0. By M26 Prop. base (c) (valid with
pressure, `m26_transfers.md` T1): S_v = O(rho^2) on a segment iff s^ = 0 and m_v'' = 0 there. This is M35 Sec. 0's
claim.

## 6. The quantities at an axis-type point that A_p uses

At x0 with a(x0) = 0 (p'(x0) = 0; on l grad p = p' e_x by parity, so this is grad p(x0) = 0):
- K(x0) = k(x0) = F'(x0)/(2 F(x0)) (K = (p + F/2)'/F and p'(x0) = 0); so K(x0) != 0 iff F'(x0) != 0.
- q(x0) = (1/4) Lap_perp psi(x0) = Lap_perp p(x0) / (4 C(p(x0))) (psi = Psi(p), Psi' = 1/C, grad_perp p = 0 on l).
  Lemma F_p's g0 = -8 q(x0) (K = 1). So g0 != 0 iff Lap_perp p(x0) != 0. No use of W is needed.
- P~_0(x0) = C(p(x0))/b^2 != 0.
