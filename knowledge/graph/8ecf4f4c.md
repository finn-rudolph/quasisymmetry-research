+++
id = "8ecf4f4c"
title = "Goal"
kind = "goal"
group = "Goal"
tags = []
status = "proved"
updated = "2026-12-13 18:52 by the graph merge of round 23 (Claude Opus 5.5)"
statement = """
Find an exact quasisymmetric MHD equilibrium that passes the acceptance tests of PROBLEM_STATEMENT.md, or prove that
none exists."""
missing = "none"

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
ACCEPTED. Answer Question 1 affirmatively for the stated smooth angular filling. ... One Euclidean rotation group
preserves the field and each given torus. (X162 REVIEW, Important and links 1–13)"""
verdict_refs = ["swarm/X162/REVIEW.md#Important", "swarm/X162/REVIEW.md#Verdicts", "swarm/X164/REVIEW.md#Verdicts"]
note = """
In the smooth nonvanishing regular angular filling of the project, condition 4 is impossible. Level exact through
the accepted finite input. This also includes force-free fields with variable multiplier."""
files = ["swarm/X162/proof.md", "swarm/X162/force_free.md", "swarm/X164/audit.md"]
depends_on = ["9bf982ee|Angular QS on a filled solid forces one rotation of the field and the given tori"]
+++
Nonexistence in the angular filling convention of PROBLEM_STATEMENT.md and OPEN_QUESTIONS.md, Question 1, by
[[9bf982ee|Angular QS on a filled solid forces one rotation of the field and the given tori]]. This requires varying
strength on every regular torus down to the axis. Round 23: isolated isodynamic tori are allowed ([[347df7d1|Angular
fillings with isolated isodynamic tori are rotational]]), and C^520 replaces smoothness ([[606ceaad|Angular rigidity
at finite differentiability (C^520 globally, C^64 near the axis)]]). Not settled: weak QS alone, null axes,
accumulating isodynamic tori ([[cb833b77|Rotation across accumulating isodynamic tori]]) and C^1 fields
([[e328d187|Angular rigidity for C^1 fields]]). QS on an interior shell alone does not suffice: [[5a842a33|A smooth
filling with a sheared QA interval that loses rotation outward]] has no continuous symmetry, while
[[da88e81d|Real-analytic fillings with an angular shell are rotational]] covers analytic fields.
