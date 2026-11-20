+++
id = "1bc2b0bf"
title = "M41's census engines"
kind = "tool"
group = "Exporters and engines"
tags = ["tool", "AX", "census"]
status = "partial"
updated = "2026-11-20 14:16 by the graph migration agent (Claude Opus 5.5)"
statement = """
M41's census engine (`swarm/M41/census.py`) and line eliminations (`swarm/M41/line_elim.py`,
`swarm/M41/even_line.py`) on M31's exports."""

[[evidence]]
level = "exact"
grade = "none"
verdict = "What a census point tests: Correct (M41 REVIEW, verdict 1)"
verdict_refs = ["swarm/M41/REVIEW.md#1"]
covers = "census.py"
note = "The referee's word is \"Correct\" (no grade of the four)."
depends_on = ["8da8c3b8|qexp", "cf2727dc|msolve", "e6534b44|python-flint"]
+++
M41 REVIEW, Errors 1: a python-flint 0.9 TypeError in `line_elim.py` / `even_line.py` threatened CEN3 (a crash, not a
wrong answer); fixed (`rounds/R8/RESULTS.md` Sec. 5).
