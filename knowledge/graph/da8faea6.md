+++
id = "da8faea6"
title = "Theorem A0^(2)"
kind = "implication"
group = "Theorem A0"
tags = ["AX", "AX0", "vacuum"]
status = "proved"
assumes = ["946b76e8|(AX0_2)"]
updated = "2026-11-22 14:44 by the referee of M71 (Claude Opus 5.5)"
statement = """
Vacuum, stellarator-symmetric, W has a zero of order 2 on the symmetry line at its crossing with the axis, h(x0) !=
0: (AX0_2) -> as Theorem B there (no QS field)."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
Theorems A0, A0^(2), A0^(M): same footing; ACCEPTED as implications (M71 REVIEW, verdict 13): A0, A0^(M) ACCEPTED
(as an implication) on M27 Theorem A's footing (referee_round3 M34), whose M25 part is now ACCEPTED (M71 REVIEW,
verdict 11)"""
verdict_refs = ["swarm/M71/REVIEW.md#13", "swarm/ORCH/referee_round3.md#M34", "swarm/M71/REVIEW.md#11"]
note = "The case M = 2 of M34's Theorem A0^(M)."
files = ["swarm/M34/theorem.md"]
depends_on = ["c288533e|Theorem 1", "0daabb1d|M25's line system: the part Theorem 1 uses (M71)"]
+++
