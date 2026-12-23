+++
id = "fbde3d73"
title = "Zero primitive Hessian forces a circle and a round quartic"
kind = "lemma"
group = "Angular fillings"
tags = ["MHS", "QS", "pressure"]
status = "proved"
updated = "2026-12-23 09:15 by the graph merge of round 25 (Claude Opus 5.5)"
statement = """
In [[5a3f3149|Angular action, axial regularity and phase periods]], zero normal Hessian of Psi forces a circle,
tau=lambda/2=0 on the axis and global rotation of B and every given torus. A nonzero quartic is q(a_1^2+b_1^2)^2, q
!= 0, in physical orthonormal Frenet coordinates. The square root of sgn(q)(Psi-Psi_0) is then a smooth definite
label. Vanishing to higher or infinite order is allowed."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
Circularity, $\\tau=\\lambda/2=0$ on the closed core, global rotation, and a smooth definite label
$\\sqrt{\\epsilon(\\Psi-\\Psi_0)}$ and round leading form when the quartic is nonzero, with $\\epsilon$ chosen for
positivity. ... ACCEPTED (X156 REVIEW, item 6, check §5)"""
verdict_refs = ["swarm/X156/REVIEW.md#Verdicts", "swarm/X164/REVIEW.md#Verdicts"]
note = """
The sign and flat cases use no smooth division by a flat profile. For c_4=d_4=e_4=0, S6 with X154 also suffices."""
files = ["swarm/X156/result.md", "swarm/X164/audit.md"]
depends_on = [
  "fa7660ff|Zero primitive Hessian gives two mean-subtracted moments",
  "68049543|Rigidity of the two current-dependent moment equations",
  "b3bc4b4a|Finite slow order, smooth roots and analytic rotational controls",
  "809fb40f|A circular axis forces smooth rotation in every Hessian rank",
]
+++
Lean, round 25: `QS.ZeroHessianCircle` has this fact as source and is proved in the audited tree of `QS.Rigidity`
([[fc0f10e6|Rotation of the smooth filling with arbitrary isodynamic tori]]).
