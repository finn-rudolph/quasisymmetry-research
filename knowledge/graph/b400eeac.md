+++
id = "b400eeac"
title = "Transverse divisors give ordinary Puiseux ends: polar divisors of a level-5 closure are invariant (X75)"
kind = "lemma"
group = "(T) tree"
tags = ["N", "vacuum", "near-axis"]
status = "proved"
part_of = "29f45d4d|Restrictions on a transcendental level-5 closure (X75, X78)"
updated = "2026-12-05 21:20 by the graph merge of round 16 (Claude Opus 5.5)"
statement = """
Fix complex constants. Let S be an irreducible D-invariant subvariety of the guarded chart K Kb Q Qb w_0 != 0 with D
not identically 0 on S, on which the rows of levels <= 5 hold in C(S) and k = K Kb is not constant. Then every prime
divisor of S over k = infinity, on a smooth proper model on which k is a morphism, is invariant for the saturated
foliation of D. So the closure of a moving level-5 orbit has no transverse divisor over k = infinity."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
"Transverse divisors give ordinary Puiseux ends" (orbit_closure.md, last section): ACCEPTED ... Grade. The reduction:
ACCEPTED, for prime divisors over k = infinity, at all constants (so h_F != 0 as X84 needs, and h_F = 0 too) (X75
REVIEW, addendum 2026-12-05)"""
verdict_refs = ["swarm/X75/REVIEW.md#Addendum 2026-12-05"]
note = """
A proof check (the review grades it proved | ACCEPTED); level exact because its inputs are exact. On a transverse
divisor a general leaf is a holomorphic disc on which every function is a convergent Puiseux series in k^(-1/N) and
D = l k d/dk, l not identically 0: the setting of M137's pole classification (the pole part of [[58f63063|Level 5:
zeros and poles of the curvature on an algebraic non-Killing orbit (X73)]]), whose exclusions of alternatives 1-3 are
local ([[c398917b|(R5) for algebraic orbits (X75)]]; arclength.md without its last paragraph). A transverse divisor
over k = 0 gives only the zero restrictions of [[58f63063|Level 5: zeros and poles of the curvature on an algebraic
non-Killing orbit (X73)]] (C). Precision for the formal version in (d) of the whole: a curve of stationary states inside
S along which k varies is invariant with D = 0 on it and escapes the argument."""
files = ["swarm/X75/orbit_closure.md (last section)", "swarm/X75/arclength.md"]
depends_on = [
  "58f63063|Level 5: zeros and poles of the curvature on an algebraic non-Killing orbit (X73)",
  "c398917b|(R5) for algebraic orbits (X75)",
]
+++
Input of [[0e11e0c0|No invariant surface at h_F != 0 (X84)]] (the strictly dominant Dt/t case).
