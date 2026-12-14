+++
id = "fec04cd5"
title = "First pair under three rows with independent curvature and clock"
kind = "open question"
group = "Pressure disk"
tags = ["near-axis", "pressure", "MHS"]
status = "open"
part_of = "41f4b452|First transport at P4 and closure of zero-pressure quadratic data"
updated = "2026-12-13 18:48 by the graph merge of round 23 (Claude Opus 5.5)"
statement = """
In [[b29712d1|Real toroidal-flux disk, transport and ten necessary pressure rows]] with the real profiles, clock and
two-coordinate algebraicity of [[dd58d814|Four longitudinal identities exclude first transport on an algebraic
surface]] and k, xi independent, can the first pair be active under Q_2 = C_32 = Q_3 = 0 alone? Can the second pair be
active alone?"""

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = """
For bounded P on this line the tests exclude rational R <= 1 and restrict nonrational R to at most six positive real
roots for the first pair or four for the second alone. ... CLAIM, internally checked only (X165 REVIEW_1, open
question 2)"""
verdict_refs = ["swarm/X165/REVIEW_1.md#Open questions and next steps"]
covers = "the extra line 2g = 4 - 9R, g != 0, of the constant comparisons, at bounded P"
note = """
The referee's own first pass; another reader should check the rate and source arguments. Rational R > 1, zero spin,
the rest of full speed and poles of P still need separate arguments."""
files = ["swarm/X165/review/p4.md", "swarm/X165/review/minors.py", "swarm/X165/review/minors.txt"]
depends_on = ["b29712d1|Real toroidal-flux disk, transport and ten necessary pressure rows"]
+++
X165 REVIEW_1, open question 1. The dimension bound of [[c85d154f|P4 bounds the dimension when an early transported
pair is active]] reduces the unrestricted independent problem to this surface and the case of free tilt.
