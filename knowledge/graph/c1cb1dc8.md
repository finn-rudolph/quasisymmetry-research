+++
id = "c1cb1dc8"
title = "M23's first-order involution is not a symmetry of the stage-9 escape locus D (S1)"
kind = "side result"
group = "Physical reading"
tags = ["AX", "vacuum", "near-axis"]
status = "open"
updated = "2026-12-01 22:13 by the record's referee of round 13's close (Claude Opus 5.5)"
statement = """
The involution iota_1: (h, g, s) -> (1/A)(-h, v, -s) of M23's first-order near-axis system (v = g - 4h + 4s) is not
a symmetry of the stage-9 escape locus D of (AX)(i): the images of D's planes involving g carry the generic stage-9
degree 536, not the drop of D."""

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = """
The first-order involution iota_1 and the escape locus D. iota_1: (h, g, s) -> (1/A)(-h, v, -s) from M23 Lemma 1
(iii) ...: ACCEPTED (algebra). It is a symmetry of the first-order system only. "iota_1 is not a symmetry of D": the
four images of D's planes involving g have stage-9 vdim 536 at 6/6 random points mod 65521, the invariant control h
= s 535 (M68's tool and protocol), reproduced identically: CLAIM (one prime, 6 points per plane) (S1 REVIEW, verdict
13)"""
verdict_refs = ["swarm/S1/REVIEW.md#13"]
covers = "6 random points per image plane, mod 65521"
stage = "9"
primes = "65521"
note = """
S1's referee asked for no fact: "Enough for its purpose (it removes the U10 lead through iota_1); no graph fact" (same
verdict). Entered against that by the user's decision to merge M117's list (item B19; `rounds/R13/LANES.md`, Open
items carried over: "the user agreed (28 Nov)"; `swarm/ORCH/WORKING_MEM.md`, For R13's close). The decision covers
the list as a whole; no record names S1. M23 Lemma 1 (iii) (iota_1 a symmetry of the first-order system): ACCEPTED
(algebra), same verdict."""
files = ["swarm/S1/involution_planes.py", "swarm/S1/involution_planes.txt"]
depends_on = ["cf2727dc|msolve"]
+++
Dictionary to the near-axis data: [[2126543d|Jet dictionary at an axis-type crossing: torsion, Frenet shear, flux
Hessian, sigma' (S1, M32)]], [[5cedd853|Near-axis reading of D_ell: g0 v0 = 4 (2 pi (iota - N/M)/(kappa L))^2 (S1,
M32)]].
