+++
id = "2bc5eeb3"
title = "No first-harmonic Boozer embedding on a sheared analytic collar"
kind = "side result"
group = "Shear and bending"
tags = ["MHS", "QS"]
status = "proved"
updated = "2026-12-18 by the graph merge of round 24 (Codex)"
statement = """
In a nonrotational real-analytic filling with nonconstant pressure even a first-harmonic cutoff of the embedding
in one fixed primitive joint Boozer direction is impossible throughout a sheared collar. No QS hypothesis is
needed."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
C12. ACCEPTED. ... In the nonrotational analytic filling with nonconstant pressure even a first-harmonic cutoff
in one fixed primitive direction on a sheared collar is impossible. (X170 REVIEW, C12, embedding Theorem 2)"""
verdict_refs = [
  "swarm/X170/REVIEW.md#C. One torus",
]
note = """
Level exact through exclusion of angular shells. An isodynamic interval instead continues by analyticity with
nonconstant pressure, contradicting the core test."""
files = [
  "swarm/X170/embedding.md",
]
depends_on = [
  "da88e81d|Real-analytic fillings with an angular shell are rotational",
  "df0ad718|No shrinking isodynamic sequence at a magnetic axis",
]
+++
