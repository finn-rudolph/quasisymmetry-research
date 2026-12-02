+++
id = "13abce5a"
title = "Monodromy of the stage-9 cover of (AX)(i) is S_536 (M68)"
kind = "side result"
group = "Q2 invariant jets"
tags = ["AX", "census"]
status = "partial"
updated = "2026-12-01 21:40 by the graph merge of round 13's close (Claude Opus 5.5)"
statement = """
The stage-9 cover of (AX)(i) (invariant stage-9 jets over (h0, g0, s0) with h0 g0 s0 != 0, given by CORE10's
core[0..4], generically finite of degree 536) has monodromy group S_536 over Q(h0, g0, s0), and its geometric
monodromy group is S_536 as well: the cover is geometrically irreducible and primitive, with no intermediate cover,
no rational sheet and no deck transformation."""
missing = """
the generic degree upper bound: at most 536 points of the generic fibre over the algebraic closure of Q(h0, g0, s0).
M31's 142 slices (mod 65521), the fibres mod p and every other specialisation give only >= 536 (X54 REVIEW verdict 2;
routes: R11 I114)."""

[[evidence]]
level = "exact"
grade = "accepted in outline"
verdict = """
Monodromy of the stage-9 cover is S_536, arithmetic and geometric (T1). ... Accepted in outline (exact mod p, two
engines at the deciding elements) (M68 REVIEW, verdict 1)"""
verdict_refs = ["swarm/M68/REVIEW.md#1"]
covers = """
the group given the degree: S_536, arithmetic and geometric, if the generic fibre has at most 536 points (the
specialisation step presupposes it: X54 REVIEW verdict 2)"""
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

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
The gap is real. ACCEPTED. The argument given the bound: ACCEPTED (proved) (X54 REVIEW, verdict 2)"""
verdict_refs = ["swarm/X54/REVIEW.md#2"]
covers = """
the generic degree is at least 536, and the conclusion holds if it is at most 536: Frobenius elements of M68's
reduced fibres lie in the group over Q(h0, g0, s0) by Hensel lifting over the power series ring in three
variables over the Witt vectors W (X54 gaps.md Sec. 1)"""
primes = "65521, 43 (deciding elements on two engines); 65519, 32003, 1009, 47 (msolve)"
engines = "CORE10's integer rows; msolve -P 1; Singular std + characteristic polynomial at the deciding elements"
note = """
Read line by line: an etale residue fibre (length 536, squarefree eliminant) has invertible square Jacobian;
lifts exist (Stacks 0H74 with Stacks 0ALJ) and are unique; the coefficient Frobenius fixes Q(h0, g0, s0) and
permutes the lifts as the residues. The geometric group: the constants of the power series fraction field are
Frac(W), so a constant sign field gives one sign per prime, against both signs at each prime. Lower bound for any
finite exact fibre: Stacks 00R4, Stacks 02LP. The degree 536 itself is CLAIM (slices mod p; generic degree 535 over
F_29(h0, g0, s0) and F_41(h0, g0, s0), M67)."""
files = ["swarm/X54/gaps.md (Sec. 1)", "swarm/X54/REVIEW.md (verdict 2)", "swarm/X54/review/ref_degree_toy.txt"]
depends_on = ["73a41666|CORE10", "cf2727dc|msolve", "e6534b44|python-flint"]
checked_by = ["8940ea6a|Singular", "388e24d8|M40's engine"]

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = """
[CLAIM] The stage-9 point count is 536 at (2,5,3), (3,-7,5), (-2,3,7) mod 32003 and mod 65521, and over Q at (2,5,3), by
two engines independent of CORE10 (M119 REVIEW, Relation to the graph)"""
verdict_refs = ["swarm/M119/REVIEW.md#Relation to the graph"]
covers = """
fibre counts at three parameter points (like every specialisation, a lower-bound type check of the degree 536, not the
generic upper bound)"""
stage = "9"
primes = "32003, 65521; Q at (2, 5, 3)"
engines = "M119's residuals; the M119 referee's direct T/D engine (equal stage-9 spans); Singular, wp(4,3,2,2,1)"
note = """
535 at (1, 1, 1), on h0 = s0: consistent with the escape of a stage-9 branch there (M46 Prop. 5, 322e3b60). Also checks
statements/AX.dictionary.md against CORE10 by counts."""
files = ["swarm/M119/review/vdim9.txt"]
depends_on = ["3ba63c5c|M119's stage-10 presentation (alg_jets.py; gen_full.py's numerators)", "8940ea6a|Singular"]
checked_by = ["5ce237b1|M119's referee's direct T/D engine (direct_engine.py)"]
+++
Consequence for briefs, given the degree 536 (CLAIM; `missing`): (i) cannot be split by sheets, blocks or
intermediate covers; any statement about "which sheets" is symmetric in all 536. By Chebotarev an F_p-point
carries an F_p-rational stage-9 jet with probability about 1 - 1/e (K54). The cover's escape locus is a cone of
degree about 184 on a line plus a branch locus (CLAIM, census level; `swarm/M68/REVIEW.md` verdicts 2-5); the odd
degeneracy H is not in its ramification locus (verdict 6). The degree premise: no slice, prime or line can give
the upper bound; M43's (b9) at p0 with an exact count there, or a Groebner witness over Q(h0, g0, s0), can (R11 I114;
`swarm/X54/REVIEW.md` verdict 2).
