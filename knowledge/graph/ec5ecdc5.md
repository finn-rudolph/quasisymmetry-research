+++
id = "ec5ecdc5"
title = "(AX0)(ii)"
kind = "finite statement"
group = "(AX0)(ii)"
tags = ["AX", "AX0", "vacuum", "cert"]
status = "proved"
part_of = "67940337|(AX0)"
updated = "2026-11-20 14:16 by the graph migration agent (Claude Opus 5.5)"
statement = """
(AX0)(ii) at stage 10 for every complex h (simple zero, s = 0): the five targets of M34's (AX0)(ii) vanish."""
missing = "none"

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = "ACCEPTED (exact, computer-assisted) (M55 REVIEW, verdict 6 with its addendum M55-REFCHECK)"
verdict_refs = ["swarm/M55/REVIEW.md#6", "swarm/M55/REVIEW.md#M55-REFCHECK", "swarm/M55/REVIEW.md#1-5"]
note = """
Exact reduction over Q[h], four one-parameter certificates for h != 0, five point certificates for h = 0 (v1-5).
System: X29's exporter with M34's driver."""
files = ["swarm/M55/theorem.md", "rounds/R8/cluster_out/M55_L1CERT/", "rounds/R8/cluster_out/M55_REFCHECK/"]
depends_on = [
  "dbdb7d35|X29's exporter with M34's driver",
  "8f6ac40d|M53's certificate tools",
  "e6534b44|python-flint",
  "8940ea6a|Singular",
]

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = "mod p: h symbolic, two primes (CLAIM; referee_round3 M34, addendum 3)"
verdict_refs = ["swarm/ORCH/referee_round3.md#Cluster addendum 3 to M34"]
primes = "two primes"
depends_on = ["dbdb7d35|X29's exporter with M34's driver", "cf2727dc|msolve"]

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = "Second engine (M35 variables) agrees on two slices (CLAIM; M55 v7)"
verdict_refs = ["swarm/M55/REVIEW.md#7"]
covers = "two slices"
checked_by = ["ac5295d1|pcross"]
+++
