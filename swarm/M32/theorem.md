# M32: statements and proofs

Evidence levels are stated with each item. "Proved" = complete hand proof below (identities also machine-checked where a
script is named). Statements about jets or about formal near-axis expansions are not statements about fields; where the
difference matters it is said.

Setting and notation (guide `reports/guide.tex`, Sections 2.3, 5): a vacuum field B = grad chi (Delta chi = 0) with a
normalised witness u (div u = 0, [u, B] = 0, u.B = 1); F = |B|^2, G = B.grad F, W = det(grad F, grad G, B),
h = Hess chi, (grad u)_ij = d_j u_i = S_ij + A_ij (S symmetric: the strain; A antisymmetric), grad psi = B x u.
Facts used (guide eq. (2.9); `swarm/M26/stellarator_vacuum.tex`, Cor. 9, Lemma 17): S B = 0, tr S = 0, u(F) = 0;
on a curve Gamma with B != 0 tangent to Gamma and u x B = 0 on Gamma (an "axis"): u = B/F0, F = F0 constant on Gamma and
grad F = 2 F0 kappa n, where (t, n, b) is the Frenet frame of Gamma, t = B/|B|, kappa > 0 its curvature, tau its
torsion; B0 := sqrt(F0); ' = d/d(arclength) along Gamma.

## 1. The axis lemma (proved; hand computation, checked symbolically by `x1_axis_check.py`)

**Lemma 1 (transport of the rotation part).** For every C^2 field u with [u, grad chi] = 0:

    (B.grad) grad u = (u.grad) h + [h, grad u],   hence   (B.grad) S = (u.grad) h + [h, A],   (B.grad) A = [h, S].

Proof. Differentiate ((u.grad)B - (B.grad)u)_i = 0 in direction j: (d_j u_k) h_ki + (u.grad) h_ij - h_jk d_k u_i
- (B.grad) d_j u_i = 0, i.e. (B.grad) N = (u.grad) h + h N - N h for N = grad u. (u.grad) h and [h, A] are symmetric,
[h, S] is antisymmetric.  QED

**Lemma 2 (first-order structure on the axis).** On an axis Gamma as above write, in the frame (n, b) of the normal plane,

    h_perp = B0 [[-P, -T], [-T, P]],        S_perp = [[s1, s2], [s2, -s1]]

(h t = B0 kappa n and S t = 0, tr h = tr S = 0, so these are all components). Then on Gamma:

 (a) A v = omega x v with omega = (kappa b + (tau + B0 s2) t)/B0;  in particular  d_b u_n = -tau/B0;
 (b) kappa' = -B0 kappa s1;
 (c) (tau + B0 s2)' = 2 B0 (P s2 - T s1);
 (d) Q := Hess_perp psi = [[-T - tau - 2 B0 s2, P + B0 s1], [P + B0 s1, T - tau]],
     and W = c Q_bb = c (T - tau) with a constant c != 0 (M26 Lemma 19: W = -F0 (J grad F).Q (J grad F), J grad F || b);
 (e) (P + B0 s1)' = -2 B0 s2 (T - tau);
 (f) (T + B0 s2)' = 2 B0 (P s2 - tau s1).

Proof. (a) u = t/B0 along Gamma gives (grad u) t = kappa n/B0, so omega x t = kappa n/B0 and omega = kappa b/B0 + c t.
Differentiating u(F) = 0 in the direction b at a point of Gamma: (d_b u).grad F + u.(Hess F) b = 0, with
grad F = 2 F0 kappa n and t.(Hess F) b = b.(grad F)' = 2 F0 kappa tau; so n.(grad u) b = -tau/B0. On the other hand
n.(S + A) b = s2 + c n.(t x b) = s2 - c. Hence c = s2 + tau/B0.
(b), (c): by Lemma 1, B0 A' = [h, S] on Gamma. The axial vector of [h, S] (frame (n, b, t)) is
(B0 kappa s2, -B0 kappa s1, 2 B0 (P s2 - T s1)); and B0 omega' = kappa' b + (tau + B0 s2)' t + B0 s2 kappa n by the
Frenet equations. The n-components agree identically, the b- and t-components are (b) and (c).
(d) Hess psi r = (h r) x u + B x ((grad u) r) for r in the normal plane; insert (a).
(e), (f): by Lemma 1 and u = B/F0 on Gamma, B0 S' = h'/B0 + [h, A] (derivatives of the tensors along Gamma). Write
Omega_D for the matrix of the Darboux vector tau t + kappa b and J_t for the rotation generator of the normal plane; by
(a), B0 A = Omega_D + B0 s2 J_t, and for the matrices of frame components M_c one has M' = M_c' + [Omega_D, M_c]. The
terms [Omega_D, h_c] cancel and

    h_c' = F0 (S_c' + [Omega_D, S_c]) - B0 s2 [h_c, J_t],

