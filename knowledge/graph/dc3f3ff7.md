+++
id = "dc3f3ff7"
title = "(AX)(ii-a) second target"
kind = "finite statement"
group = "(AX)(ii-a)"
tags = ["AX", "vacuum", "cert"]
status = "proved"
part_of = "1ca0e753|(AX)"
updated = "2026-11-22 14:44 by the referee of M71 (Claude Opus 5.5)"
statement = """
(AX)(ii-a), second target, at stage 10 for all complex (h0, g0) with g0 != 0: every invariant vacuum stage-10 jet
(k0 = 1, s0 = 0) with nr2 = 0 has ni2 = 0 (nr2 = 0 => ni2 = 0)."""
missing = "none"

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = "Exact over Q, all of it: M57 Theorem 2, ACCEPTED (exact, computer-assisted) (M57 REVIEW, verdict 4)"
verdict_refs = ["swarm/M57/REVIEW.md#4", "swarm/M57/REVIEW.md#1", "swarm/M57/REVIEW.md#3"]
note = """
Three chart-B certificates over Z[h0, g0] and Lemma C (v1, v3); h0 = 0 by
[[ec334c80|(AX)(ii-a) second target on h0 = 0 (X37)]]; 16 h0 + g0 = 0 by the stage-5 row.
Exporter link: the export it reads equals e50's exactly (M62 REVIEW, verdict 4)."""
files = ["swarm/M57/theorem.md"]
depends_on = [
  "ec334c80|(AX)(ii-a) second target on h0 = 0 (X37)",
  "f54f8dbc|X37's chart B",
  "8da8c3b8|qexp",
  "0daabb1d|M25's line system: the part Theorem 1 uses (M71)",
  "83929bb4|M57's certificate tools",
  "e6534b44|python-flint",
  "8940ea6a|Singular",
]
checked_by = ["4031ca90|e50"]

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = "CLAIM; M40 v6 and its Errors 1"
verdict_refs = ["swarm/M40/REVIEW.md#6", "swarm/M40/REVIEW.md#Errors 1"]
covers = "all 8 lines tested"
stage = "10"
primes = "two primes"
note = "Independent engine (M40): the chart nr2 = 0, ni2 != 0 is empty at stage 10 on all 8 lines tested."
depends_on = ["388e24d8|M40's engine", "cf2727dc|msolve"]
+++
