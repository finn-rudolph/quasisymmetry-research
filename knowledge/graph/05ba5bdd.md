+++
id = "05ba5bdd"
title = "No stage-10 row or constant combination has a sign on the real stage-9 fibre at 12 points (M65)"
kind = "side result"
group = "Q2"
tags = ["AX", "vacuum", "real"]
status = "open"
updated = "2026-12-01 21:52 by the graph merge of round 13's close (Claude Opus 5.5)"
statement = """
At each of 12 rational parameter points (h, g, s) (7 elliptic, 4 hyperbolic, 1 parabolic), each informative stage-10
row of CORE10 (core[5], [6], [8], [9], [17]) takes both signs on the real points of the stage-9 fibre, and no
constant linear combination of any subset of them is positive at all real points of the fibre."""

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = """
Prior-art first test (PRIOR_ART.md, prior/): real counts and the LP: CLAIM (msolve's real boxes, one engine; signs
exact given the boxes; counts at (1, 6, 1) and (1, 6, 3/5) agree with M32, M40) (M65 REVIEW, verdict 10)"""
verdict_refs = ["swarm/M65/REVIEW.md#10"]
covers = "12 rational parameter points"
stage = "10"
note = """
55 to 106 real points of 536 per fibre. F1, F2 are constant multiples of core[8], core[5] and F3, F4 lie in the
constant span of core[5], [6], [8], [9] at a fixed point, so no combination of F1..F4 with parameter-only
coefficients has a sign there; M63's own F5 is not covered."""
files = ["swarm/M65/PRIOR_ART.md"]
depends_on = ["73a41666|CORE10", "cf2727dc|msolve"]
+++
Certified real common zeros of row triples in D_ell: [[d3459ac5|Real common zeros of three stage-10 rows in D_ell
(M65)]]. So no sign, rigidity or (R_A) statement gives (i) over R where Theorem 1 needs it (M65 REVIEW, verdict 11,
heuristic as a general statement). Isotropy audit: [[db5a2bda|Isotropy audit of (AX)(i): no exception on the only
definite locus h = +-i/2 (M65)]].
