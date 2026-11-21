+++
id = "f54f8dbc"
title = "X37's chart B"
kind = "tool"
group = "Exporters and engines"
tags = ["tool", "AX"]
status = "proved"
updated = "2026-11-21 10:10 by the referee of M62 (Claude Opus 5.5)"
statement = """
X37's chart-B construction (`swarm/X37/generate.py`): the reduction of M31's export to chart B (r2 = 0, y2 != 0) of
(AX)(ii-a)."""

[[evidence]]
level = "exact"
grade = "none"
verdict = """
Trust base, as for M31's certificates: qexp, the M25/M27 line system, and the reduction code (read) (X37 REVIEW,
verdict 2); 'M31's qexp and X37's chart-B construction, as read by X37's referee' (M53 REVIEW, verdict 2);
formulation read (X37 REVIEW, verdict 1)"""
verdict_refs = ["swarm/X37/REVIEW.md#2", "swarm/X37/REVIEW.md#1", "swarm/M53/REVIEW.md#2"]
note = """
No referee grade of its own: read by X37's referee as part of the ACCEPTED h0 = 0 certificate.
Exporter link: the export it reads equals e50's exactly (M62 REVIEW, verdict 4)."""
depends_on = ["8da8c3b8|qexp", "e6534b44|python-flint"]
checked_by = ["4031ca90|e50"]
+++
