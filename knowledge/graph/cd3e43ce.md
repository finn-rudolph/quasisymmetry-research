+++
id = "cd3e43ce"
title = "Period normalization: a free circle action and the profile identity D = (1/tau) d(tau C)/dp (X76)"
kind = "lemma"
group = "Q4"
tags = ["pressure", "sym", "Q5"]
status = "proved"
updated = "2026-12-23 09:16 by the graph merge of round 25 (Claude Opus 5.5)"
statement = """
Let B, p, u satisfy B x u = grad p, div B = div u = 0 and u.grad|B| = 0 on a shell of regular compact pressure tori on
which |B| is nonconstant on a dense set of tori. Then on each torus all u-orbits are closed with one least period T(p),
smooth in p, the u-direction is constant on the shell, and K = tau u with tau = T/(2 pi) generates a free circle action
with B x K = grad Psi, d Psi = tau dp; the quotient of the shell is an annulus. If moreover the one system holds (curl B
= -u - D(p) B with B.u = C(p)), then L_K B^flat = 0 (K is a strong quasisymmetry) and D = (1/tau) d(tau C)/dp = C'(p) +
C (log tau)'(p): where C != 0 the period is fixed by the profiles, (log T)' = (D - C')/C, and D = C'(p) only if C T'
= 0. With F = tau C and p = P(Psi), curl B = -P'(Psi) K - F'(Psi) B."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
Regular quotient (Section 1) ... if H|T_s is nonconstant, all u-lines on T_s are essential circles of one least period
T(s); the u-direction is a smooth function of s, hence constant on the shell once nonconstant-H tori are dense, and T(s)
is smooth; K = tau u (tau = T/2 pi) is a free circle action with B x K = grad Psi, d Psi = tau dp; the quotient is I x
S^1 (an annulus) ... ACCEPTED (X76 REVIEW, verdict 1); Profile identity (5) ... L_K B^flat = 0, and D = dF/dPsi with F =
tau C, i.e. D = (1/tau) d(tau C)/dp = C'(p) + C (log tau)'(p); J = -P'(Psi) K - F'(Psi) B. ACCEPTED (re-derived ...;
exact check on the c = 1 family, A9) (verdict 7)"""
verdict_refs = ["swarm/X76/REVIEW.md#1", "swarm/X76/REVIEW.md#7"]
note = """
Proof read line by line: the period matrix L(s)(n, m)^t = (0, T(s))^t also covers isodynamic tori between dense
nonconstant ones; L_K B^flat = -D d Psi + dF is basic and its integral over a period vanishes. Exact check on an
explicit Grad-Shafranov family (`review/axisym_family.py`, A9; 30-digit quadrature, force residual 1e-26). Known in
substance: the circle action of Burby, Kallinikos, MacKay, Section 8 (under L_u B^flat = 0, u.B != 0; X76 gets the
common period for (W) by the rational-direction argument) and their current decomposition J = -p'(psi) u - C'(psi) B
(`thm:qmBJ`)."""
files = ["swarm/X76/lane/result.md", "swarm/X76/review/axisym_family.py", "swarm/X76/review/axisym_family.log",
         "swarm/X76/review/ap_factor.py", "swarm/X76/review/ap_factor.txt"]
+++
- In the (AX_p) normalization of `statements/AXp.md` (u.B = 1, curl B = -P(psi) u - l(psi) B) the same computation
  gives l = (log T)'(psi): the Killing candidate is exp(int l dpsi) u. For the one-system u_o = C u of
  [[190c9e49|Theorem A_p]] the factor is a(p) = C(p) exp(-int D/C dp), exactly the a of M26 Lemma P1 that the proof of
  A_p uses, and identity (5) is equivalent to tau a = constant: A_p's Killing field u_o/a(p) is a constant multiple of
  K, so it has a constant period on every such shell without (AX_p) (X76 REVIEW, addendum 4 Dec, verdict 12, ACCEPTED;
  exact checks `swarm/X76/review/ap_factor.py`, `ap_factor.txt`). At a zero of C, (5) gives D = C'.
- The raw quotient by the flow of u can fail to be T1 (an isodynamic torus with irrational u-direction) and can be
  non-Hausdorff (a degenerate pressure axis, X76 Section 3 with c = 0). In every axisymmetric equilibrium with p'' !=
  0 the one-system u = p'(psi) K is not Killing (X76 REVIEW, verdict 6, ACCEPTED, exact on an explicit family); the
  graph states the conclusions as "u = a(p) K, K Killing" ([[ce977e39|A magnetic symmetry forces u = fK on the
  rank-two stratum, Killing if K.B is nonzero]]).
- The bundle form built on K: [[bfb4fc4c|Bundle form: a full-profile equilibrium is planar data plus a fibre-periodic
  metric (X76 Section 4)]]. At a nondegenerate elliptic axis: [[d062b43e|Axis dichotomy for a smooth (W) generator at
  a nondegenerate elliptic axis (X76 Section 2)]].
