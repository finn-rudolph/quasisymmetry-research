+++
id = "b8cd0d0d"
title = "Zero primitive Hessian at six derivatives"
kind = "lemma"
group = "Finite differentiability"
tags = ["MHS", "QS", "regularity"]
status = "proved"
updated = "2026-12-13 18:45 by the graph merge of round 23 (Claude Opus 5.5)"
statement = """
In a filling at r = 6 as in [[606ceaad|Angular rigidity at finite differentiability (C^520 globally, C^64 near the
axis)]], if the transverse Hessian of the canonical primitive Psi vanishes on the axis, the axis is a circle and the
primitive translation K equals its oriented unit rotation on a neighborhood of the axis and throughout the adjoining
connected component of A = B.K != 0. This includes zero relative phase speed, constant pressure, arbitrary later
vanishing of Psi and no prescribed current profile on resonant tori."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
With the full angular filling below, C^6 suffices at zero transverse Hessian for a circle and actual local equality
K=R, continuing through the adjoining component of A != 0. ... Rank zero, r=6. Selection gives a rotational shell by
contradiction, hence K=R on a neighborhood and throughout the adjoining connected A != 0 interval, including its
zero-speed leaves. ACCEPTED (X168 REVIEW, Important; Main proof table, rows 1-5; graph text item 1, ACCEPTED,
proved)"""
verdict_refs = ["swarm/X168/REVIEW.md#Important", "swarm/X168/REVIEW.md#Main proof and consequences"]
note = """
Period identities and a limiting pressure equation control the low jets; the transverse trace corrected at orders
five and four leaves the cubic harmonic with the squared shear gain; the two signs separate in the period integral;
a short curve on DH = 0 must reach d = 0 with Hessian of rank two. Corrections: six.md counts four extra slots, not
three; the critical-orbit comparabilities are conditional estimates in a contradiction argument. Replaces the
degree-10,000 frequency calculation of X154 at finite order. No assertion about smooth roots at finite
regularity."""
files = [
  "swarm/X168/endpoint/theorem.md",
  "swarm/X168/endpoint/kernel.md",
  "swarm/X168/endpoint/orbits.md",
  "swarm/X168/endpoint/gradient.md",
  "swarm/X168/review/audit.md",
  "swarm/X168/review/pressure.txt",
]
depends_on = [
  "fa7660ff|Zero primitive Hessian gives two mean-subtracted moments",
  "68049543|Rigidity of the two current-dependent moment equations",
  "d670831d|Angular data at low differentiability",
  "a6f16861|Magnetic time for C^1 equilibria",
  "bdd533f4|Finite-order propagation of a fixed rotation",
  "b018fce0|A whole resonant angular interval is azimuthal",
  "a2d18233|Smooth multiplier for the angular defect and averaged current profiles",
]

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
(O3)-(O8) in the ranges used, and the three-degree differential (A1) with remainder two orders lower. At r=28,
m=16, after selection and the orbit estimates a single spatial point suffices for the stationary contradiction, even
for tiny shear. ACCEPTED ... r=8, m=5 ... r=7, m=4 ... Both include circularity. ACCEPTED (X168 REVIEW, Separate
proofs and limitations; graph text item 3)"""
verdict_refs = ["swarm/X168/REVIEW.md#Separate proofs and limitations"]
covers = "the local conclusion at r = 28, 16 or 12 given the circle, and at r = 9, 8 or 7 including circularity"
note = """
Alternative proofs in the same rank-zero filling: a one-point stationary contradiction at 28, two degrees with one
sign and a critical curve at 16, signed multipliers at 12 (9 by the material count), then 8 and 7. The four-column
quadratic solve and the all-sign annihilator run out of dimensions; the endpoint ledger does not give C^5 (method
limitations, no necessity of six)."""
files = [
  "swarm/X168/orbit.md",
  "swarm/X168/amplitude.md",
  "swarm/X168/rotation.md",
  "swarm/X168/short.md",
  "swarm/X168/six.md",
  "swarm/X168/nine.md",
  "swarm/X168/five.md",
  "swarm/X168/four.md",
  "swarm/X168/review/variants.md",
]
depends_on = [
  "fa7660ff|Zero primitive Hessian gives two mean-subtracted moments",
  "68049543|Rigidity of the two current-dependent moment equations",
  "d670831d|Angular data at low differentiability",
  "a6f16861|Magnetic time for C^1 equilibria",
]
+++
Finite version of the circle part of [[fbde3d73|Zero primitive Hessian forces a circle and a round quartic]] and of
the rank-zero local part of [[809fb40f|A circular axis forces smooth rotation in every Hessian rank]].
