+++
id = "fc3ae9bc"
title = "(AX)(i) generic validity"
kind = "finite statement"
group = "(AX)(i)"
tags = ["AX", "vacuum", "cert"]
status = "proved"
part_of = "73f54d5f|(AX)(i)"
updated = "2026-12-01 22:16 by the record's referee of round 13's close (Claude Opus 5.5)"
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

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Generic theorem (AX_GENERIC_DUALS.md). Statement: there is a nonzero P in Z[h, g, s], P(1,1,1) != 0, such that P(h, g,
s) != 0 implies J_10(h, g, s) = {}, for complex jets too. P = h g s Delta can be taken ... ACCEPTED (exact,
computer-assisted) (M119 REVIEW, verdict 4)"""
verdict_refs = ["swarm/M119/REVIEW.md#4"]
stage = "10"
engines = "M119's harmonic-Cauchy generator (not qexp or CORE10); Singular over Q(h0, g0, s0); FLINT"
note = """
An independent derivation (the user's astra-ultra-AX experiment): (i) at stage 10 for all complex (h0, g0, s0) with h0
g0 s0 Delta != 0, Delta a 1402-minor, nonzero at (1, 1, 1), of M119's weighted degree-18 Macaulay matrix (1560 x 1461)
of ten residuals in w = (a40, a41, a42, a30, a31); deg(h0 g0 s0 Delta) <= 39,259. Upper bound on the rank by 59
functionals at infinity, lower bound at (1, 1, 1). The referee's direct engine agrees at four points (stage 9, equal
residual spans) and at three (stage 10, exact)."""
files = ["swarm/M119/lane/AX_GENERIC_DUALS.md", "swarm/M119/review/rerun_generic.log.txt"]
depends_on = ["3ba63c5c|M119's stage-10 presentation (alg_jets.py; gen_full.py's numerators)", "8940ea6a|Singular",
              "e6534b44|python-flint"]
checked_by = ["5ce237b1|M119's referee's direct T/D engine (direct_engine.py)"]
+++
Z lies in the explicit hypersurface {h0 g0 s0 Delta = 0} of degree <= 39,259 (M119 REVIEW verdict 4): whether a rational
point with h0 g0 s0 != 0 lies off it is decided by one rank mod p of M119's matrix (rank 1402 certifies (i) there); the
real points of Z are not decided.
