+++
id = "c88d7cfc"
title = "Single-torus classification of annular López vacuum fields and covers (X145)"
kind = "side result"
group = "Explicit equilibria"
tags = ["vacuum", "constr"]
status = "proved"
updated = "2026-12-12 20:10 by the graph merge of round 21 (Codex)"
statement = """
Let N(z) = (1-z^2,i(1+z^2),2z) and g be holomorphic on 0 <= r_- < |z| < r_+ <= infinity. For integer d >= 1 take a
single-valued nonzero simple root z there of N(z^d).X = g(z) on a neighbourhood of a smooth compact connected
embedded invariant torus of B = grad arg z. Compactness forces the Laurent coefficient c_d real and one-turn
closure in potential time. If d_S F wedge d_S(BF) = 0 there, F = |B|^2, then d = 1 and g = c_0 + c_1 z - conj(c_0)
z^2 throughout the annulus. The field is the translated azimuthal vacuum. Its compact invariant tori have varying
resonant angular QA in the natural marking and fail finite transverse two-term QS."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
Finite support, classification and converse — ACCEPTED. (X145 REVIEW, verdicts 7-9)"""
verdict_refs = ["swarm/X145/REVIEW.md#7-9"]
note = """
Applies for any foliation. Complete-orbit fillings are rotationally invariant. The defining normal in the rank
test is from a regular label."""
files = ["swarm/X145/vacuum.md", "swarm/X145/surface.md", "swarm/X145/review/audit.md"]
depends_on = ["caa0259d|Angular QS, resonance and common time profiles on one torus (X145)"]

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Symbolic identities — exact, ACCEPTED. (X145 REVIEW, verdict 10)"""
verdict_refs = ["swarm/X145/REVIEW.md#10"]
covers = """
Root frame and signed Laurent coefficients."""
files = ["swarm/X145/check.py", "swarm/X145/check.txt"]
depends_on = ["da8923c5|sympy"]
+++