whose (n,n) and (n,b) components are (e) and (f) (after (c)); its (n,t) component is (b) again, the others are
identities.  QED

Remarks. 1. (a)-(f) are the intrinsic form of first-order near-axis theory (Section 2): four independent first-order
relations ((b), (c), (e), (f)) among the six functions (kappa, tau, P, T, s1, s2) on the axis; (c) - (f) says
((T - tau) kappa^2)' = 0, i.e. Q_bb kappa^2 is constant on the axis, and (e) reads Q_nb' = -2 B0 s2 Q_bb.
2. tr Q = -2 (tau + B0 s2), det Q = -(T - tau)(T + tau + 2 B0 s2) - (P + B0 s1)^2.
3. Machine check: `x1_axis_check.py` Part C verifies (a), (b), (c), (d) exactly (mod p) on random GENERAL stage-4 jets at
an axis-type point with non-zero strain (Frenet data of the field line through the point from chi alone, strain from u);
Part A the identity of Lemma 1; Part B the agreement with first-order near-axis theory, where (e), (f) are checked too.

**Corollary 3 (zero strain on the axis forces a helix).** If S = 0 at every point of an axis Gamma, then kappa and tau
are constant on Gamma (a circular helix or a circle), the rotation part A of grad u is constant along Gamma, and
Q = [[-T - tau, P], [P, T - tau]], det Q = tau^2 - T^2 - P^2. If moreover Gamma is closed, it is a circle (tau = 0) and
det Q = -(P^2 + T^2) <= 0, with det Q < 0 wherever W != 0.
Proof. Lemma 2 (b), (c) with s1 = s2 = 0; a closed curve of constant curvature and torsion is a circle.  QED

**Corollary 4 (the strain cannot hide on the anti-diagonal).** Let I be an arc of an axis on which W != 0. If P = 0 and
s1 = 0 on I, then S = 0 on I.
Proof. Lemma 2 (e): 0 = (P + B0 s1)' = -2 B0 s2 (T - tau), and T - tau != 0 where W != 0 (Lemma 2 (d)).  QED
(P = s1 = 0 is the form of the second jet at a point of a stellarator-symmetry line; Corollary 4 says that this form
cannot persist along the axis unless the strain vanishes.)

## 2. Near-axis dictionary (proved, given the first-order Garren-Boozer / Landreman-Sengupta forms; checked against Lemma 2)

Landreman-Sengupta first order (refs/near_axis_quasisymmetry.tex): in the Frenet frame, with the helical angle vartheta,
X1 = (etabar/kappa) cos vartheta, Y1 = (kappa/etabar)(sin vartheta + sigma cos vartheta); nu := (iota_0 - N)/l' (helical
transform per unit length); u = (1/G) d r/d phi at fixed (r, vartheta). Then, on the axis,

    S_perp = (1/B0) [[-kappa'/kappa, kappa^2 sigma'/(2 etabar^2)], [kappa^2 sigma'/(2 etabar^2), kappa'/kappa]],
    P = kappa'/kappa - nu sigma,     T = tau + nu etabar^2/kappa^2,
    Q = nu [[kappa^2 (1 + sigma^2)/etabar^2, -sigma], [-sigma, etabar^2/kappa^2]],

the symmetry of h_perp is the Riccati equation sigma' + nu (etabar^4/kappa^4 + 1 + sigma^2) + 2 tau etabar^2/kappa^2 = 0,
and Lemma 2 (b), (c), (d) hold identically (Lemma 2 (c) is the derivative of the Riccati equation). So

    S = 0 on the axis   <=>   kappa' = 0 and sigma' = 0.

At the crossing x0 of the axis with a symmetry line (stellarator symmetry: kappa' = 0, sigma = 0, P = 0, s1 = 0; normal
form of the guide, Sec. 4.3 and Finite statement (AX): B0 = 1, kappa = k = 1, n = e_x = the line, b = e_y,
Hess chi(0) = [[0,h,1],[h,0,0],[1,0,0]], grad u(0) = [[0,r,1],[t,0,0],[-1,0,0]], r = h - g/2, t = 2s - h + g/2):

    tau = -r = g/2 - h,    T = -h,    nu etabar^2 = -g/2,    nu/etabar^2 = 2h - 2s - g/2,    s = s2 = sigma'/(2 etabar^2).

