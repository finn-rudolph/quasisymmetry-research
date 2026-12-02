+++
id = "bbc9d5c5"
title = "(AX0)(ii) at stage 9: s = d2 = 0 forces the five targets (astra-AX0, M115)"
kind = "side result"
group = "(AX0)(ii)"
tags = ["AX", "AX0", "vacuum"]
status = "proved"
updated = "2026-12-01 21:40 by the graph merge of round 13's close (Claude Opus 5.5)"
statement = """
For all complex h != 0 and g_1 != 0, every (AX0) stage-9 jet with s = 0 and d2 = [x^2] u_z = 0 satisfies the five
targets of (AX0)(ii); hence every stage-9 failure of (ii) ([[c0355e38|(AX0)(ii) fails at stage 9 (1554 exceptional h)]])
has d2 != 0."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
(ii), the branch d2 = 0 with h != 0 (rows 4-5): for all complex h, g != 0, a stage-9 jet with s = d2 = 0 has
c2 = v2 = d3 = v3 = 0. ACCEPTED (exact, one engine: Singular over Q with h, g as units; the equations are validated
by verdicts 1-2) (M115 REVIEW, verdict 5)"""
verdict_refs = ["swarm/M115/REVIEW.md#5"]
stage = "9"
files = ["swarm/M115/astra/PROOF.md (Sec. 2)", "swarm/M115/review/verify_rerun.txt"]
depends_on = ["1c96d21a|astra-AX0's jet system (jet_equations.py; M115)", "8940ea6a|Singular"]
+++
On h = 0 the same holds for all complex g_1 at stage 9 (M55 Part B, in [[ec5ecdc5|(AX0)(ii)]]'s evidence). M55's links
2-4 are the analogue at stage 10.
