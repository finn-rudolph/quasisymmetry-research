+++
id = "d63ddb2c"
title = "Harmonic disk maps with constant modulus on two circles"
kind = "open question"
group = "Two flux surfaces"
tags = ["constr", "QS"]
status = "proved"
updated = "2026-12-18 by the graph merge of round 24 (Codex)"
statement = """
Is there a nonmonomial harmonic map P + conj(N), N(0) = 0, smooth on the closed unit disk, with constant nonzero
modulus on the unit circle and on one concentric circle of radius 0 < r < 1, P'(0) != 0 and the harmonic locking
needed in [[549111d3|First-order restrictions on two rapid-spin circles]]?"""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
D1 · ACCEPTED ... They have $w=0$ and admit formal translated profiles with all other positive frequencies zero.
They fail the force-free spacing condition. (X169 REVIEW, D1)"""
verdict_refs = [
  "swarm/X169/REVIEW.md#Force-free rapid spin",
]
note = """
Yes for the stated modulus and harmonic locking alone. For every r there are analytic nonmonomials near a
constant with P′(0) != 0. Locking imposes no extra test when the other positive harmonics vanish."""
files = [
  "swarm/X169/disk.md",
]
depends_on = [
  "94fc7088|Modulus, winding and spacing on two harmonic disk circles",
]
+++
M183 REVIEW, question 2. Winding zero works for the bare conditions only. See [[94fc7088|Modulus, winding and
spacing on two harmonic disk circles]] for the additional restrictions.
