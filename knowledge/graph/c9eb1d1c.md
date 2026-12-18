+++
id = "c9eb1d1c"
title = "Isolation of the two transverse force-free examples across foliations"
kind = "open question"
group = "One flux surface"
tags = ["MHS", "constr"]
status = "proved"
updated = "2026-12-18 by the graph merge of round 24 (Codex)"
statement = """
Can the exterior collar in each of [[a808ac75|Transverse QH in a filled force-free equilibrium at (1,2m) (X144)]]
and [[987793c5|Transverse force-free QH at (4,5m) passing shear compatibility (X144)]] be chosen so its selected
torus is the only invariant torus allowing angular QS, even under changes of foliation?"""

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = """
Both are **CLAIM** for another referee. (X144 REVIEW, verdicts 1–4,7, open question 3)"""
verdict_refs = ["swarm/X144/REVIEW.md#Important"]
files = ["swarm/X144/review/isolation.md"]
depends_on = [
  "a808ac75|Transverse QH in a filled force-free equilibrium at (1,2m) (X144)",
  "987793c5|Transverse force-free QH at (4,5m) passing shear compatibility (X144)",
]

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
17. X144 comparison ACCEPTED, earlier isolation proposal section 1, fresh check. For each of the two specified
transverse constructions a positive exterior collar can be chosen with exactly one invariant torus allowing angular
QS, even varying fillings and helicity. (M183 REVIEW, Rapid spin and the harmonic disk problem, item 17; graph text
17, proved, ACCEPTED)"""
verdict_refs = ["swarm/M183/REVIEW.md#Rapid spin and the harmonic disk problem"]
note = """
Answer yes. Use all sufficiently large positive m for the first; for the second fix the sufficiently small nonzero
phase parameter first and take sufficiently large odd m. The endpoint estimates use the actual solutions. No grade
for X144's separate family proposal."""
files = ["swarm/X144/review/isolation.md", "swarm/M183/review/circles.md"]
depends_on = [
  "a808ac75|Transverse QH in a filled force-free equilibrium at (1,2m) (X144)",
  "987793c5|Transverse force-free QH at (4,5m) passing shear compatibility (X144)",
]
+++
X144 REVIEW, open question 3. Answered yes in round 23. Complements [[78db043f|Isolation of the resonant vacuum leaf
even across labels (X141)]] and [[d4dd018b|Isolated transverse QA and QH pressure tori with arbitrary finite rank
(X148)]].
For spatial analyticity including the axis see [[2c218e3f|Analytic transverse force-free examples through the
axis]].
