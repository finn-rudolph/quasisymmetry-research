# M134: the pieces of M26's pressure section that Theorem A_p uses, written out

Source: `swarm/M26/stellarator_vacuum.tex` Sec. "Equilibria with pressure" (l. 1708-1831), graded "in outline" in
`swarm/ORCH/referee_round3.md` (M26) for a reason that concerns Theorem P (X32's jet model and X36's counterexamples),
which A_p does not use. A_p (M35 `theorem.md` Sec. 5) uses Lemma P1, Lemma 1G, Corollary 3P (with the transfer of
Proposition base, l. 1768) and the subsection "The axis" (l. 1777). Identities (I1)-(I5): `c2_identities.py`
(sympy, arbitrary fields, ALL OK).

Setting: N open connected, (B, p) real-analytic, C, D analytic, B != 0, C(p) != 0, the one-system
curl B = -u_o - D(p) B, u_o = (C(p) B + grad p x B)/F, div B = 0, B.grad p = 0 (with u_o(F) = 0, which follows when
C != 0: `line_formulas.md` Sec. 1 in M35's normalisation u = u_o/C, psi = int dp/C).

## T0. Lemma P1 (l. 1721): sound as it stands
Re-derived (as M35 REVIEW verdict 1). The identity [w, B] = grad(w.B) + (curl B) x w - 2 S_w B is (I1).

## T1. Proposition base with pressure (l. 1768: "holds verbatim for an anti-invariant v in V(B) and any B with (L')")
Sound. Reading the proof (l. 852-880) line by line, it uses: S_v = 0 on I (so D v is skew there); v anti-invariant
(omega . e_x = d_y v_z = 0 on l; d_m d_n v_x = 0 on l since v_x is odd); S_v B = 0 everywhere and S_v = 0 on I, so
(d_m S_v) B_0 = 0 on I; tr S_v = div v = 0; v in C^3; and the frame (e_x, e_perp, e_par) with B_0 = b e_par, which
needs only B != 0 and B perp l on I. It never uses curl B = 0 or the potential chi. (Even (L')'s d_m B_n = 0 is not
needed here.) With pressure, v = u_o / a(p) is anti-invariant (p even, B anti-invariant, sigma a rotation) and lies
in V(B) by Lemma P1. So (c) holds: S_v = O(rho^2) on I iff S_v = 0 on I and v|_l is affine.

## T2. Lemma 1G (l. 1742): sound as it stands
First part = Lemma prop (i) (l. 787-815), which uses only d_i d_j v_k = d_i S_jk + d_j S_ik - d_k S_ij (so
D^2 v = O(rho^(n-1))), [S_w]_n B_0 = 0 (from S_w B = 0 and S_w = O(rho^n)) and div w = 0. Second part, checked:
[B]_1 = (b_eta eta + b_zeta zeta) e_x by (L'); [f]_(n+2) as stated; [S_w(B, B)]_(n+1) = [S_w]_(n+1)(B_0, B_0) +
2 [S_w]_n(B_0, [B]_1) = b^2 d_zeta omega because [S_w]_n B_0 = 0, so omega = d eta^(n+2); (I2) with div B = div w = 0,
S_w B = 0 gives Lap f = J.curl w - w.curl J; at degree n, w.curl J contributes nothing (w = O(rho^(n+1))) and
J.[curl w]_n = J_0 . (grad_perp(c eta^(n+1)) x e_x) is a multiple of eta^n only. So the eta^(n-1) zeta coefficient of
Lap_perp [f]_(n+2), (n+1) n c b_zeta, vanishes. (Minor: the sign written for J.(...) at l. 1764 depends on the
orientation of (eta, zeta) and is irrelevant; only the absence of an eta^(n-1) zeta term is used.) b b_zeta =
e_x.(B.grad)B = b^2 kappa_l. M26's `checks/c07_lemma1G.py` checks n = 2, 3.

## T3. Corollary 3P (l. 1771): sound; the proof, which the tex leaves as "Therefore", written out
Let S_v = O(rho^2) on I and P = p + F/2 not constant on I.
1. Force balance: (I4) (B.grad)B = grad(F/2) + (curl B) x B and (curl B) x B = grad p (Lemma P1), so
   (B.grad)B = grad P and kappa_l = e_x.grad P / F = P'/F on I.
2. P' is analytic on I and not identically 0, so its zeros are isolated: kappa_l != 0 on a dense subset of I.
3. (L') holds on I (parity: B_y, B_z even, so d_m B_n = 0 on l; B_x odd, so B perp l), v = u_o/a(p) is analytic and
   in V(B). Lemma 1G with n = 2, 3, ... gives S_v = O(rho^n) for every n: S_v and all its derivatives vanish on I.
4. S_v is analytic on the connected set N, so S_v = 0 on N (identity theorem for real-analytic functions).
5. Then d_i d_j v_k = d_i S_jk + d_j S_ik - d_k S_ij = 0: v is affine on N with skew linear part, a Killing field K
   (and v != 0 since v.B = C(p)/a(p) != 0).
6. [v, B] = 0 and v(p) = 0 (Lemma P1): B and p are invariant under the flow of K; u_o = a(p) K.
Steps 4-5 are standard (identity theorem; "a field with zero strain on a connected open set of R^3 is an infinitesimal
Euclidean motion"); both proofs are one line as given, and X53 verdict 8 accepted them.

## T4. "The axis" (l. 1777): what A_p needs, written out; sound
Let Gamma in N be an embedded closed C^2 curve with B tangent to Gamma and grad p = 0 on Gamma, sigma(Gamma) = Gamma.
(a) **Crossing.** sigma restricted to Gamma reverses the direction of B (sigma_* B = -B), hence the orientation of the
  circle Gamma. An orientation-reversing homeomorphism f of S^1 = R/Z has exactly two fixed points: a lift F~ is
  strictly decreasing with F~(t + 1) = F~(t) - 1, so g(t) = F~(t) - t is strictly decreasing with g(t + 1) = g(t) - 2;
  on [t0, t0 + 1) it takes each value of (g(t0) - 2, g(t0)] once, and exactly two of these are integers. Fixed points
  of sigma lie on l. So Gamma meets l (in exactly two points). (M26 Lemma stell (d); no vacuum used.)
(b) **Lemma A with pressure.** On Gamma, u_o = theta B with theta = C(p_Gamma)/F, no zeros (C != 0). u_o is analytic,
  [u_o, B] = 0 (Lemma P1) and u_o(F) = 0 (above). M26 Lemma A's proof (l. 494-509) then gives, word for word:
  theta and F are constant on Gamma, and grad F restricted to Gamma solves a linear ODE, so it vanishes everywhere on
  Gamma or nowhere. The vacuum step "(B.grad)B = grad F/2" is replaced by (B.grad)B = grad P = grad F/2 on Gamma (T3.1
  and grad p = 0 on Gamma); with B = sqrt(F_0) t, (B.grad)B = F_0 kappa_vec. So grad F = 2 F_0 kappa_vec on Gamma,
  which is not identically 0 for a closed curve: grad F != 0 on Gamma.
(c) **At a crossing x0.** F is even, so grad F(x0) = F'(x0) e_x: F'(x0) != 0. p'(x0) = 0, so
  K(x0) = (p + F/2)'/F = F'(x0)/(2F(x0)) != 0 and P is not constant near x0 on l.
(d) **Definiteness.** grad p = 0 along Gamma gives Hess p . t = 0 (t the tangent, = e_par at x0). The normal plane of
  Gamma at x0 is span(e_x, e_perp), and Lap_perp p(x0) (the Laplacian in the (y, z)-plane, normal to l) equals
  Hess p(e_par, e_par) + Hess p(e_perp, e_perp) = Q(e_perp, e_perp). If Q is definite, Lap_perp p(x0) != 0, hence
  q(x0) != 0 and g0 != 0 (`line_formulas.md` Sec. 6).
(e) **Rotation.** If v = a + omega x x is a Killing field, tangent to Gamma and non-zero on it, then Gamma is a closed
  non-constant orbit of v. omega = 0 gives straight-line orbits; for omega != 0 write a = a_par + a_perp (relative to
  omega), a_perp = -omega x x_c for some x_c; the flow is a rotation about the line x_c + R omega composed with the
  translation t a_par, and omega.x(t) grows like t |omega| |a_par|; so a closed orbit forces a_par = 0: v is a
  rotation field, Gamma a circle about its axis (M26 Lemma K, first paragraph, no vacuum used).
(f) **Not needed by A_p:** the transfers of Lemmas B (X27) and N (M24) (the formula W = -theta^-1 (J grad F).Q(J grad F)
  with pressure). They are also routine (with psi = p, since B x u_o = grad p, and v := u_o - theta B, the proof of
  Lemma B is word for word), but A_p only needs Lap_perp p(x0) != 0, which (d) gives directly. (For A_p's original
  hypothesis W(x0) != 0: `c5_W.py` shows W = 2 k g b^6 on the line with M35's g, so W = -16 K^2 q b^6 at a = 0.)
  Also not needed: p''(x0) != 0 (used by Theorem P, not by A_p).

## Summary for A_p
Everything A_p takes from M26's pressure section is sound: T0-T4 are complete arguments, each a few lines, with the
vector identities checked symbolically. The grade "in outline" in referee_round3 (M26) does not apply to these pieces.
