+++
id = "6ba22aae"
title = "(AX_p) fails at stage 9"
kind = "finite statement"
group = "(AX_p)"
tags = ["AX", "pressure"]
status = "open"
updated = "2026-11-26 14:42 by the referee of M100 (Claude Opus 5.5)"
statement = """
(AX_p) at stage 9 is not enough: (ii-b) fails at 16 isolated p0 on M35's p0-line through (1, 6, 1/2, -1/3), and
chart B of (ii-a) fails at almost every point of the h^-line (g0, c0, p0) = (6, 1/6, 1/2)."""

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = "Stage 9 is not enough: (ii-b) mod 65521 (M35 v7); chart B at 100 of 101 F_q-points, census (M47 v7)"
verdict_refs = ["swarm/M35/REVIEW.md#7", "swarm/M47/REVIEW.md#7"]
stage = "9"
depends_on = ["ac5295d1|pcross", "cf2727dc|msolve"]
+++
Both cases are what the expected-dimension count predicts ([[028c727c|(AX_p) expected-dimension count, even sector
(M100)]]; heuristic): chart B at stage 9 has failures over every parameter point, and (ii-b) at stage 9, once the
stage-5 row -(16 h^ + g0) s1/8 forces s1 = 0, fails on a hypersurface, which a line meets in finitely many points.
