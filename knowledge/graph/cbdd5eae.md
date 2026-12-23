+++
id = "cbdd5eae"
title = "The three added P5 rows as one fourth-order equation when the cubic pairs are free"
kind = "lemma"
group = "Pressure disk"
tags = ["near-axis", "pressure", "MHS"]
status = "proved"
updated = "2026-12-23 09:02 by the graph merge of round 25 (Claude Opus 5.5)"
statement = """
In [[b29712d1|Real toroidal-flux disk, transport and ten necessary pressure rows]] on a gauged plateau with n != 0,
zero transform jets, profiles constant along the axis and data that satisfy P4, let C, R and Q be C_43, C_42 and Q_4
with only the two cubic pairs omitted. Rotating cubic pairs that satisfy C_43 = C_42 = Q_4 = 0 exist exactly if DC =
nR, (D^2+n^2)(D^2+9n^2)C = 0 and Q = -p(3+D^2/n^2)C + (5D+D^3/n^2)C. The pairs are then unique. On an interval where a
frequency is forbidden by the denominator of the rational iota - N, its projection of C must vanish too."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Companion to `b29712d1`, ACCEPTED, exact. ... The P5 extension by rotating cubic pairs is equivalent to [the three
stated equations]. (M276 REVIEW, Relation to the graph)"""
verdict_refs = ["swarm/M276/REVIEW.md#Verdicts", "swarm/M276/REVIEW.md#Relation to the graph and proposed text"]
note = """
The referee exported the rows a second time from the frozen statement of the pressure rows and matched all six
polynomials on free jets. The new constant profiles enter C_43, C_42 with affine coefficients in the first metric. Q_4
needs nY and xY - np/K as two further functions."""
files = [
  "swarm/M276/result.md",
  "swarm/M276/q2form.py",
  "swarm/M276/q2form.txt",
  "swarm/M276/p5profiles.py",
  "swarm/M276/p5profiles.txt",
  "swarm/M276/review/disk.txt",
]
depends_on = ["b29712d1|Real toroidal-flux disk, transport and ten necessary pressure rows"]
+++
The raw oscillating parts of the rows are not first integrals of P4 data (M276 REVIEW, Errors 1).
