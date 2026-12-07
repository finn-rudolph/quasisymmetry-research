+++
id = "bebcf961"
title = "(N) near the circle for fields bounded on a fixed tube (M126 Theorem 13)"
kind = "side result"
group = "(N)"
tags = ["N", "vacuum", "near-axis"]
status = "proved"
part_of = "2f15dd88|(N): no exactly QS vacuum field with a closed elliptic axis"
updated = "2026-12-07 15:40 by the graph merge of round 17 (Claude Opus 5.5)"
statement = """
For N >= 1 and r0, Bmax > 0 there is delta > 0 such that no pair as in [[2f15dd88|(N): no exactly QS vacuum field
with a closed elliptic axis]], with |B| = 1 on an axis of length 2 pi N and B a vacuum field with |B| <= Bmax on the
tube of radius r0 around the axis, has ||kappa - 1||_H8 + ||tau||_H8 <= delta (equivalently, sup-norm closeness with
another delta). Nothing is assumed about the region where u exists; delta is not explicit."""

[[evidence]]
level = "proved"
grade = "accepted in outline"
verdict = """
Theorem 13 ((N) near the circle for fields that are bounded vacuum fields on a tube of fixed radius) ... Accepted in
outline ... Missing for ACCEPTED: written proofs of the quoted analytic facts (analyticity of X1^reg from H^10 x H^9
to H^5 with a uniform remainder bound; the solution operators of the two scalar ODEs; the bound on R(nu) including
the terms from y1, y2 and the implicit function of (R)) (M126 REVIEW, verdict 22)"""
verdict_refs = ["swarm/M126/REVIEW.md#22"]
note = """
The two exact facts behind step (3), the principal symbol and the coefficient -8i|K|^2 conj(Q) of the fourth
derivative of Q, are confirmed by `review/C_thin/`; they are inputs (M126 REVIEW, Errors 1). Part (b): u is Killing
under a logarithmic condition."""
files = [
  "swarm/M126/lane/result.md (l. 2453-2516)",
  "swarm/M126/lane/code/nbhd_symbol.py",
  "swarm/M126/review/C_thin/sheared.py",
]
depends_on = [
  "0b48df7e|Circle isolated among level-<=4 solutions with a frequency bound (M126 Theorem 12)",
  "4e61c220|Loop identities (S4.1) and (LM) on a closed QS axis (M126)",
  "64f35a61|M126's near-axis hierarchy, levels <= 4 (vacuum, strong-QS form)",
]
+++
- M126's headline unconditional partial result for (N) (M126 REVIEW, Important); it gives the conclusion of
  [[6493f896|Theorem G]] near circles without (AXG').
- Without the tube bound: (a) is (N) itself; (b) at h_F != 0 holds without any bound, [[f27f23fa|Closed QS vacuum axes
  with W not identically 0 and h_F != 0 are Killing circles with h_F > 0]]; at h_F = 0, [[568b700f|No closed QS vacuum
  axis with W != 0 and h_F = 0]]. Theorem 13's logarithmic condition is automatic at h_F <= 0 by (LM) and unneeded at
  h_F != 0, so with the tube bound (b) holds without it (M144 REVIEW verdicts 3-4; the h_F = 0 part accepted in
  outline). The level-<=4 form near the circle is open: [[e1b4e0f8|Circle isolated among level-<=4 solutions without a
  frequency bound (M126 open question 3)]]. X60's neighbourhoods ([[545314ce|(N) near noncircular spherical axes (X60
  sign theorem)]]) degenerate exactly at the circle; uniformity: X60 REVIEW open question 5.
