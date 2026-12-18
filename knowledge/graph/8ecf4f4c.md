+++
id = "8ecf4f4c"
title = "Goal"
kind = "goal"
group = "Goal"
tags = []
status = "proved"
updated = "2026-12-18 by the graph merge of round 24 (Codex)"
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

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Exact, ACCEPTED ... The nonsymmetry condition of the project is impossible. (X186 REVIEW, extension of 347df7d1,
9bf982ee and 8ecf4f4c)"""
verdict_refs = [
  "swarm/X186/REVIEW.md#Relation to the graph",
]
note = """
Level exact through the smooth angular theorem on an inner solid. The same obstruction holds with arbitrary
regular isodynamic leaves."""
files = [
  "swarm/X186/proof.md",
  "swarm/X186/result.md",
]
depends_on = [
  "fc0f10e6|Rotation of the smooth filling with arbitrary isodynamic tori",
]
+++
In the angular convention of PROBLEM_STATEMENT.md, [[9bf982ee|Angular QS on a filled solid forces one rotation of
the field and the given tori]] rules out condition 4. In the smooth setting [[fc0f10e6|Rotation of the smooth
filling with arbitrary isodynamic tori]] permits arbitrary regular isodynamic tori. With varying strength on
every regular leaf see also [[606ceaad|Angular rigidity at finite differentiability (C^520 globally, C^64 near
the axis)]]. Weak QS alone, null axes and [[e328d187|Angular rigidity for C^1 fields]] remain separate. For a
shell alone compare [[5a842a33|A smooth filling with a sheared QA interval that loses rotation outward]] and
[[da88e81d|Real-analytic fillings with an angular shell are rotational]].
