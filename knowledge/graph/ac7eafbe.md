+++
id = "ac7eafbe"
title = "Is a quasisymmetric sum of two symmetric fields symmetric?"
kind = "open question"
group = "Sums of fields"
tags = ["QS", "sym", "MHS", "vacuum"]
status = "open"
updated = "2026-12-23 09:13 by the graph merge of round 25 (Claude Opus 5.5)"
statement = """
Let P_1, P_2 be nonisodynamic solutions of curl P = lambda P with the same constant lambda (vacuum included),
invariant under Euclidean Killing fields u_1, u_2 that are not parallel as vector fields. If P_1 + P_2 is weakly
quasisymmetric on an open set, is it invariant under a Euclidean Killing field?"""

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = """
Open (CLAIM, conjecture), axis-free form of 5.7. ... no counterexample. (M290 REVIEW, Relation to the graph)"""
verdict_refs = ["swarm/M290/REVIEW.md#Verdicts", "swarm/M290/REVIEW.md#Relation to the graph"]
covers = """
Small amplitudes on the backgrounds of [[b25b1859|Sums with different symmetry fields at small amplitude]], and
finitely many mode pairs at all amplitude ratios (exact certificates)."""
files = ["swarm/M290/result.md (§5)", "swarm/M290/review/gamma0_pairs.txt"]
depends_on = ["b25b1859|Sums with different symmetry fields at small amplitude"]
+++
M290 REVIEW, open question 1. With genuine screws and a nonzero axial background no quasisymmetric sum is known at
all. Examples with symmetric sums: [[cfcab9c0|Exact quasisymmetric sums of fields with different symmetries]].
