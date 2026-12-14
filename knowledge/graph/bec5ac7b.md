+++
id = "bec5ac7b"
title = "Closed embedded P4 axes with an active early pair"
kind = "side result"
group = "Pressure disk"
tags = ["near-axis", "pressure", "MHS"]
status = "proved"
part_of = "41f4b452|First transport at P4 and closure of zero-pressure quadratic data"
updated = "2026-12-13 18:43 by the graph merge of round 23 (Claude Opus 5.5)"
statement = """
In [[b29712d1|Real toroidal-flux disk, transport and ten necessary pressure rows]], for every sufficiently large
integer m there are real analytic closed embedded nonplanar axes of m intrinsic repeats solving P4 with active second
pair, zero first pair and all pressure derivatives zero, at w = m/2. Separately there are such axes with active
first pair, zero second pair and nonzero pressure slope, at w = m."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
For every sufficiently large integer m there exist real analytic P4 data on closed embedded nonplanar axes of m
intrinsic cells, with active second pair and all pressure derivatives zero, or active first pair and nonzero
pressure slope, in separate families. ACCEPTED (X165 REVIEW_1, Verdicts table, row 9; graph text item 4)"""
verdict_refs = ["swarm/X165/REVIEW_1.md#Verdicts", "swarm/X165/REVIEW_1.md#Relation to the graph"]
note = """
Level exact through b29712d1. No explicit threshold or prescribed n or w independent of m. Embeddedness by chord
length and a monotone projection at a returning helix frame. Resolves the closure part of 41f4b452. The small-repeat
numerical hints of the lane are CLAIM and stay out of the graph."""
files = ["swarm/X165/helix.md", "swarm/X165/helix.txt", "swarm/X165/review/curves.txt"]
depends_on = ["b29712d1|Real toroidal-flux disk, transport and ten necessary pressure rows"]
+++
The earlier zero-slope P4 example of [[4211353a|P5 with zero pressure slope leaves four nonclosing geometries]] was
local, and [[e9ddaa30|With pressure, closed non-planar axes pass third order (M23 Theorem 6, X31)]] concerns
different transport data. No vacuum answer to [[4b1dee36|Q8. Near-axis closed non-planar curves at third order]].
Closure at P5 stays open: [[b99627ae|Can any moving real P5 axis close at nonzero pressure slope?]].
