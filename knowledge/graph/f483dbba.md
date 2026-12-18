+++
id = "f483dbba"
title = "Reversal and aspect bound for a constant Beltrami multiplier"
kind = "side result"
group = "One flux surface"
tags = ["MHS", "QS"]
status = "proved"
updated = "2026-12-18 by the graph merge of round 24 (Codex)"
statement = """
In [[0b4ac231|Physical azimuthal modes of transverse QS on a torus of revolution]] with nonzero constant lambda
throughout the enclosed solid, the toroidal field reverses inside and lambda^2 >= pi^2/(rho_max - rho_min)^2 +
3/(4 rho_max^2). If toroidal flux has the boundary toroidal sign, as it does with finite transform throughout the
regular interior, then rho_max/rho_min > sqrt(e) and pi |M/N| > sqrt(e-1) - arccos(1/sqrt(e))."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
C8. ACCEPTED. ... The nonzero constant Beltrami multiplier case of C7 requires toroidal field reversal in the
solid and (X170 REVIEW, C8)"""
verdict_refs = [
  "swarm/X170/REVIEW.md#C. One torus",
]
note = """
The reversal, eigenvalue and conditional aspect bounds use only the rotational mean with constant boundary
strength and nonzero constant boundary value of rho times the azimuthal component."""
files = [
  "swarm/X170/virial.md",
  "swarm/X170/geometry.py",
  "swarm/X170/geometry.txt",
]
depends_on = [
  "0b4ac231|Physical azimuthal modes of transverse QS on a torus of revolution",
]
+++
