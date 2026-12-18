+++
id = "bc9ba7a0"
title = "Angular subsolid and individual tori in a larger analytic domain"
kind = "side result"
group = "One flux surface"
tags = ["MHS", "QS"]
status = "proved"
updated = "2026-12-18 by the graph merge of round 24 (Codex)"
statement = """
If a connected nonvanishing analytic equilibrium contains a subsolid with the full angular filling of
[[9bf982ee|Angular QS on a filled solid forces one rotation of the field and the given tori]], one unit rotation
field commutes with B throughout the domain. It preserves every smooth compact embedded angular QS torus with
constant pressure there, including outside the subsolid, with arbitrary helicities."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
ACCEPTED. ... No assertion of invariance of a cut domain or of all its arbitrary invariant tori. (M189 REVIEW,
Corollary E)"""
verdict_refs = [
  "swarm/M189/REVIEW.md#Verdicts",
]
note = """
Level exact through circularity. The azimuthal field extends separately. A shell alone does not supply the
subsolid."""
files = [
  "swarm/M189/proof.md",
  "swarm/M189/REVIEW.md",
]
depends_on = [
  "9bf982ee|Angular QS on a filled solid forces one rotation of the field and the given tori",
  "41bcef7b|Resonance and ambient rank in an analytic angular filling",
  "a6b9ce39|A single angular torus in an analytic rotational field",
]
+++
