+++
id = "b43e3abd"
title = "Closed QS vacuum axes with W = 0: is u Killing? (M144, M147)"
kind = "open question"
group = "(N)"
tags = ["N", "vacuum", "near-axis"]
status = "proved"
updated = "2026-12-12 20:05 by the graph merge of round 21 (Codex)"
statement = """
Let (B, u) be a real C^2 pair near an embedded closed curve Gamma with items 1-3 of [[2f15dd88|(N): no exactly QS
vacuum field with a closed elliptic axis]] and W = B.(grad F x grad G) = 0 on Gamma (F = |B|^2, G = B(F); by
[[f27f23fa|Closed QS vacuum axes with W not identically 0 and h_F != 0 are Killing circles with h_F > 0]], W = 0 at one
point of Gamma forces W = 0 on Gamma), such that psi (d psi = (B x u).dx) has a strict transverse extremum on Gamma
(nested flux tori around Gamma). Is u a Killing field near Gamma (Gamma a circle, the pair invariant under the
rotations about its axis)? What are such pairs?"""
missing = "none"

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
ACCEPTED ... Consequently [b43e3abd] as written has empty solution set. (X140 REVIEW, verdicts 6–9)"""
verdict_refs = ["swarm/X140/REVIEW.md#9. Extremum", "swarm/X140/REVIEW.md#Errors 1"]
note = """
The implication is vacuous. A normalized pair with a strict extremum does not exist. The classification
[[53423269|Classification of all transverse primitive extrema on closed vacuum orbits (X140)]] includes the
correction to (18) and the mixed coefficient."""
files = ["swarm/X140/extremum.md", "swarm/X140/degenerate.md", "swarm/X140/mixed.md", "swarm/X140/review/normal.py"]
depends_on = ["53423269|Classification of all transverse primitive extrema on closed vacuum orbits (X140)"]
+++
The W = 0 strict-extremum question of M144 and M147 is answered by [[53423269|Classification of all transverse
primitive extrema on closed vacuum orbits (X140)]]. A constant primitive and a saddle are outside the hypothesis.
The limiting ODE question [[7e947c5b|Degenerate-axis system: is every closed solution a circle?]] concerns
different data.
