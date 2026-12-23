+++
id = "c4d6fbbe"
title = "The two known non-Killing vacuum solutions of levels <= 4 are rigid"
kind = "lemma"
group = "(R4), (R5)"
tags = ["near-axis", "vacuum", "N"]
status = "proved"
updated = "2026-12-23 09:10 by the graph merge of round 25 (Claude Opus 5.5)"
statement = """
Let V in C^16 be the set of complexified states and constants of [[7f4c1a9f|Levels <= 4: a flow on 9 dimensions with
one conserved function (M126 Prop. 7.1)]] (W != 0, Q != 0) with X^k Xi_4 = 0 for all k >= 1. Near P* ([[42a45e8c|P*: a
real elliptic non-Killing stellarator-symmetric solution of levels <= 4 that fails level 5 (M132)]]), its Galois
conjugate and sign images, and near every point of the vacuum conic [[83053b3a|A real periodic vacuum third-order
solution with moving curvature, whose axis does not close]] and its sign images, V is the three-dimensional orbit of
the point under the flow of X, the frame rotation and the scaling. So neither solution deforms as a solution of levels
<= 4, at any constants."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
P* is rigid among all solutions of levels <= 4. ... ACCEPTED (exact). ... The vacuum conic is rigid among all
solutions of levels <= 4. ... ACCEPTED (exact). (M300 REVIEW, verdicts 0, 2)"""
verdict_refs = ["swarm/M300/REVIEW.md#Verdicts", "swarm/M300/REVIEW.md#Relation to the graph"]
note = """
Rank 13 of the prolongation Jacobian at degree-one primes of the coordinate fields. The referee's engine, written from
M126's rows without X64's export, gives tangent dimension 3 at the same points, with controls."""
files = [
  "swarm/M300/code/rigid_modp.py",
  "swarm/M300/rigid_modp.txt",
  "swarm/M300/code/conic_modp.py",
  "swarm/M300/conic_modp.txt",
  "swarm/M300/pstar_modp10.txt",
  "swarm/M300/review/check_primes.txt",
  "swarm/M300/review/jet126_pstar.txt",
  "swarm/M300/review/jet126_conic.txt",
]
depends_on = [
  "7f4c1a9f|Levels <= 4: a flow on 9 dimensions with one conserved function (M126 Prop. 7.1)",
  "64f35a61|M126's near-axis hierarchy, levels <= 4 (vacuum, strong-QS form)",
  "6ef55225|X64's export of M126's field X and of X^k Xi_4 (r4_exact.json, r4_mod.py)",
  "42a45e8c|P*: a real elliptic non-Killing stellarator-symmetric solution of levels <= 4 that fails level 5 (M132)",
  "83053b3a|A real periodic vacuum third-order solution with moving curvature, whose axis does not close",
]
+++
The Killing family has dimension 9 in these 16 unknowns. The tangent space at X64's Killing point is that of the
family, and a lane remark of an extra direction is rejected (M300 REVIEW, verdict 8). The search for further symmetric
periodic orbits found none and has no power (numerical, M300 REVIEW, verdict 5).
