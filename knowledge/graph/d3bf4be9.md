+++
id = "d3bf4be9"
title = "Fast P5 poles through degree eight"
kind = "lemma"
group = "Near-axis pressure"
tags = ["near-axis", "pressure", "MHS"]
status = "proved"
updated = "2026-12-13 09:03 by the graph merge of round 22 (Codex)"
statement = """
In [[1abc2ccc|Fast curvature poles, uniformizer and positive resonances at P4]], add P5. For complex profiles and
either sign, [t]L=0 and 2 x(0)^2+1=0. The eight normalized rows through degree seven agree with X87 after jet pivots
and before residual constraints. At seven the remaining profile equations solve for b_20,c_30,c_21-c_03,c_12 in
coordinates K=b_02-2b_20-pp/2. At eight one further equation fixes [t^2]L with pivot nu x(0)/4, retaining I_4. For
real profiles already at seven b_11=0, c_21=c_03 and z(0) is real. The complete substitutions in M179
review/through8.json characterize the finite test."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Information through seven · ACCEPTED with the corrections below ... Order eight · ACCEPTED, exact replacement for
the modular CLAIM ... Real profiles · ACCEPTED, additional exact corollary (M179 REVIEW, 2–5)"""
verdict_refs = ["swarm/M179/REVIEW.md#Scope and verdicts"]
note = """
Use unscaled equations of verdict 3, with C_43[6]=nu L_1/2 and raw C_42[7]=O. The degree-seven elimination stores aO
on F_3=0. At degree eight C_42[8] includes -J x(0) I_4/(10 nu). A finite jet need not extend."""
files = [
  "swarm/M179/review/through8.json",
  "swarm/M179/exact_all.txt",
  "swarm/X87/fast_pole.py",
  "rounds/R22/strategy/review/rows.py",
  "swarm/M179/review/replay.py",
  "swarm/M179/review/replay.txt",
  "swarm/M179/review/disk_check.py",
  "swarm/M179/review/disk_check.txt",
  "swarm/M179/review/eliminate.py",
  "swarm/M179/review/eliminate.txt",
]
depends_on = [
  "1abc2ccc|Fast curvature poles, uniformizer and positive resonances at P4",
  "e6534b44|python-flint",
]
+++
