+++
id = "fca6d7dc"
title = "(N_sigma) near symmetric helical Killing jets (M126 Theorem 7, Corollary 7.3)"
kind = "side result"
group = "(N)"
tags = ["N", "vacuum", "sym", "near-axis"]
status = "proved"
part_of = "7f470209|(N_sigma): (N) for stellarator-symmetric fields"
updated = "2026-12-01 21:52 by the graph merge of round 13's close (Claude Opus 5.5)"
statement = """
A stellarator-symmetric QS germ (vacuum, W != 0 on the axis) whose 12-jet of axis data at a symmetric axis point is
near M126's jets A, B, C, D (elliptic), E or H (hyperbolic), or near an open set of symmetric Killing jets around
them, has u Killing. Hence [[7f470209|(N_sigma): (N) for stellarator-symmetric fields]] holds on that open class.
Jet order 11 is not enough."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Lemma 7.1, Lemma 7.2 (symmetric germs have symmetric jets; the detuned direction makes every symmetric Killing jet
degenerate) ... ACCEPTED (M126 REVIEW, verdict 11); Theorem 7 and Corollary 7.3 (in the stellarator-symmetric class
the symmetric helical Killing germs are isolated; (N_sigma) on the corresponding open class) ... ACCEPTED (exact +
proof) (verdict 12)"""
verdict_refs = ["swarm/M126/REVIEW.md#11", "swarm/M126/REVIEW.md#12"]
note = """
Own code: rank dF_12(p_B) = 28 = dim - 10, kernel Killing (9) + R v_e, D^2F_12[v_e, v_e] not in Im dF_12 (in the
image at m = 11). The proof of (c) uses constant rank along the symmetric Killing family, a one-variable reduction
and ODE uniqueness through Proposition 7.1."""
files = ["swarm/M126/lane/code/sym_rigidity.py", "swarm/M126/review/A2_ranks/thm7.py"]
depends_on = [
  "7f4c1a9f|Levels <= 4: a flow on 9 dimensions with one conserved function (M126 Prop. 7.1)",
  "64f35a61|M126's near-axis hierarchy, levels <= 4 (vacuum, strong-QS form)",
]
+++
- Lemma 7.2: within levels <= 4 every symmetric Killing jet has one first-order deformation (the detuned direction),
  so the stage-11 injectivity at the symmetric jets of the (AX) programme ([[a43ac028|Normalized Gamma11 is finite
  (X41)]], [[5dcb6653|The v_s0 = 0 half of J11 along the symmetric jets is injective]], [[812095de|Local rigidity at
  the constructed Gamma11 backgrounds (X41)]]) must use higher levels. Theorem 7 corroborates those facts and covers
  less; the truncations differ (M126 REVIEW, Relation to the graph).
- Non-symmetric germs near a symmetric Killing jet: M126 open question 4 (Remark 7.4).
