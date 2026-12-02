+++
id = "7f2b7ccd"
title = "Every non-symmetric QS solution lies in class (b) (M8)"
kind = "side result"
group = "Q5 class (b)"
tags = ["Q5", "MHS", "sym"]
status = "proved"
updated = "2026-12-01 21:52 by the graph merge of round 13's close (Claude Opus 5.5)"
statement = """
In P1's rank route (kernel of M_6 = V(B) modulo Killing fields), u is Killing near every point where the 7-jet of
the direction field n = B/|B| lies outside the closure of Z_2 (the 7-jets for which A_8(n) has a kernel vector with
non-zero strain at 0). Hence every non-symmetric QS equilibrium has its direction-field 7-jets in Z_2 wherever its
strain is non-zero (u itself is the witness): class (b) is the whole non-symmetric problem away from generic
symmetric jets, and the rank route has no further hidden scalar condition (no det O_2 = 0). The converse fails."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
Section 4.0 (v = 0 wherever the 7-jet of n is outside Z_2; u Killing near any point outside closure(Z_2)): ACCEPTED;
it follows from P1's identity v in ker M_6(J) and Section 1. Referee's reading, which the report must state: for any
non-symmetric solution, u itself is a witness at every point where its strain is non-zero, so its direction-field
jets lie in Z_2 there automatically. ... The rank route has no further hidden condition to offer in class (b)
(referee_round3 M8)"""
verdict_refs = ["swarm/ORCH/referee_round3.md#M8", "swarm/ORCH/referee_round3.md#X5"]
note = """
Footing: Section 1 (P1's kernel = V(B) modulo Killing fields, degree by degree) ACCEPTED (computational
identification, two primes); Z_2 irreducible of codimension 9: ACCEPTED as a proof sketch (same verdict). The
converse: "M8's statement stands (every non-symmetric solution lies in class (b)), but its converse fails"
(referee_round3 X5; [[93d5fe31|Magnetically symmetric QS germs with non-Killing u exist (X4, X5, X7)]])."""
files = ["swarm/M8/result.md"]
+++
M9: M2's non-symmetric chart jets at X-degree 9 and 10 are in Z (class (b)); the chart at stage N enforces M_(N-3) v
= 0 (CLAIM, float; referee_round3 M9). Attack class (b) through the original system with force balance, not through
det O_2.
