+++
id = "fed719ab"
title = "Single-torus rank test with a varying normal map"
kind = "open question"
group = "Explicit equilibria"
tags = ["vacuum", "constr"]
status = "partial"
updated = "2026-12-13 18:50 by the graph merge of round 23 (Claude Opus 5.5)"
statement = """
Replace N(z^d) by N(h(z)) in [[c88d7cfc|Single-torus classification of annular López vacuum fields and covers
(X145)]]. With rational h,g holomorphic on the annulus does the rank condition still force an ordinary azimuthal
field? For general holomorphic data and a time-dependent leading quadratic coefficient can a nonconstant
translated profile occur on one label circle?"""

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = """
My [proposed proof](review/rational.md) is **CLAIM**. (X145 REVIEW, verdicts 7–9, open question 1)"""
verdict_refs = ["swarm/X145/REVIEW.md#Open questions"]
covers = "The rational h,g case only."
note = """
The global moving pole argument needs a fresh check."""
files = ["swarm/X145/review/rational.md"]

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
7. Single-torus comparison ACCEPTED, X145 proposal 7-84, fresh proof check. For rational h,g holomorphic on a
circular annulus, a global nonzero simple root N(h(z)).X = g(z) near just one smooth compact connected embedded
invariant torus of B = grad arg z, and d_S|B|^2 wedge d_S(B.grad|B|^2) = 0, the field is azimuthal up to sign and
rigid motion. (M183 REVIEW, Verdict 7; graph text 7)"""
verdict_refs = ["swarm/M183/REVIEW.md#7", "swarm/M183/REVIEW.md#Relation to the graph"]
covers = "The rational h,g case: answer yes, the field is azimuthal."
note = """
Nonconstant h must be a sphere rotation of cz, c != 0, and g = N(h).X_* for a real point; no injectivity of h is
assumed. The X145 referee's moving-pole proof is now checked. The general holomorphic part stays open."""
files = ["swarm/X145/review/rational.md", "swarm/M183/review/rational.md"]
depends_on = ["c88d7cfc|Single-torus classification of annular López vacuum fields and covers (X145)"]
+++
X145 REVIEW open questions 1–2. Two-torus results in a related class: [[2229f7c4|Two angular tori in the
single-chart harmonic-morphism vacuum]].
