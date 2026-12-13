+++
id = "d75bea5b"
title = "Planar vacuum pair orbits and the number of germs at a prescribed axis (X140)"
kind = "side result"
group = "Vacuum continuation"
tags = ["vacuum", "N", "near-axis"]
status = "proved"
updated = "2026-12-12 20:05 by the graph merge of round 21 (Codex)"
statement = """
Let B be a smooth real vacuum field and u a C^1 field near a closed embedded magnetic orbit, with div u = 0, [B,u]
= 0, B.u = 1 and u parallel to B on the orbit. Write dPsi = (B x u)^flat, F = |B|^2 and G = B(F). Every planar
orbit is circular and the pair rotational. On a circle either u = partial_phi/c for circulation 2 pi c, or B = c
grad(phi) with u = partial_phi/c + L(R) partial_z, L(R_0) = 0, without a sign restriction. A prescribed oriented
noncircular axis at unit strength admits at most 32 pair germs, at most 11 for constant curvature. Along it dG = h
dF with h constant. At h = 0 there is at most one germ. At h != 0 there are at most 30 rates, ten for constant
curvature, at most one germ per rate except at most two at a single exceptional rate for varying curvature."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
10. Other normalized pairs — ACCEPTED with the same correction (X140 REVIEW, verdict 10)"""
verdict_refs = ["swarm/X140/REVIEW.md#10. Other", "swarm/X140/REVIEW.md#Errors 1"]
note = """
Use G = -2F Psi_Y in (18) and rates.md, and 2(c-b) X^2 Y^2 for the mixed quartic term of Psi. This is a renaming
of the free coefficient, preserving (29)–(32) and the sign test. See Errors 1 and review/normal.py. The bound is
independent of the mixed exclusion. See uniqueness.md §§1–4 and rates.md (88)–(92)."""
files = [
  "swarm/X140/circle.md",
  "swarm/X140/extremum.md",
  "swarm/X140/axis_moments.md",
  "swarm/X140/uniqueness.md",
  "swarm/X140/rates.md",
  "swarm/X140/rates.py",
  "swarm/X140/rates.txt",
]
depends_on = [
  "4a452c08|A vacuum orbit with G = g(F) and zero rate (X140)",
  "f27f23fa|Closed QS vacuum axes with W not identically 0 and h_F != 0 are Killing circles with h_F > 0",
  "568b700f|No closed QS vacuum axis with W != 0 and h_F = 0",
  "da8923c5|sympy",
]
+++
