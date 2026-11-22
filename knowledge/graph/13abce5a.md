+++
id = "13abce5a"
title = "Monodromy of the stage-9 cover of (AX)(i) is S_536 (M68)"
kind = "side result"
group = "Q2 invariant jets"
tags = ["AX", "census"]
status = "proved"
updated = "2026-11-22 16:16 by the batch referee of M68, M69, M73 (Claude Opus 5.5)"
statement = """
The stage-9 cover of (AX)(i) (invariant stage-9 jets over (h0, g0, s0) with h0 g0 s0 != 0, given by CORE10's
core[0..4], generically finite of degree 536) has monodromy group S_536 over Q(h0, g0, s0), and its geometric
monodromy group is S_536 as well: the cover is geometrically irreducible and primitive, with no intermediate cover,
no rational sheet and no deck transformation."""

[[evidence]]
level = "exact"
grade = "accepted in outline"
verdict = """
Monodromy of the stage-9 cover is S_536, arithmetic and geometric (T1). ... Accepted in outline (exact mod p, two
engines at the deciding elements) (M68 REVIEW, verdict 1)"""
verdict_refs = ["swarm/M68/REVIEW.md#1"]
primes = "65521, 65519, 32003 (referee), 1009, 47, 43; M40's model mod 53"
engines = "CORE10 with msolve -P 1 (all points); Singular std + characteristic polynomial (deciding elements)"
note = """
Frobenius cycle types at about 200 F_p-points per prime (reduced fibres, squarefree eliminant of a fixed linear form):
transitive by subset sums, a prime cycle in (268, 533] (Jordan), both signs at each prime (so the geometric group is
not in A_536). The group mod p is a subgroup of the group over Q: the sound direction. Missing for ACCEPTED: the
specialisation step written out with its hypotheses (verdict 1)."""
files = ["swarm/M68/PRIOR_ART.md (T1)", "swarm/M68/prior/frob_analyse.txt", "swarm/M68/review/ref_frob.txt",
         "swarm/M68/review/ref_singular_witness.txt", "swarm/M68/review/ref_frob_p32003.txt"]
depends_on = ["73a41666|CORE10", "cf2727dc|msolve", "e6534b44|python-flint"]
checked_by = ["8940ea6a|Singular", "388e24d8|M40's engine"]
+++
Consequence for briefs: (i) cannot be split by sheets, blocks or intermediate covers; any statement about "which
sheets" is symmetric in all 536. By Chebotarev an F_p-point carries an F_p-rational stage-9 jet with probability about
1 - 1/e (K54). The cover's escape locus is a cone of degree about 184 on a line plus a branch locus (CLAIM, census
level; `swarm/M68/REVIEW.md` verdicts 2-5); the odd degeneracy H is not in its ramification locus (verdict 6).
