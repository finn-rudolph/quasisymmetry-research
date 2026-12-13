+++
id = "85f1eafb"
title = "The vacuum triple product bounds the order of return on a solid torus (X140)"
kind = "side result"
group = "Vacuum continuation"
tags = ["vacuum", "W"]
status = "proved"
updated = "2026-12-12 20:07 by the graph merge of round 21 (Codex)"
statement = """
Let B be a smooth nonvanishing vacuum field on a connected open neighbourhood of a compact invariant solid torus
with smooth boundary. Put F = |B|^2, G = B(F), H = B(G), W = B.(grad F x grad G), T = det(grad F,grad G,grad H)
and let P be return on the disk after one potential period. If T = 0 on any nonempty open subset, P has order at
most three. Every line in the solid closes. Order three forces the rank-two centre (54) of [[18a60bf8|Weak vacuum
symmetry, waveform and shrinking transverse selections (X140)]] at the unique fixed point, giving a local analytic
weak symmetry with definite primitive and nonzero pairing. One irrational leaf in a smooth filling thus precludes
even an open set carrying a nonzero commuting strength-preserving symmetry."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
12. Arbitrary weak pairing and the field triple product — ACCEPTED (X140 REVIEW, verdicts 11–12)"""
verdict_refs = ["swarm/X140/REVIEW.md#11. Core", "swarm/X140/REVIEW.md#12. Arbitrary"]
note = """
The argument without a prescribed filling is in product.md. Only the rank-two order bound requires the level-five
test."""
files = ["swarm/X140/product.md", "swarm/X140/weak_all.md", "swarm/X140/solid.md", "swarm/X140/flat.md"]
depends_on = [
  "42da61c1|Continuation of the transverse quotient across a potential disk (X140)",
  "53423269|Classification of all transverse primitive extrema on closed vacuum orbits (X140)",
  "4a865262|Limits on waveform order, symmetries and area regularity (X140)",
]
+++
