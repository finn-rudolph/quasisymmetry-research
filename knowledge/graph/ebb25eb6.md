+++
id = "ebb25eb6"
title = "Stationary complex slope with pressure: varying curvature with -sigma +- i/kappa^2 constant? (X85, X87)"
kind = "open question"
group = "Near-axis pressure"
tags = ["near-axis", "pressure", "MHS"]
status = "proved"
updated = "2026-12-13 09:03 by the graph merge of round 22 (Codex)"
statement = """
(X85 REVIEW, open question 2; X87 REVIEW_1, open question 2) In X28's near-axis hierarchy with pressure (particular
beta branch, B0 = eta = 1, kappa nu != 0), does a complex lower orbit with varying curvature exist on which -sigma +
i/kappa^2 or -sigma - i/kappa^2 is constant? On such an orbit the new-constant rank is 5 of 6 at level 5
([[f485e47f|Level 5 with pressure: new-constant matrix, orbit ranks, level 5 as constancy of rational functions
(X85)]]) and 6 of 7 at level 6 ([[384b89d8|Level 6 with pressure: new-constant matrix, orbit ranks, level 6 as
constancy of rational functions (X87)]]); if none exists, both rank statements hold for complex orbits too."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
8b. ACCEPTED, exact ... Every complex moving germ through level four on this branch with a stationary slope has
$c^2=-1$ and algebraic lower orbit, with bounded tilt, speed and spin at every curvature pole. ... No moving
stationary-slope germ reaches level six over $\\mathbb C$. (Q5 REVIEW, 8a–c)"""
verdict_refs = [
  "rounds/R22/strategy/REVIEW.md#8a",
  "rounds/R22/strategy/REVIEW.md#8b",
  "rounds/R22/strategy/REVIEW.md#8c",
]
note = """
Yes through P5. For J^2=-1 and stationary -sigma+J/k^2=c, take k^2=1+C exp(-2J nu l), C != 0, k != 0 and 459
nu^4-792 nu^2+8192=0 with S6 lines 1051–1078 profiles. The independent affine calculation in Q5 §8c handles full
speed without relying on the outline grade of [[aa7fb221|Pressure, level 6, complex profiles: no full-speed bounded
pole at tilt correction 0, +-1, or paired (X87)]]. Real varying curvature never has a stationary complex slope."""
files = [
  "rounds/R22/strategy/strategy.tex",
  "rounds/R22/strategy/isotropic.py",
  "rounds/R22/strategy/isotropic.txt",
  "rounds/R22/strategy/slope.py",
  "rounds/R22/strategy/slope.txt",
  "rounds/R22/strategy/review/rows.py",
  "rounds/R22/strategy/review/examples.py",
  "rounds/R22/strategy/review/examples.txt",
  "rounds/R22/strategy/review/faces.py",
  "rounds/R22/strategy/review/faces.txt",
  "rounds/R22/strategy/review/affine.py",
  "rounds/R22/strategy/review/affine.txt",
]
depends_on = [
  "7beb21a4|Pressure, level 6: no half-speed bounded pole on algebraic orbits; level 5 leaves residues -1, -1/2 (X87)",
  "e6534b44|python-flint",
  "da8923c5|sympy",
  "2a76debd|qslib.singular",
]
+++
The complex rank exception in [[f485e47f|Level 5 with pressure: new-constant matrix, orbit ranks, level 5 as
constancy of rational functions (X85)]] and [[384b89d8|Level 6 with pressure: new-constant matrix, orbit ranks, level
6 as constancy of rational functions (X87)]] is realized on a moving lower orbit. The example fails P6.
