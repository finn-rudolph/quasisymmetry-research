+++
id = "ea4faafd"
title = "(AX0)(i)"
kind = "finite statement"
group = "(AX0)(i)"
tags = ["AX", "AX0", "vacuum"]
status = "open"
part_of = "67940337|(AX0)"
updated = "2026-11-26 14:44 by the referee of M97 (Claude Opus 5.5)"
statement = "(AX0)(i) at stage 10 (simple zero; parameters (h, s, g_1)): no jet with s != 0."
missing = """Over Q. In M48's model J chart AN (Q != 0) is still undecided (M48/C10SYM: no answer at 84000 s); \
  in M40's model the whole statement is decided mod 65521 and 65519 (M97), with g_1 != 0 read as kappa_6 != 0 \
  (kappa_6 = 30 g'(x0) is numerical)."""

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
all (h, s) with s != 0 in M40's model at g = 0 with g_1 != 0 read as kappa_6 != 0 (68342c39, numerical), mod 65521
and 65519 (M48's open chart AN included, in the other model)"""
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
+++
C10SYM chart AN at 65521 gave no answer (M48 REVIEW, Addendum 2026-11-20, A1); attempts: `knowledge/attempts.md`,
(AX0)(i).
