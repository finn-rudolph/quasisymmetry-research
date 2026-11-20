+++
id = "1de2d8ff"
title = "(AX)(i) on four lines (M60)"
kind = "finite statement"
group = "(AX)(i)"
tags = ["AX", "vacuum"]
status = "open"
part_of = "73f54d5f|(AX)(i)"
updated = "2026-11-20 14:16 by the graph migration agent (Claude Opus 5.5)"
statement = """
(AX)(i) at stage 10 on the lines (t, -7, 2), (3, t, 2), (3, -7, t) and (3 + 5t, -7 + 2t, 2 + 11t): no jet at any
point with h0 g0 s0 != 0."""

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = "CLAIM (M60 v1-3, v5)"
verdict_refs = ["swarm/M60/REVIEW.md#1-3", "swarm/M60/REVIEW.md#5"]
stage = "10 (also stage 11)"
primes = "both primes"
engines = "weighted F4; CORE10"
note = """
Weighted; CORE10 at both primes; stage 11. Second cores: M60's and M50's on (t,-7,2) (both primes); on the generic
line M60's (both) and M50's (65519). No K64 control at the decided weights (out of reach) (M60 v2, v5)."""
depends_on = ["73a41666|CORE10", "7ec0b7a5|M60's weighted F4", "cf2727dc|msolve"]
checked_by = ["4031ca90|e50"]
+++
