+++
id = "ea4faafd"
title = "(AX0)(i)"
kind = "finite statement"
group = "(AX0)(i)"
tags = ["AX", "AX0", "vacuum"]
status = "partial"
part_of = "67940337|(AX0)"
updated = "2026-12-01 22:15 by the graph merge of round 13's close (Claude Opus 5.5)"
statement = "(AX0)(i) at stage 10 (simple zero; parameters (h, s, g_1)): no jet with s != 0."
missing = """
Over Q only over the curve D(h, s) = 0 of piece A (h s g_1 != 0): h = 0 and D(h, s) != 0 are proved over Q in model
J (X47, parts below). The one-prime lift at 65521 (K84, K93) has closed the torus, s-edge, h-edge and rank-two g_1-edge
strata (d4dedf66) and, at the (h, s) corner, raw levels 3-6 integral, a single k4v0 pole and two single-direction
pole strata (0e37d935, 3618a90b). Open for the lift: at the (h, s) corner several unbounded raw directions and 40
finite centres with an s-tangent (0e37d935; the lift stopped there, X49 REVIEW_2, R11 I107); the g_1-edge at rank
drop and with k3v3 a unit (reduced, X49); the corners (h, g_1), (s, g_1), (h, s, g_1) with bounded jets; parameter
poles; jet infinity with a nonunit parameter. Cramer circuits over Q[h, s] are walled at the same corner (M108,
I106): s divides every circuit determinant (c1729b41, R11 I112). Also open: a dictionary of the two models beyond
slices."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = "ACCEPTED, relative to X29's exporter; referee_round3 M34"
verdict_refs = ["swarm/ORCH/referee_round3.md#M34"]
covers = "the slice (1, 1, 3) at stage 9, exact over Q"
depends_on = ["dbdb7d35|X29's exporter with M34's driver", "e6534b44|python-flint", "8940ea6a|Singular"]

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = "CLAIM (M48 v8)"
verdict_refs = ["swarm/M48/REVIEW.md#8"]
covers = "census p = 101-113 (27,924 points): no (h, s) in (F_p^*)^2 with a stage-10 jet"
stage = "10"
engines = "M48's core"
depends_on = ["57feea1d|M48's core", "cf2727dc|msolve"]

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = """
(AX0)(i) at stage 10 in M40's model, mod 65521 and 65519, on s kappa_6 != 0: the implication ACCEPTED; the
statement CLAIM (M97 REVIEW, verdict 2)"""
verdict_refs = ["swarm/M97/REVIEW.md#2"]
covers = """
all (h, s) with s != 0 in M40's model at g = 0 with g_1 != 0 read as kappa_6 != 0 (68342c39; kappa_6 = 15 d_x W(0)
exactly over Q, swarm/M106/REVIEW.md verdict 10), mod 65521 and 65519"""
stage = "10"
primes = "65521, 65519"
engines = "M40's engine"
note = """
F_i = l_i(rows) vanish at every stage-10 jet, and at g = 0 they involve no free and no level-9 coordinate (exact mod
p; the referee at 65497), so the stage-9 truncation of an (AX0) stage-10 jet lies in Z_0; h = 0 has no stage-9 jet.
The two models agree on the stage-9 curve on two h-lines mod 65521 and at 14 points mod 101."""
files = ["swarm/M97/result.md (Sec. 0)", "swarm/M97/review/ref_indep.py", "swarm/M97/review/ref_indep_65497.txt"]
depends_on = ["98b7cf3a|Z_0: F1..F4 have no common zero on (AX0)'s stage-9 jets with h s kappa_6 != 0 (M97)",
              "c4630cbc|No (AX0) stage-9 jet on h = 0 with s kappa_6 != 0 (M40's model) (M97)",
              "f306189d|Stage-10 obstruction at invariant crossing jets: five functionals (M63)",
              "388e24d8|M40's engine", "cf2727dc|msolve"]
checked_by = ["57feea1d|M48's core"]

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = """
For p in {65521, 65519}, model J's stage-10 (AX0) system has no zero over the closure of F_p with s g1 != 0, for all
(h, s, g1). CLAIM, two primes. The cover argument is ACCEPTED (M106 REVIEW, verdict 7; charts: verdicts 3-4)"""
verdict_refs = ["swarm/M106/REVIEW.md#7", "swarm/M106/REVIEW.md#3-4"]
stage = "10"
primes = "65521, 65519"
engines = "M48's core (model J, A0's own model), msolve master"
note = """
The strata: h s g_1 != 0 with Q != 0 (chart AN, weighted, M106) or Q = 0 (chart B, C10SYM; again weighted in 13 s);
h = 0 with s g_1 != 0 (M48's native h = 0 core, guard s g_1; rerun at 65519 by the referee of M106, [1] in 26 s);
g_1 = 0 is outside (AX0) (a double zero, 946b76e8); s = 0 is the conclusion. On h s g_1 != 0 the core is equivalent
to the raw system (monomial pivots; M48 REVIEW verdict 1). The whole statement mod p is a few minutes per prime on the
workstation. Cross-check: M40's model on the same domain (the entry above, through Z_0), which agrees with model J on
slices only."""
files = ["swarm/M106/PRIOR_ART.md (Sec. 0, 5)", "swarm/M106/REVIEW.md", "swarm/M106/review/ref_rerun106.txt"]
depends_on = ["ec049f39|(AX0)(i), chart Q != 0, all (h, s, g_1)", "43c16443|(AX0)(i), chart Q = 0, all (h, s, g_1)",
              "d5c9a75c|(AX0)(i) on the lines s = 1, s = 2, h = 1 and on h = 0", "57feea1d|M48's core",
              "7ec0b7a5|M60's weighted F4", "cf2727dc|msolve"]
checked_by = ["388e24d8|M40's engine"]
+++
C10SYM chart AN at 65521 gave no answer in DRL (M48 REVIEW, Addendum 2026-11-20, A1); in a weighted order it is
[[ec049f39|(AX0)(i), chart Q != 0, all (h, s, g_1)]] (M106). With (AX0)(ii) exact, Theorem A0 waits only on this
statement over Q. Attempts: `knowledge/attempts.md`, (AX0)(i). Parts proved over Q (X47): [[23824c47|(AX0)(i) on h = 0
over Q (X47)]] and [[6957894c|(AX0)(i) off the curve D(h, s) = 0 over Q (X47)]]; the one-prime lift of piece A at 65521:
[[d4dedf66|Strata of the one-prime lift of (AX0)(i) at 65521 (X47)]]. Located, not closed, on the g_1-edge:
[[25cad6c0|Gamma_V on the g_1-edge of (AX0)(i)'s lift at 65521 lies over at most 60 residue h-values (X49)]],
[[688366ae|The eight multiplier centres of the g_1-edge of (AX0)(i)'s lift at 65521 (X49)]].
