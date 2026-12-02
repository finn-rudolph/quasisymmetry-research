+++
id = "e9ddaa30"
title = "With pressure, closed non-planar axes pass third order (M23 Theorem 6, X31)"
kind = "side result"
group = "Near-axis (round 3)"
tags = ["near-axis", "pressure", "MHS"]
status = "proved"
updated = "2026-12-01 22:20 by the record's referee of round 13's close (Claude Opus 5.5)"
statement = """
With pressure and current (X28's hierarchy, particular beta branch), on M23's class P = T = 0, kappa^2 = A + B cos 2
nu s, tau = I2 - nu/kappa^2, third order holds identically for every (nu, A, I2) with explicit constants (M23 Thm
6); M23's members with rho = I2/nu = 0, 1/5, 2/5 are closed, embedded, non-planar regular axes (X31, certified). So
third order does not obstruct closed non-planar axes with pressure."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
With pressure and current, third order holds identically for every (nu, A, I2) with explicit constants (Thm 6):
ACCEPTED (independent exact substitution reproduced) (referee_round3 M23); M23's three closed examples (rho = I2/nu
= 0, 1/5, 2/5): closed, embedded, non-planar regular axes, certified (Arb + interval Newton); independent P2
assembly confirms third order: ACCEPTED (referee_round3 X31)"""
verdict_refs = ["swarm/ORCH/referee_round3.md#M23", "swarm/ORCH/referee_round3.md#X31"]
note = """
The proof applies X28's level-n conditions (X28's hierarchy, accepted in outline); the referee's ACCEPTED rests on the
independent substitution of the constructed map into the five Boozer equations E1-E5 without X28's recurrence logic
(M23's `g0_direct.py`: [E2]_(n+1) = q times the level-n conditions, n = 2, 3, 4, with nu, A symbolic and the other
constants random rationals; [E2]_k = 0 for k <= 4 exactly at one rational point with Thm 6's constants) and on P2's
independent E1-E5 assembly at 80 digits on the three closed axes (X31). So X28's hierarchy is not taken as footing.
The class is isolated among third-order MHS solutions at the tested rational point (M23 Lemma 9, ACCEPTED, one
point)."""
files = ["swarm/M23/theorem.md", "swarm/X31/closure_proof.md", "swarm/X31/result.md (Sec. 1)"]
+++
