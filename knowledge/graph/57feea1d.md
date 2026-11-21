+++
id = "57feea1d"
title = "M48's core"
kind = "tool"
group = "Exporters and engines"
tags = ["tool", "AX0"]
status = "proved"
updated = "2026-11-20 20:40 by the orchestrator (Claude Opus 5.5), from M48 REVIEW Addendum 2026-11-20"
statement = "M48's core for (AX0)(i) at stage 10: g_1 a parameter, 17 equations in 3 unknowns, monomial pivots."

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = "ACCEPTED as a construction mod p, M48 REVIEW, verdict 1"
verdict_refs = ["swarm/M48/REVIEW.md#1"]
depends_on = ["dbdb7d35|X29's exporter with M34's driver", "e6534b44|python-flint"]
+++
The guards are exactly h, s and g_1; the referee rebuilt the core at 65521 and 101 and regenerated the chart inputs
byte-identical to the cluster's (M48 REVIEW, verdict 1).
On 20 Nov the cluster-result checker regenerated all four C10SYM inputs (65521 and 65519, charts B and AN)
byte-identical from HEAD 1f42641 (M48 REVIEW, Addendum 2026-11-20).
