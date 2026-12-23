+++
id = "65dbcec9"
title = "Few magnetic-time harmonics and one angular torus force rotation"
kind = "lemma"
group = "One flux surface"
tags = ["MHS", "QS", "sym"]
status = "proved"
updated = "2026-12-23 09:13 by the graph merge of round 25 (Claude Opus 5.5)"
statement = """
In a real-analytic filling let one regular torus be angular QS. If on an open set all trajectories are periodic in
magnetic time with at most two positive Cartesian harmonics, then B commutes with a rotation: it is c grad(phi) at
resonance and an explicit axisymmetric oscillator with |iota| = 2 in the transverse case. If they have finitely many
harmonics and are planar or have sum-free support, then B = c grad(phi). If p + |B|^2/2 is a quadratic polynomial on
an open set, B commutes with a rotation."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
Finite trajectory spectra. (Theorems B, C, the finite §4 lemma, the quadratic-Q corollary.) ... ACCEPTED (F2–F4).
(X314 REVIEW, Relation to the graph, item 6)"""
verdict_refs = ["swarm/X314/REVIEW.md#Relation to the graph", "swarm/X314/REVIEW.md#Finite spectra"]
files = ["swarm/X314/finite.md", "swarm/X314/two.md"]
+++
Nearest facts: [[a63fcd5b|Trigonometric resonant orbits at nonzero shear]] (closed orbits at shear), [[71828523|Finite
embedding in uniform magnetic time precludes shear]] and [[84536fd0|Resonant tori whose lines have few harmonics in
line time are tori of revolution]].
