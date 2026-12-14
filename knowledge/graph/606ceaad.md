+++
id = "606ceaad"
title = "Angular rigidity at finite differentiability (C^520 globally, C^64 near the axis)"
kind = "side result"
group = "Finite differentiability"
tags = ["MHS", "QS", "pressure", "regularity"]
status = "proved"
updated = "2026-12-13 19:10 by the record's referee of round 23 (Claude Opus 5.5)"
statement = """
Let r >= 1 be an integer. A filling at r is a real nonvanishing C^r field B on a Euclidean solid torus with div B = 0
and (curl B) x B = grad p pointwise, one embedded closed magnetic axis, and compact connected nested magnetic tori
shrinking to it that are the levels of a regular C^r submersion on its complement. Pressure is constant on each torus
and may be constant everywhere. On every torus |B| is a nonconstant function of a primitive integral phase in joint
covariant and contravariant Boozer angles, possibly supplied leafwise. In a filling at r = 520 the axis is a circle
and one rotation group preserves B and every given torus. The helicity is ±(1,0) in the positive meridian and
zero-linking longitude, and in the force-free case J = lambda B with lambda a flux function on the regular interval.
At r = 64 the axis is a circle in every rank of the transverse Hessian of the canonical primitive Psi, and the
primitive translation K equals the unit rotation about the axis near it and throughout the adjoining connected
component of B.K != 0. At rank zero or two, r = 6 suffices for these local conclusions."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Together with M184 and X165 the count is 6 at rank zero or two, 64 uniformly in the rank for the core and adjoining
nonzero-pairing component, and 520 globally with arbitrary pairing zeros. Rank one accounts for 64. Continuation
through A=0 from a known side accounts for 520. Neither bound is asserted sharp. ... Every rank at 64 on that
component, and the full theorem at 520. ACCEPTED (X168 REVIEW, Important and Main proof table, last row; graph
text item 2, ACCEPTED, exact through the reviewed rank inputs)"""
verdict_refs = [
  "swarm/X168/REVIEW.md#Important",
  "swarm/X168/REVIEW.md#Main proof and consequences",
  "swarm/X165/REVIEW.md#Verdicts",
  "swarm/M184/REVIEW.md#Verdicts",
]
note = """
Level exact through the rank-one input 59416ee3 and the disk rows of d466bd3d. X165 REVIEW (Verdicts, last row,
ACCEPTED) proved the same conclusion for some uniform finite r_* without a number; X168 supplies the counts. Rank
zero: b8cd0d0d at 6. Definite rank: d466bd3d at 6. Rank one: finite readings of 59416ee3 and 809fb40f at 64.
Pairing zeros from a known side: bdd533f4 at 520. The marking follows from the linking of the rotation longitude
near the circle; the force-free multiplier is invariant along B and K where they span, zero on open zero-speed
intervals and constant on the remaining leaves by continuity. Counts are sufficient, not sharp."""
files = [
  "swarm/X168/result.md (lines 3-5)",
  "swarm/X165/singular.md (sections 1-5)",
  "swarm/X165/rotation.md (section 4)",
  "swarm/M184/result.md",
]
depends_on = [
  "b8cd0d0d|Zero primitive Hessian at six derivatives",
  "d466bd3d|Definite primitive at C^5 and C^6: disk rows, circle and local rotation",
  "bdd533f4|Finite-order propagation of a fixed rotation",
  "d670831d|Angular data at low differentiability",
  "a6f16861|Magnetic time for C^1 equilibria",
  "59416ee3|Rank-one primitive forces a circle in both kernel orientations",
  "68049543|Rigidity of the two current-dependent moment equations",
  "fa7660ff|Zero primitive Hessian gives two mean-subtracted moments",
  "776ed0e6|Continuation through a regular zero of the pairing",
  "b018fce0|A whole resonant angular interval is azimuthal",
  "a2d18233|Smooth multiplier for the angular defect and averaged current profiles",
]
+++
"The unit rotation about the axis" is the unit angular speed rotation about the normal line through the centre of the
axis circle, oriented by K (X168 REVIEW, Important). Finite version of [[9bf982ee|Angular QS on a filled solid forces
one rotation of the field and the given tori]]. Open below: [[e328d187|Angular rigidity for C^1 fields]],
[[52f24d5f|Lower differentiability counts for the angular filling]]. [[7e3500e3|Rough rotational fillings without a
quadratic Taylor polynomial]] shows that a limit argument from smooth data is not available at C^1.
