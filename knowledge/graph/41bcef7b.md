+++
id = "41bcef7b"
title = "Resonance and ambient rank in an analytic angular filling"
kind = "lemma"
group = "Angular fillings"
tags = ["MHS", "QS"]
status = "proved"
updated = "2026-12-18 by the graph merge of round 24 (Codex)"
statement = """
In the angular filling of [[5a3f3149|Angular action, axial regularity and phase periods]] with B real analytic
through the axis let F = |B|^2 and G = B.grad F. An open resonant interval, resonance on every torus, G
identically zero and dF wedge dG identically zero are equivalent. Here the differentials are ambient. Each
implies B = c grad(phi) about a fixed line, c != 0, a circular core, J = 0 and dp = 0."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
ACCEPTED. Without assuming a circle, an open resonant interval, $G\\equiv0$, resonance everywhere and $dF\\wedge
dG\\equiv0$ are equivalent. (M189 REVIEW, Theorem B)"""
verdict_refs = [
  "swarm/M189/REVIEW.md#Verdicts",
]
files = [
  "swarm/M189/proof.md",
  "swarm/M189/REVIEW.md",
]
depends_on = [
  "5a3f3149|Angular action, axial regularity and phase periods",
  "b018fce0|A whole resonant angular interval is azimuthal",
]
+++
