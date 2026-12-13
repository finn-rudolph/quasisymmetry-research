+++
id = "d9be3f7b"
title = "Confinement, cusps and the binormal test for vacuum pair orbits (X140)"
kind = "side result"
group = "Vacuum continuation"
tags = ["vacuum", "N", "near-axis"]
status = "proved"
updated = "2026-12-12 20:05 by the graph merge of round 21 (Codex)"
statement = """
Let B be a smooth real vacuum field and u a C^1 field near a closed embedded magnetic orbit, with div u = 0, [B,u]
= 0, B.u = 1 and u parallel to B on the orbit. Write dPsi = (B x u)^flat, F = |B|^2 and G = B(F). For nonazimuthal
B some compact tube contains no other complete magnetic trajectory confined to it, and the forward trapped set has
zero volume. A nonrotational pair with rank-one primitive Hessian requires the analytic transverse cusp ±X^2 + Y^3
up to a constant. With dG = 0 on a noncircular orbit the binormal second derivative of G has strict common sign, W
= B.(grad F x grad G) vanishes simply, and no axis isometry reverses arclength."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
10. Other normalized pairs — ACCEPTED with the same correction (X140 REVIEW, verdict 10)"""
verdict_refs = ["swarm/X140/REVIEW.md#10. Other", "swarm/X140/REVIEW.md#Errors 1"]
note = """
Use G = -2F Psi_Y in (18) and rates.md, and 2(c-b) X^2 Y^2 for the mixed quartic term of Psi. This is a renaming
of the free coefficient, preserving (29)–(32) and the sign test. See Errors 1 and review/normal.py. Trapping uses
circle.md §§2–3 independently of the additional sign removal and of the rate bound."""
files = [
  "swarm/X140/circle.md",
  "swarm/X140/sign.md",
  "swarm/X140/zero_shear.md",
  "swarm/X140/uniqueness.md",
  "swarm/X140/checks.md",
  "swarm/X140/infinite_pole.py",
  "swarm/X140/no_sign.py",
  "swarm/X140/zero_shear.py",
  "swarm/X140/high_time.py",
]
depends_on = [
  "53423269|Classification of all transverse primitive extrema on closed vacuum orbits (X140)",
  "da8923c5|sympy",
  "e6534b44|python-flint",
]
+++
