+++
id = "09dced9c"
title = "F1..F4 have no common zero on the stage-9 cover (M67)"
kind = "side result"
group = "Q2"
tags = ["AX", "census"]
status = "open"
updated = "2026-11-27 15:42 by the referee of X54 (Claude Opus 5.5)"
statement = """
On CORE10's stage-9 cover (the common zeros of core[0..4] in (s1v, s2v, nr2, nr3, ni2) over (h0, g0, s0)), the rows
core[5], core[6], core[8], core[9] have no common zero over any (h0, g0, s0) in C^3 with h0 g0 s0 != 0. (Their span
is that of the four constant-coefficient stage-10 functionals F1..F4: [[c6e4bc52|CORE10's and M52's stage-10 rows as
jet functionals (M63)]].)"""

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = """
No common zero of core[0..4], core[5], core[6], core[8], core[9] at any F_p-point with h0 g0 s0 != 0 at the 21
primes 29-113: CLAIM (census) (M67 REVIEW, verdict 5)"""
verdict_refs = ["swarm/M67/REVIEW.md#5"]
covers = "every F_p-point with h0 g0 s0 != 0 at the 21 primes 29-113 (census; 29 and 41 are bad primes of the cover)"
stage = "10"
primes = "29, 31, 37, 41, 43, 47 (prior-art check); 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113"
engines = "i24_census.py (msolve -g 1 through qslib); Singular vdim(std) at every triple hit and its mirror"
note = """
Exhaustive over the half h0 <= (p-1)/2 (K55's sign symmetry, checked exactly in the script): 5 197 744 points
(10 395 488 of F_p^3). Controls: pairs core[5], core[8] 723 hits, about p/2 per prime (a curve); triples (8, 5, 6) 7
and (8, 5, 9) 10 isolated hits, each seen at 7 of the 21 primes; the quadruple, run at all 17 triple hits, unit at
each (M67 REVIEW, verdicts 2-6). Reading (heuristic, verdict 5): no curve of common zeros, no recurring point;
one generic sign-symmetric Galois orbit would be missed at all 21 primes with probability about 3e-5 (K54), 2e-4 at
the one-in-three rate measured on the triples; blind to orbits whose Galois group rarely fixes a point."""
files = [
  "swarm/M67/REVIEW.md (verdicts 1-6)",
  "swarm/M67/PRIOR_ART.md (Result)",
  "swarm/M67/prior/i24_census.py",
  "swarm/M67/prior/summary.txt",
  "rounds/R10/cluster_out/M67_CENQ/M67_30083361.txt (p = 53; to M67_30083375.txt, p = 113)",
  "swarm/M67/review/ref_census_logs.txt",
  "swarm/M67/review/ref_sing_check_cenq.txt",
]
requests = ["M67/CENQ"]
depends_on = ["73a41666|CORE10", "cf2727dc|msolve"]
checked_by = ["8940ea6a|Singular"]
+++
- Meaning: these are 9 of CORE10's 19 rows, so the statement gives (AX)(i) at stage 10 off h0 g0 s0 = 0 without the
  jet-dependent fifth functional ([[73f54d5f|(AX)(i)]], whose census entry of M67 rests on the same runs). Proving it
  is the same three-parameter elimination as (i) (K63); it drops core[17] (R10 IDEAS I17).
- Triples of the four rows do vanish together at isolated points: [[d3459ac5|Real common zeros of three stage-10 rows
  in D_ell (M65)]] over R, the census's triple hits mod p; most hits of the triple (8, 5, 6) lie in the escape locus
  of the cover (R10 IDEAS U19).
- Off E_T this is a theorem for F1..F4: a common zero of F1..F4 with h g s != 0 lies in E_T ([[2755f7f2|Common zeros
  of F1..F4 on the stage-9 cover lie in E_T (M96)]]). For CORE10's four rows it rests on the span identification
  above, CLAIM at three slices (its exact entry is M52's N17, another assertion; `swarm/X54/REVIEW.md` verdict 7).
  With it the statement is equivalent to "F1..F4 have no common zero on E_T"; there it is two conditions on a curve
  (count, heuristic; `swarm/M96/REVIEW.md` verdict 5). The Singular leg ran at the triple hits only.
