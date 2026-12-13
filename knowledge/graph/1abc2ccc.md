+++
id = "1abc2ccc"
title = "Fast curvature poles, uniformizer and positive resonances at P4"
kind = "lemma"
group = "Near-axis pressure"
tags = ["near-axis", "pressure", "MHS"]
status = "proved"
updated = "2026-12-13 09:03 by the graph merge of round 22 (Codex)"
statement = """
For an algebraic lower orbit of X28 Theorem B, particular beta, B_0=eta=1, I_0=0, nu != 0 through P4, put t=1/k,
x=-sigma, z=(tau-I_2)/nu, L=k'/(nu k^2). At a curvature pole with x,z bounded and L -> J/(2nu), J^2=-1, t is a
uniformizer in the generated lower field, s-s_0=2Jt+O(t^2). The speed resonances are 1,2 and spin resonances 2,3.
The first compatibility is M179 lemma §4."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = "13d. ACCEPTED, exact for the fast-pole resonances, arclength lemma and first compatibility (Q5 REVIEW, 13d)"
verdict_refs = ["rounds/R22/strategy/REVIEW.md#13d"]
files = [
  "rounds/R22/strategy/strategy.tex",
  "rounds/R22/strategy/review/rows.py",
  "rounds/R22/strategy/review/fast.py",
  "rounds/R22/strategy/review/fast.txt",
  "swarm/X87/other_poles.md",
]
depends_on = ["e6534b44|python-flint"]

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Chart, variations and integrality · ACCEPTED, exact ... First compatibility, table and controls · ACCEPTED, exact
(M179 REVIEW, 1–2)"""
verdict_refs = ["swarm/M179/REVIEW.md#Scope and verdicts"]
note = """
Signed recurrence at either speed sign. This concerns the generated field and need not hold on a further ramified
cover."""
files = [
  "swarm/M179/lemma.md",
  "swarm/M179/signed.py",
  "swarm/M179/variation.txt",
  "swarm/M179/topweight.txt",
  "swarm/M179/review/disk_check.py",
  "swarm/M179/review/disk_check.txt",
]
depends_on = [
  "a6ca8763|Level-6 near-axis rows with pressure: X87's direct exporter, agreeing with M23's engine lineage (X87)",
  "e6534b44|python-flint",
]
+++
