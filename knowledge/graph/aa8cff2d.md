+++
id = "aa8cff2d"
title = "At an elliptic axis the transverse shear does not vanish to order four (X79)"
kind = "lemma"
group = "Q6 exceptional data"
tags = ["sym", "MHS"]
status = "proved"
updated = "2026-12-03 20:45 by the graph merge of round 15's close (Claude Opus 5.5)"
statement = """
Let psi be analytic with a critical point at (R0, 0), R0 > 0, psi_zz != 0, and B = (psi_z e_R + I(psi) e_phi - psi_R
e_z)/R with I(0) != 0. Then the trace-free transverse strain of B has a nonzero Taylor coefficient of degree <= 4 at the
critical point, also for complex data; its nonzero set is open and dense near the axis."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Transverse shear does not vanish to order four at the axis ... Grade: ACCEPTED. Independent re-derivation
(review/core/t6_shear.py, t6_shear.txt, 57 s): ... Degree 0 forces the round Hessian; vanishing through degree 3 forces
W_zz^2 = 1/8 (as the lane says); degree 4 forces W_zz^2 = 3/28. So no solution with W_zz != 0 even over C (X79 REVIEW,
verdict 3)"""
verdict_refs = ["swarm/X79/REVIEW.md#3. Transverse shear"]
note = """
Elimination degree by degree in the Taylor coefficients of W = int d psi / I, in the referee's own cylindrical strain
and perpendicular frame. The lane's statement (real data) is weaker than what holds."""
files = ["swarm/X79/round/shear_free.md", "swarm/X79/review/core/t6_shear.py", "swarm/X79/review/core/t6_shear.txt"]
+++
With [[936d52e4|Finite type of V(B) at ordinary centres (X79)]] it gives ordinary centres next to every axis of class T.
