+++
id = "de2cb6c8"
title = "J.B = 0 excludes nested pressure tori around a regular closed axis (X72 Section 8)"
kind = "side result"
group = "Degenerate branches"
tags = ["MHS"]
status = "proved"
updated = "2026-12-02 20:30 by the graph merge of round 14's close (Claude Opus 5.5)"
statement = """
There is no MHS equilibrium with J.B = 0 identically and nested regular pressure tori collapsing to a closed curve
with B != 0. No QS hypothesis."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
Section 8, J.B = 0. An MHS equilibrium with J.B = 0 identically, nested regular pressure tori collapsing to a closed
curve with B != 0: impossible. ACCEPTED. J = (B x grad p)/H, div J = 0 and J.grad p = 0 give Z.grad p = 0, and the
same flow argument applies. No QS hypothesis (X72 REVIEW, verdict 6)"""
verdict_refs = ["swarm/X72/REVIEW.md#6"]
note = """
C2 (proof_axis_rigidity.md, Appendix) claimed the QS version, unrefereed; X72's argument is different and
stronger."""
files = ["swarm/X72/lane/result.md (Section 8)"]
+++
Closes the regular-axis case of "zero parallel current" in [[06d4c149|Q9. Cases outside every theorem]]; open: a
null axis (B = 0 on the axis) and constant p.
