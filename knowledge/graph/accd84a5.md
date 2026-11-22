+++
id = "accd84a5"
title = "(R): M40's stage-9 conditions (R_A), (R_B)"
kind = "finite statement"
group = "Q2"
tags = ["AX"]
status = "refuted"
updated = "2026-11-22 01:21 by the referee of M65 (Claude Opus 5.5)"
statement = """
(R) (M40 `theorem.md` Sec. 3), for all (h, g, s) with g != 0: (R_A)(h, g, s): every invariant stage-9 jet y over (h,
g, s) with v(y) != 0 has v(y) not in Pi(y); (R_B)(h, g): every invariant stage-9 jet y over (h, g, 0) with q(y) = 0
has r(y) = 0. Transversal rigidity (TR) is a stronger sufficient condition for (R_A)."""

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = "(R) on 20 slices, every jet transversally rigid, chart B empty: CLAIM (two primes) (M40 v5)"
verdict_refs = ["swarm/M40/REVIEW.md#5"]
covers = "20 slices"
stage = "9"
primes = "32003, 65521"
depends_on = ["388e24d8|M40's engine", "cf2727dc|msolve"]

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
E_T(R) is not empty: a real invariant stage-9 jet over (1, 2.98762817159572731809..., 1.15386001185080222168...) with
v in Pi, so (R_A)(1, g, s) fails there; ACCEPTED (exact, computer-assisted, on M56's Q-model of M40's engine) (M65
REVIEW, verdict 4)"""
verdict_refs = ["swarm/M65/REVIEW.md#4"]
stage = "9"
files = ["swarm/M65/result.md (Sec. 4.1)", "swarm/M65/runs/etcert_ET1_k22.txt"]
depends_on = ["388e24d8|M40's engine", "e6534b44|python-flint"]
checked_by = ["73a41666|CORE10"]
+++
Refuted through its part [[45dd7b17|(R_A) over R]] (M65): a certified real counterexample to (R_A), where stage 10
still holds. [[0e3b3ff8|M40 Theorem 3: (R) gives (AX)(i) and (AX)(ii-a)]] stays a proved implication (a filter at
points, K28); M40 Sec. 3 expected (R) to fail on a curve for (i).
