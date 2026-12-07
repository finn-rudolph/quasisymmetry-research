+++
id = "5ffc5ac5"
title = "Velocities stay finite over finite positions (M146 Lemma A)"
kind = "lemma"
group = "(T) tree"
tags = ["N", "vacuum", "near-axis"]
status = "proved"
updated = "2026-12-07 15:35 by the record's referee of round 17 (Claude Opus 5.5)"
statement = """
At every value of the constants, let S be D-invariant on X88's chart with R_0 in I(S), and nu a discrete valuation of
C(S) transversal of order k (nu(Df) = nu(f) + k - 1 if nu(f) != 0, nu(Df) >= k if nu(f) = 0). If t, c, d are units at
nu, then a, u, v, eta are regular at nu. Hence an invariant curve with R_0 in I(S), D != 0 on C(S) and t not constant
is finite over its position image, which is a closed curve in (C^*)^3, and all its places at infinity lie over the
boundary of the position torus: a curve never reaches the velocity boundary of [[beca9ab9|The velocity boundary of the
fixed-profile level-5 rows (X88)]] over finite positions."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Lemma A and Corollary A1 (finite positions) (result.md §1-§2). At a valuation of F, transversal of order k in the
sense (T), with t, c, d units, the velocities a, u, v, eta are regular; all constants; of the rows only R_0. Hence a
curve S with D != 0 on F is finite over its position image B, B is closed in (C^x)^3, and every place at infinity of S
lies over the boundary of the position torus. ACCEPTED. Hand proof checked line by line ... Inputs (F1), (F2):
structure_check.py rerun (exact). Nothing missing (M146 REVIEW, verdict 2)"""
verdict_refs = ["swarm/M146/REVIEW.md#2"]
note = """
Hand proof from level two and the eta^2-coefficient -16 c d t^2 of R_0; every place of a curve is transversal (k =
nu(Dz), characteristic 0). Level exact through the field and R_0. On surfaces (velocity poles over finite positions
only on divisors tangent to the flow) M146 Remark 2.3 is accepted in outline only (verdict 3)."""
files = ["swarm/M146/lane/result.md (§1-2)", "swarm/M146/lane/proof/structure_check.py"]
depends_on = ["d25aee00|X88's raw-row field D and the eight fixed-profile rows are Laurent in t, c, d (X88 §1)"]
+++
- The pole analyses of [[58f63063|Level 5: zeros and poles of the curvature on an algebraic non-Killing orbit (X73)]]
  start at places over zero or infinite curvature and do not state this lemma, which puts every place at infinity of
  a curve over the boundary of the position torus (t, c or d zero or infinite) (M146 REVIEW, Relation to the graph
  R2).
