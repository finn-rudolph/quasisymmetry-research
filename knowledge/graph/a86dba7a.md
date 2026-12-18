+++
id = "a86dba7a"
title = "Crossings and waveform indices for asymmetric pressure pairs"
kind = "side result"
group = "Two flux surfaces"
tags = ["MHS", "QS", "pressure"]
status = "proved"
updated = "2026-12-18 by the graph merge of round 24 (Codex)"
statement = """
In an asymmetric sequence as in [[6d354fd3|Common helicity and exceptional pairs near the rotating pressure
cylinder]] pass to an inner line D_p with p in P(1) and xi -> R. For R > 0 including 1 some q != p must lie in
P(R). For QA outside with P(1) = {p}, p+1 divides q+1. For R = 0 only D_1 remains. Write (-a,b), b > 0 for the
generator of the actual outer waveform subgroup in section and time indices, retaining extra periods. With h_p =
max_{1<=i<=3}|i-p|, d = |bp-a| satisfies 1 <= d <= 4h_p-1. Missing D_p in the inner waveform requires 2D_p and R
> 0 with p in P(R). Any positive power size bound in C^20 leaves only finitely many generators."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = "R6 · ACCEPTED. ... Thus any positive power size leaves finitely many generators. (X169 REVIEW, R5–R6)"
verdict_refs = [
  "swarm/X169/REVIEW.md#Pressure near the rotating cylinder",
]
note = """
Level exact through the pair test. If d does not divide p+1, the limiting radii are distinct and positive, and
another q with d not dividing q-p crosses at both. With P(1) = {p}, d divides p+1 and at R > 0 either d = 1 or d
= 2 with indices 1 and 3."""
files = [
  "swarm/X169/inner.md",
  "swarm/X169/tiny.md",
  "swarm/X169/lattice.md",
]
depends_on = [
  "6d354fd3|Common helicity and exceptional pairs near the rotating pressure cylinder",
  "01cd1a04|Two pressure levels at square-root size and a shrinking single level",
]
+++
