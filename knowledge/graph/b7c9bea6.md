+++
id = "b7c9bea6"
title = "At the non-rigid real jets v is not in Pi (M56)"
kind = "finite statement"
group = "Q2"
tags = ["AX", "real"]
status = "proved"
updated = "2026-11-22 14:46 by the referee of M70 (Claude Opus 5.5)"
statement = """
At the two real invariant stage-9 jets over (1, 6) with det S = 0, v is not in Pi, so stage 10 excludes them."""

[[evidence]]
level = "exact"
grade = "accepted in outline"
verdict = "accepted in outline, v2"
verdict_refs = ["swarm/M56/REVIEW.md#2"]
depends_on = ["773c608c|Transversal rigidity fails over R (M56)"]

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
the gap "ker S(y*) = Pi(y*) needs rank C(y*) = 26" is closed ... M56's result 2 ... is now ACCEPTED (exact,
computer-assisted, on M56's Q-model) (M70 REVIEW, verdict 1)"""
verdict_refs = ["swarm/M70/REVIEW.md#1", "swarm/M56/REVIEW.md#2"]
note = """
M56's certificate gives det C_{J,I} != 0 (26 columns of full rank) and v not in ker S at both jets (t8_vPi.py, rerun
by M56's referee); rank C <= 26 at every jet makes ker S = Pi there."""
files = ["swarm/M56/result.md", "swarm/M56/t8_vPi.py", "swarm/M70/rankC_cert.py", "swarm/M70/review/ref_rankC.txt"]
depends_on = ["773c608c|Transversal rigidity fails over R (M56)", "bcdabf6c|rank C <= 26 at every jet (M70)",
              "388e24d8|M40's engine", "e6534b44|python-flint"]
+++
