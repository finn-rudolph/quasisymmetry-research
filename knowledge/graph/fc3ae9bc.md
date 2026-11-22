+++
id = "fc3ae9bc"
title = "(AX)(i) generic validity"
kind = "finite statement"
group = "(AX)(i)"
tags = ["AX", "vacuum", "cert"]
status = "proved"
part_of = "73f54d5f|(AX)(i)"
updated = "2026-11-22 14:44 by the referee of M71 (Claude Opus 5.5)"
statement = """
(AX)(i) at stage 10 holds for all complex (h0, g0, s0) off a proper Zariski-closed Z in A^3 defined over Q (Z
contains h0 g0 s0 = 0; not explicit)."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
computer-assisted, relative to qexp and CORE10. ACCEPTED, given (c) (M49 REVIEW, verdict 4); M50's referee drops
"given (c)": (c) on two engines (M50 v3, v5)"""
verdict_refs = [
  "swarm/M49/REVIEW.md#4",
  "swarm/M50/REVIEW.md#3",
  "swarm/M50/REVIEW.md#5",
  "swarm/M42/REVIEW.md#1",
  "swarm/M43/REVIEW.md#2",
  "swarm/M46/REVIEW.md#2",
  "swarm/M46/REVIEW.md#7",
  "swarm/M46/REVIEW.md#9",
  "swarm/M49/REVIEW.md#1-2",
]
note = """
Chain, each ACCEPTED: M42 Lemma 1, M43 Lemma 2 (conditionals, (a) exact); M46 Lemma E, Theorems 1, 2; OCERT for (O)
at O* (exact, two verifiers); L(O*(p0)) = 17 (M42 v1; M43 v2; M46 v2, v7, v9; M49 v1-2)."""
files = [
  "swarm/M42/theorem.md",
  "swarm/M43/theorem.md",
  "swarm/M46/theorem.md",
  "swarm/M49/result.md",
  "rounds/R8/cluster_out/M49_OCERT/",
]
depends_on = [
  "8da8c3b8|qexp",
  "73a41666|CORE10",
  "5883af2c|OCERT's verifiers",
  "0daabb1d|M25's line system: the part Theorem 1 uses (M71)",
  "e6534b44|python-flint",
  "8940ea6a|Singular",
]
checked_by = ["4031ca90|e50"]
+++
