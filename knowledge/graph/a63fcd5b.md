+++
id = "a63fcd5b"
title = "Trigonometric resonant orbits at nonzero shear"
kind = "side result"
group = "Shear and bending"
tags = ["MHS", "QS"]
status = "proved"
updated = "2026-12-23 09:15 by the graph merge of round 25 (Claude Opus 5.5)"
statement = """
In the analytic filling of [[2baabc0b|One angular torus with shear in a nonsymmetric analytic filling]] assume
resonant angular QS and nonzero shear. If each closed trajectory on the torus has finite Cartesian Fourier
spectrum in constant-speed time, all are circles, the current multiplier is strictly one-signed and on an open
family the first radial derivative of squared strength at fixed joint angles cannot be single-valued meromorphic
on the punctured complex time circle. Even without finiteness one current-free planar orbit at a critical
strength label excludes shear."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
C6. ACCEPTED. ... A single current-free planar line at a critical strength label already excludes shear for
analytic fields. (X170 REVIEW, C6)"""
verdict_refs = [
  "swarm/X170/REVIEW.md#C. One torus",
]
note = """
Individual degrees may vary. A nonplanar orbit is used only in the conditional metric-invariance argument. For
the smooth planar variant retain the proviso on straight subarcs."""
files = [
  "swarm/X170/resonant.md",
  "swarm/X170/embedding.md",
  "swarm/X170/orbits.md",
]
depends_on = [
  "07dbe8a0|Return and line averages on a rational magnetic torus",
]
+++
The statement that all lines are circles probably needs no shear for real-analytic fields: [[d1728e62|Trigonometric
lines on a resonant closed-line torus are circles]]. Without analyticity, for at most three harmonics, see
[[84536fd0|Resonant tori whose lines have few harmonics in line time are tori of revolution]].
