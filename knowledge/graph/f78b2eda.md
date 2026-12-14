+++
id = "f78b2eda"
title = "A fixed rotation continues across an isolated isodynamic torus"
kind = "lemma"
group = "Angular fillings"
tags = ["MHS", "QS", "pressure"]
status = "proved"
updated = "2026-12-13 18:46 by the graph merge of round 23 (Claude Opus 5.5)"
statement = """
On a smooth nonvanishing Euclidean scalar MHS collar foliated by nested compact connected regular magnetic tori of a
smooth first integral with leafwise constant pressure, let one joining torus have constant strength and both
punctured intervals be angular as in [[5a3f3149|Angular action, axial regularity and phase periods]]. If the
primitive generator on one side equals a fixed rotation of least period 2 pi, the primitive line in the transported
marking is the same on the other side, and the sign-matched generator equals that rotation across the join and
throughout the adjoining connected angular interval. B and the given tori are preserved. No transverse order, growth,
resonance or pressure-gradient condition is imposed. Zero inner pairing B.K on the join forces transverse order
one."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
ACCEPTED. The primitive line persists and the same rotation continues through one isolated isodynamic torus,
including infinite transverse order. ... No extra growth, shear, pairing or pressure-gradient hypothesis is needed.
(M186 REVIEW, Important; Verdicts table; graph text, extension of 19da6db2, 22ddbfcd and 776ed0e6, Proved,
ACCEPTED)"""
verdict_refs = [
  "swarm/M186/REVIEW.md#Important",
  "swarm/M186/REVIEW.md#Verdicts",
  "swarm/M186/REVIEW.md#Relation to the graph",
]
note = """
Infinite order: line persistence (L) by fixed modes, outer phase geometry and high modes; common-line continuation
(R) with the six-column slow factor of M186 section 5.1, replacing the degree-21 determinant. Corrections: use the
reduced six-column coefficient in the degree-37 identity; axial translation invariance does not force the
eight-column determinant to vanish (rejected as a general criterion; exact counterexample in the review). The
referee's three-point argument at alignment is CLAIM and not used. Use 22ddbfcd on the remaining angular interval."""
files = [
  "swarm/M186/result.md",
  "swarm/M186/review/modes.md",
  "swarm/M186/review/shell.md",
  "swarm/M181/review/line.md",
  "swarm/M181/review/return.md",
  "swarm/M181/review/shells.md",
]
depends_on = [
  "22ddbfcd|Propagation of a fixed rotation across an angular interval",
  "776ed0e6|Continuation through a regular zero of the pairing",
  "6102a54e|Magnetic-time analyticity in the interior",
  "5a3f3149|Angular action, axial regularity and phase periods",
]

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
ACCEPTED. Answer 19da6db2 yes. The same rotation continues through one regular isodynamic torus of finite transverse
order, for either pairing. Zero pairing forces order one. (M181 REVIEW, Important; Verdicts table, Theorems 1 and 2)"""
verdict_refs = ["swarm/M181/REVIEW.md#Important", "swarm/M181/REVIEW.md#Verdicts"]
covers = "a nonzero angular frequency of |B|^2 with finite transverse order on the join"
note = """
Common line by Taylor persistence and magnetic-time analyticity; Proposition A, Proposition B and the X155 return
identity at zero pairing."""
files = ["swarm/M181/proof.md", "swarm/M181/review/continuation.md", "swarm/M181/review/check.txt"]
depends_on = [
  "22ddbfcd|Propagation of a fixed rotation across an angular interval",
  "776ed0e6|Continuation through a regular zero of the pairing",
  "6102a54e|Magnetic-time analyticity in the interior",
  "5a3f3149|Angular action, axial regularity and phase periods",
]
+++
Answers [[19da6db2|Continuation across one isodynamic leaf]]. Consequence for fillings: [[347df7d1|Angular fillings
with isolated isodynamic tori are rotational]]. The infinite-order premise is realized by [[314b5ac2|Smooth flat
perturbations of an analytic isodynamic shell]]. Accumulating isodynamic tori: [[cb833b77|Rotation across
accumulating isodynamic tori]]. The theorem assumes an initial rotation and gives no continuation into a region
without QS.
