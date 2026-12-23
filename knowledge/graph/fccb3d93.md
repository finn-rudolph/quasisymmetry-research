+++
id = "fccb3d93"
title = "A field with constant Beltrami multiplier is determined by its trace on one torus"
kind = "lemma"
group = "One flux surface"
tags = ["MHS", "sym"]
status = "proved"
updated = "2026-12-23 09:06 by the graph merge of round 25 (Claude Opus 5.5)"
statement = """
Let curl B = lambda B with constant lambda on a connected open set W containing a compact surface S tangent to B. Then
B is determined near S by S and its values on S. Every orientation-preserving isometry g with g(S) = S that preserves
the trace of B on S satisfies g_*B = B on the component of W and g(W) containing S. For lambda = 0 this holds for
every isometry. In particular a transverse QA or resonant angular QS torus of revolution in a region of constant
lambda has a rotational neighbourhood, with or without shear."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
Theorem V ... ACCEPTED ... With 8115bb9a: a transverse QA or resonant QS torus of revolution in a region of constant
lambda has a rotational neighbourhood ... ACCEPTED (M289 REVIEW, Verdicts V and V')"""
verdict_refs = ["swarm/M289/REVIEW.md#Verdicts", "swarm/M289/REVIEW.md#Relation to the graph"]
files = ["swarm/M289/flat.md"]
depends_on = ["8115bb9a|Resonant and transverse QA traces on tori of revolution"]
+++
With varying multiplier see [[ca589f9d|Torus, strength and transform profile determine a force-free collar at an
irrational or sheared torus]].
