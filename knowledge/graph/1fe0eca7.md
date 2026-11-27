+++
id = "1fe0eca7"
title = "Raw (h, s) corner strata of the one-prime lift of (AX0)(i) at 65521 (X49)"
kind = "lemma"
group = "(AX0)(i)"
tags = ["AX", "AX0", "vacuum", "cert"]
status = "proved"
updated = "2026-11-27 12:48 by the referee of X49 (Claude Opus 5.5)"
statement = """
Raw (h, s) corner strata of the one-prime lift of (AX0)(i) at 65521. Let K be a number field, v a place of K above
65521, and (h, s, g_1, k) in K^25 with h s g_1 != 0 a zero of the 76 raw rows of model J at stage 10 (M48's build_raw
with h, s symbolic and g_1 a parameter; k = the 22 raw unknowns k3v0, ..., k8v6). Then none of the following holds at
v: (C1) v(h) > 0, v(s) > 0, g_1 is a unit, and every raw unknown of levels 3 to 7 is integral (k8v0, k8v1, k8v6
unrestricted); (C2) v(h) >= v(s) > 0, g_1 is a unit, v(k4v0) = -v(s), and every other raw unknown of levels 3 to 5 is
integral (levels 6 to 8 unrestricted)."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
The raw-integral (h, s) corner by the level-8 quotient and the first k4v0 pole chart: each ACCEPTED (exact at 65521)
(X49 REVIEW, verdicts 2 and 4; the original s = 0 graph fails on k8v1 != 0, verdict 1)"""
verdict_refs = ["swarm/X49/REVIEW.md#1-4"]
stage = "10"
primes = "65521"
engines = """
X49's high49/symbol49/corner49/lower49 (python-flint over Q, Singular std mod p, msolve -l 2 control); the referee's
ref_a1.py (flint and Singular over Q for the identity, msolve -l 2 for face, kernel charts and the pole chart)"""
note = """
(C1): k8v0, k8v1 enter only through U = s k8v0 - (2h + s) k8v1; with Y = U + beta k8v6, T = h k8v6,
beta = (4h^2 + 12hs - 8 k3v3)/7 + 1/14, every row is F_low + aY + dT exactly over Q; rows 56, 54 give Y, T integral;
explicit zero s = 0, k3v0 = -g_1/12 - h^3/3, Y = T = 0; the quotient face at h = s = 0 is the linear sheet and the
76 x 18 Jacobian in (s, 17 normals) has full rank on it (Singular minors; referee: 18 kernel charts [1] in msolve);
a unit minor of the divided differences forces s = 0. (C2): s-initial forms with h = sH, k4v0 = u/s of the rows
through level 5 generate [1] with g_1 u inverted (Singular; referee msolve on own initial forms). All lane scripts
rerun by the referee (identical)."""
files = ["swarm/X49/theorem.md (Sec. A)", "swarm/X49/evidence/A_face.txt", "swarm/X49/evidence/A_rank.txt",
  "swarm/X49/evidence/A_graph.txt", "swarm/X49/evidence/A_high.txt", "swarm/X49/evidence/A_lower.txt",
  "swarm/X49/review/ref_a1.py", "swarm/X49/review/ref_a1.txt", "swarm/X49/review/ref_reruns.txt"]
depends_on = ["57feea1d|M48's core", "cf2727dc|msolve", "8940ea6a|Singular", "e6534b44|python-flint"]
+++
Part of the one-prime lift of [[ea4faafd|(AX0)(i)]]'s piece A, next to
[[d4dedf66|Strata of the one-prime lift of (AX0)(i) at 65521 (X47)]]. A zero of M48's 17-row core with h s g_1 != 0
gives a raw zero (the other raw unknowns by the monomial pivots; level 8 up to the free direction (2h + s, s, 0) of
(k8v0, k8v1, k8v6)), so (C1) closes the part of the core's (h, s) corner (x, z, w integral, g_1 a unit) whose other
raw unknowns of levels 3-7 are integral. Open at this corner: an earlier raw pole (levels 3-7; each level's columns
k_l v1, k_l v2 vanish in its own top block at h = s = 0), v(h) < v(s) or a mild pole in (C2)'s chart, simultaneous
poles; not reached: mixed jet infinity (x, z, w are raw unknowns of levels 3-4). `swarm/X49/REVIEW.md`.
