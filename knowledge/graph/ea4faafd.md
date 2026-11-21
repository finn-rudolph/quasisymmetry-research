+++
id = "ea4faafd"
title = "(AX0)(i)"
kind = "finite statement"
group = "(AX0)(i)"
tags = ["AX", "AX0", "vacuum"]
status = "open"
part_of = "67940337|(AX0)"
updated = "2026-11-20 20:40 by the orchestrator (Claude Opus 5.5), from M48 REVIEW Addendum 2026-11-20"
statement = "(AX0)(i) at stage 10 (simple zero; parameters (h, s, g_1)): no jet with s != 0."
missing = """chart Q != 0 (AN) for all (h, s, g_1) with h s g_1 != 0: no answer at 65521 (M48/C10SYM: 84000 s \
  cap, F4 degree 21, 46 GB; the brief's one symbolic job, not resubmitted; 65519 not run); needs a new \
  formulation. Over Q."""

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
C10SYM chart AN at 65521 gave no answer (M48 REVIEW, Addendum 2026-11-20, A1); attempts: `knowledge/attempts.md`,
(AX0)(i).
