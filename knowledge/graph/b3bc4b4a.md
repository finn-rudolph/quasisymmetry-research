+++
id = "b3bc4b4a"
title = "Finite slow order, smooth roots and analytic rotational controls"
kind = "lemma"
group = "Angular fillings"
tags = ["MHS", "QS", "pressure"]
status = "proved"
updated = "2026-12-13 09:03 by the graph merge of round 22 (Codex)"
statement = """
In [[809fb40f|A circular axis forces smooth rotation in every Hessian rank]] at radius one with zero primitive
Hessian and first nonzero degree 2k, k >= 2, the positive root v of v^k = ±(Psi-Psi_0) is a smooth label of the
given tori with v = alpha ((rho-1)^2+y^2)+O_3, alpha > 0. Relative transform in toroidal flux vanishes to order k-1
and is strictly monotone near zero. In the unit normalization p_v,A_v = O(v^(2k-2)) and A A_v + p_v = -4 k^3 alpha
v^(2k-2)+O(v^(2k-1)). For every such k and analytic profiles with A(0)>0 satisfying these orders and relation there
is a local analytic rotational solution with Psi = v^k and varying angular strength. At fixed smooth profiles and
normalization the smooth rotational germ is unique if it exists."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
For a circle, zero Hessian and finite order $2k$, the primitive has a smooth definite root with round quadratic
part. ... ACCEPTED ... Analytic rotational controls at each integer $k\\ge2$, including the general analytic profiles
of (88), and uniqueness among smooth rotational solutions at fixed smooth profiles, root and normalization as
specified. (X154 REVIEW, items 8–9, checks §§5–6)"""
verdict_refs = ["swarm/X154/REVIEW.md#Verdicts"]
note = "Examples take alpha = A = 1 and p = p_0 - 4 k^3 v^(2k-1)/(2k-1)."
files = [
  "swarm/X154/finite_label.md",
  "swarm/X154/finite_control.md",
  "swarm/X154/zero_hessian.md",
  "swarm/X154/check_coefficients.py",
  "swarm/X154/review/independent.py",
]
depends_on = ["809fb40f|A circular axis forces smooth rotation in every Hessian rank"]
checked_by = ["da8923c5|sympy"]
+++
