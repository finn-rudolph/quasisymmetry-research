+++
id = "ea4faafd"
title = "(AX0)(i)"
kind = "finite statement"
group = "(AX0)(i)"
tags = ["AX", "AX0", "vacuum"]
status = "open"
part_of = "67940337|(AX0)"
updated = "2026-11-20 14:16 by the graph migration agent (Claude Opus 5.5)"
statement = "(AX0)(i) at stage 10 (simple zero; parameters (h, s, g_1)): no jet with s != 0."
missing = "chart Q != 0 at 65521, then 65519 (M48/C10SYM); over Q."

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = "ACCEPTED, relative to X29's exporter; referee_round3 M34"
verdict_refs = ["swarm/ORCH/referee_round3.md#M34"]
covers = "the slice (1, 1, 3) at stage 9, exact over Q"
depends_on = ["dbdb7d35|X29's exporter with M34's driver", "e6534b44|python-flint", "8940ea6a|Singular"]

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = "CLAIM (M48 v8)"
verdict_refs = ["swarm/M48/REVIEW.md#8"]
covers = "census p = 101-113 (27,924 points): no (h, s) in (F_p^*)^2 with a stage-10 jet"
stage = "10"
engines = "M48's core"
depends_on = ["57feea1d|M48's core", "cf2727dc|msolve"]
+++
