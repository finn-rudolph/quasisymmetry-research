# M134: Theorem A_p with its footing assembled (for the referee)

M35 `theorem.md` Sec. 5 with the corrections of this review. Every step points to a written argument; nothing below is
new mathematics except where marked.

## Statement

**Theorem A_p.** Assume (AX_p) (M35 `theorem.md` Sec. 5). Let (B, p, C, D) be a real-analytic solution of the
one-system curl B = -u_o - D(p) B, u_o = (C(p) B + grad p x B)/F, div B = 0, B.grad p = 0 on a connected open set N,
stellarator-symmetric about l (p o sigma = p, sigma_* B = -B), with B != 0 and C(p) != 0 on N. Let x0 in l be a point
with

    grad p(x0) = 0,     F'(x0) != 0,     Lap_perp p(x0) != 0                    (Lap_perp = d_y^2 + d_z^2).

Then u_o = a(p) K with K a Killing field, and B, p are invariant under K.

**Corollary (elliptic axis).** If moreover Gamma in N is an embedded closed C^2 curve with sigma(Gamma) = Gamma, B
tangent to Gamma, grad p = 0 on Gamma and transverse Hessian of p definite on Gamma, then (AX_p) implies that K is a
rotation field, Gamma a circle about its axis, and B, p are axisymmetric on N.

Change against M35: the hypothesis "W(x0) != 0" is written as "Lap_perp p(x0) != 0", which is what the proof uses.
The two are equivalent when F'(x0) != 0: with M26's W := B.(grad F x grad G), G := B(F), the identity W = 2 k g b^6
holds on the line with M35's g (`c5_W.py`, symbolic), and at a = 0 it gives W = -16 K^2 q b^6. At an elliptic-axis
crossing both hold.

## Proof

1. **Normalisation** (`line_formulas.md` Sec. 1). psi := Psi(p), Psi' = 1/C; u := u_o/C; P(psi) := C, l(psi) := D.
   Then (S) holds, div u = 0 (uses P = C != 0), [u, B] = 0, S_u B = -(l/2) grad psi, u(F) = 0, and
   v := c(psi) u is anti-invariant, in V(B), with [v, B] = 0, v(psi) = 0.
2. **The point** (`line_formulas.md` Sec. 6). a(x0) = -psi_0'(x0) = 0; K(x0) = F'(x0)/(2F(x0)) != 0;
   q(x0) = Lap_perp p(x0)/(4 C(p(x0))) != 0; P~_0(x0) = C(p(x0))/b^2 != 0. Take a segment I around x0 with K != 0.
3. **Normal form.** Translate x0 to the origin; a dilation x -> lambda x (lambda > 0; B(lambda .), p(lambda .),
   C -> lambda C, D -> lambda D) and, if K(x0) < 0, the half-turn about the y-axis (it commutes with sigma and
   reverses l) give K(x0) = 1; a rotation about l and B -> mu B (p -> mu^2 p, C(.) -> mu^2 C(./mu^2)) give
   c_1(x0) = 1, hence m_v(x0) = 1 with c(psi(x0)) = 1. All are symmetries of the one-system preserving stellarator
   symmetry; the conclusion is invariant under them. (M35 uses the weighted homogeneity of the conditions instead,
   asserted for E4, E6 in rem.py; the geometric argument covers every level.)
4. **Conditions** (`engine_audit.md`). By Prop. 1 (necessity, every level, with P != 0), the line functions satisfy
   E_n = 0 on I for all n. The pointwise engine `pcross.py` evaluates the same differential polynomials on the adapted
   series of the same line data (`result.md` item 5), so the Taylor coefficients at x0 solve the conditions of every
   stage. By (AX_p): s^(x0) = s^'(x0) = 0 and m_v''(x0) = m_v'''(x0) = 0.
5. **Lemma F_p** (M35 Sec. 4, ACCEPTED relative to Prop. 1 at levels 4, 6; those are now symbolic identities, c4):
   s^ = 0 and m_v'' = 0 near x0.
6. **Zero strain to second order** (`line_formulas.md` Sec. 5; `m26_transfers.md` T1): S_v = O(rho^2) on a segment
   around x0.
7. **Killing** (`m26_transfers.md` T3, M26 Cor. 3P): P = p + F/2 is not constant there (K = P'/F != 0), so v is a
   Killing field K' on N; u_o = C u = (C(p)/c(psi)) v = a(p) K'. [v, B] = 0 and v(p) = 0 give the invariance.
8. **Corollary** (`m26_transfers.md` T4): Gamma meets l at some x0 (T4a); there grad p = 0, F'(x0) != 0 (T4b, c) and
   Lap_perp p(x0) = Q(e_perp, e_perp) != 0 (T4d). By the theorem v is Killing, non-zero and tangent on Gamma
   (u_o = C(p_Gamma) B/F there), so it is a rotation field and Gamma a circle (T4e); [v, B] = 0, v(p) = 0 give
   axisymmetry.  QED

## The optional restatement of (AX_p) (route (a) of `swarm/M133/BRIEF_NOTES.md`)

(AX_p) is stated through the engine; step 4 needs Prop. 1 at all levels <= L and the faithfulness of `pcross.py`. Both
are sound (this review). If the orchestrator prefers a statement with no engine in it, use

**(AX_p)^jet.** There is L such that for every real stellarator-symmetric polynomial pair (B, psi) of degree <= L and
real numbers P_0..P_L, l_0..l_L (P_0 != 0) with B(x0) = e_y, d_x psi(x0) = 0, K(x0) = 1, Lap_perp psi(x0) != 0, for
which the Taylor coefficients at x0 of F curl B + P(psi)(B + grad psi x B) + l(psi) F B, div B, B.grad psi of total
degree <= L - 1 and of (B + grad psi x B).grad F of total degree <= L - 2 vanish (P(psi) := sum_j P_j (psi -
psi(x0))^j / j!, l likewise): s^(x0) = s^'(x0) = 0 and m_v''(x0) = m_v'''(x0) = 0, with s^, m_v computed from (B, psi)
by their definitions (s^ = -b S_v(e_x, e_perp)/c, m_v = c (u_y + i u_z) on l).

Then step 4 is: the Taylor polynomial of the solution is such a jet. A_p from (AX_p)^jet uses Prop. 1 only at levels 4
and 6 (inside Lemma F_p). The engine form implies the jet form with L replaced by L + O(1) (the necessity argument of
`engine_audit.md` Sec. 4 applied to Taylor coefficients; the exact order bookkeeping is routine and not done here). So
the jet form is the weaker hypothesis, and all existing evidence for (AX_p) is evidence for it.
