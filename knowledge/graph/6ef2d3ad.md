+++
id = "6ef2d3ad"
title = "No transversal place of all-large type (M146 Prop. C)"
kind = "lemma"
group = "(T) tree"
tags = ["N", "vacuum", "near-axis"]
status = "proved"
updated = "2026-12-07 15:40 by the graph merge of round 17 (Claude Opus 5.5)"
statement = """
For delta != 0 and all other constants. In the grading t, c, d, a, u, v of weight 1 and eta of weight 2 on X88's chart,
the degree-raising part of D and the top parts of the eight rows are free of all constants except through T = delta
t. No place of an invariant curve with R_0 in I(S), and no transversal divisorial valuation of an invariant surface
with R_0 in I(S), has nu(t) = nu(c) = nu(d) = -n < 0 and nu(a), nu(u), nu(v) >= -n: its leading point would be one of
the two ray solutions of the top field, where the top part P_0 of R_0 is nonzero (-768 after scaling to mu = 1)."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Lemma 4.1 (the all-large grading) (t, c, d, a, u, v weight 1, eta weight 2). D raises the degree by at most one; its
degree-raising part D_inf and the top parts ... contain no constant except through T = delta t; P_0 has
eta^2-coefficient -16. ACCEPTED (exact) (M146 REVIEW, verdict 4); Lemma 4.2 and Proposition C (no transversal
valuation of type (H); uses delta != 0 and R_0 only). ... ACCEPTED. Proof read ... Own solve (propC_own.txt (3)): mu =
0 has no solution with Tcd != 0; at mu = 1 the two ray solutions are 58(c+d) = -59, 1073T = 928d + 472, 116d^2 + 118d
- 29 = 0 (the lane's equations), and P_0 = -768 at both (verdict 5)"""
verdict_refs = ["swarm/M146/REVIEW.md#4", "swarm/M146/REVIEW.md#5"]
note = """
A second constant-free boundary (positions and velocities all large, eta doubly), the analogue of [[beca9ab9|The
velocity boundary of the fixed-profile level-5 rows (X88)]] for the hyperplane at infinity of the whole chart. The
referee recomputed the grading with own code from the X88 referee's engine (`propC_own.txt` (1)-(3))."""
files = ["swarm/M146/lane/result.md (§4)", "swarm/M146/lane/proof/alllarge_top.py",
         "swarm/M146/lane/proof/alllarge_fix.sing", "swarm/M146/review/propC_own.txt"]
depends_on = ["d25aee00|X88's raw-row field D and the eight fixed-profile rows are Laurent in t, c, d (X88 §1)"]
+++
- The non-transversal (all valuations) form is [[090c104e|The all-large boundary is empty off Tcd = 0 (M146 Prop. D)]].
