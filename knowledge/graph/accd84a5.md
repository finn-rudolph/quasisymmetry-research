+++
id = "accd84a5"
title = "(R): M40's stage-9 conditions (R_A), (R_B)"
kind = "finite statement"
group = "Q2"
tags = ["AX"]
status = "open"
updated = "2026-11-20 14:16 by the graph migration agent (Claude Opus 5.5)"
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
+++