The three parameters (h, g, s) of (AX) are the first-order near-axis data (tau, nu, etabar) at the symmetric point, the
relation (E0) at x0 is the Riccati equation, and

    (AX)(i):  s(x0) = 0   <=>   sigma'(x0) = 0   <=>   tau = -(nu/2)(e + 1/e),  e = etabar^2/kappa^2
              <=>   Hess_perp chi = (|B|/2) [J, Hess_perp psi] at x0     (J = rotation by pi/2 in the normal plane)

(Mercier's formula for the rotational transform on the axis with a cross-section that does not rotate against the Frenet
frame at that point.) The orchestrator's (*) of the brief is confirmed, with the correction that in terms of the helical
angle the symmetry field is d/dphi alone: no d/dtheta contribution, the off-diagonal strain is kappa^2 sigma'/(2 etabar^2).

## 3. Pointwise statements for the general case (implications proved; the statements themselves are OPEN)

In normal form (B(0) = u(0) = e_z, grad F(0) = 2 e_x, so kappa = B0 = 1, n = e_x, b = e_y) the second jet of a general
jet at an axis-type point (u(0) x B(0) = 0) is

    Hess chi(0) = [[-P, -T, 1], [-T, P, 0], [1, 0, 0]],    grad u(0) = [[u11, u12, 1], [u21, -u11, 0], [-1, 0, 0]],

five real parameters (P, T, u11, u12, u21) with s1 = u11, s2 = (u12 + u21)/2, tau = -u12, W(0) = c (T + u12).

**(AXG_L)** Every real stage-L jet (chi, u) (guide Definition 4.1; no symmetry assumed) with u(0) x B(0) = 0 and
W(0) != 0 has S_u(0) = 0, i.e. u11 = 0 and u12 + u21 = 0.

**(AXG'_L)** (weaker) Every such jet has S_u(0) = 0, or P = 0 and u11 = 0 (second jet of stellarator-symmetric type).

The restriction of (AXG_L) to jets invariant under the half-turn about e_x (they have P = u11 = 0) is part (i) of (AX).
(AXG_L) for some L is equivalent, over C, to: there is no formal solution of E at an axis-type point with W != 0 and
non-zero strain at the point.

**Theorem G.** Assume (AXG'_L) for some L. Let Gamma be an embedded closed curve, B a vacuum field near Gamma with
B != 0 tangent to Gamma, and u a normalised witness of class C^(L-1) near Gamma with u x B = 0 on Gamma. If W is not
identically zero on Gamma, then S_u = 0 on Gamma, Gamma is a round circle, and Hess_perp psi is indefinite at every
point of Gamma where W != 0. In particular no vacuum field with a normalised C^(L-1) witness has a closed elliptic axis.
No stellarator symmetry, no analyticity of u, no flux surfaces are assumed.

Proof. W restricted to Gamma is real-analytic (it depends on B only) and not identically zero, so the set
Gamma_W = {W != 0} is open and dense in Gamma. On Gamma_W the witness is u = grad F x grad G / W, so S restricted to
Gamma_W is continuous (indeed analytic). Suppose S != 0 at a point of Gamma_W; then S != 0 on an arc I in Gamma_W. At
each point of I the Taylor polynomials of (chi, u) form, after a rotation and a scaling, a real stage-L jet with
u(0) x B(0) = 0, W(0) != 0 and non-zero strain, so P = 0 and s1 = 0 there by (AXG'_L). By Corollary 4, S = 0 on I:
contradiction. Hence S = 0 on Gamma_W and, by continuity, on Gamma. Corollary 3: Gamma is a circle and det Q < 0 where
W != 0. For an elliptic axis W != 0 on Gamma (M26 Lemma 19) and det Q > 0: contradiction.  QED

Remarks. 1. Compared with the stellarator-symmetric theorem (guide Theorem 1.1): no symmetry line, no Lemma F, no
propagation lemma, no analyticity of u, and only the strain AT the axis point is needed (the analogue of part (i) of
(AX) alone); the price is a finite statement about general jets (five parameters instead of three, no parity).
2. For a stellarator-symmetric field the theorem applies as well: (AXG'_L) would replace (AX) altogether.
3. The local version: an axis arc of a vacuum quasisymmetric field with W != 0 is a circular helix arc if (AXG'_L) holds.
4. Why (AXG') and not only (AXG): by the count of Section 4 the stage-9 jets with non-zero strain over axis-type second
jets are expected to form a 3-dimensional set, and the invariant jets (which exist at stage 9: Section 4) already are
one; so (AXG_9) is false, while (AXG'_9) is not excluded by anything known. The exceptional locus only has to be one
that the axis equations of Lemma 2 cannot follow.
