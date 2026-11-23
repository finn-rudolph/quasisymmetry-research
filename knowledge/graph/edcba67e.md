+++
id = "edcba67e"
title = "Exact-background domination along L at stage 11 (M78 Lemma D)"
kind = "lemma"
group = "Q2 symmetric family"
tags = ["AX", "sym"]
status = "proved"
updated = "2026-11-23 08:59 by the referee of checks without a lane (Claude Opus 5.5)"
statement = """
Let F_i(h0, g0, a, x) be qexp's raw conditions of nominal stage <= 11 with h0, g0, s0 symbolic (87 conditions),
x = (s0, s_j, nr_j, ni_j) the normal and a = (a2, ..., a8) the background variables, and G_i = F_i / s0 =
f_i(a, xi) + s0 N_i(a, xi, s0) after x' = s0 xi for the normals x' other than s0 (f_i: the face rows). (a) Every
monomial a^A x^B of normal degree >= 2 of every F_i has an exact dominator: a monomial a^A x_j of normal degree 1 of
the same F_i, with x_j dividing x^B, whose coefficient is a nonzero polynomial in (h0, g0). (b) Let Z_D be the set of
(h0, g0) at which, for some monomial of (a), the coefficients of all its exact dominators vanish. Along every Puiseux
arc of stage-11 solutions with s0 != 0, s0 -> 0, every x' -> 0, arbitrary backgrounds and (h0, g0) -> (h0*, g0*),
g0* != 0, (h0*, g0*) not in Z_D, every term of s0 N_i has strictly lower order than some term of f_i; hence the
leading form of G_i at the arc's weight is that of f_i, for every i."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
M78: Lemma D ... ACCEPTED (proved; the domination computation exact over Q, relative to qexp) (CHECKS_REVIEW, verdict
7). M78: the failure set ... The complete list has 2964 curves besides g0 = 0 ... exact, ACCEPTED (as a containing
list) (verdict 8)"""
verdict_refs = ["rounds/R10/CHECKS_REVIEW.md#7", "rounds/R10/CHECKS_REVIEW.md#8"]
stage = "11 (also 9, 10 at (3, 5))"
engines = "qexp over Q[h0, g0] (swarm/M78/prior/dominance_sym.py, gcds and factors by python-flint)"
note = """
(a): 116358 nonlinear monomials of 87 conditions, all with an exact dominator; at (3, 5) 116339 of 85 (dominance.py);
the referee's own code (swarm/M78/review/ref_mydom.py) finds none undominated at (7/3, -5), (4, 1), eight at (1, 4).
Z_D lies in 2964 irreducible curves besides g0 = 0 (the factors of the dominator gcds; complete log regenerable,
sha256 in swarm/M78/review/ref_reruns.txt) and a finite set of points (not listed). On Z_D: g0 = 2h0 (13 monomials),
h0 = 0 (9), g0 = 4h0 (8), g0 = 8h0 (7), g0 = 6h0 (4), g0 = 3h0, -8h0 (2), g0 = -6h0 (1); not on it: U24's conic,
g0 = -16h0."""
files = ["swarm/M78/PRIOR_ART.md (item 1, Lemma D; item 2)", "swarm/M78/prior/dominance.py",
         "swarm/M78/prior/dominance_sym.py", "swarm/M78/prior/dominance_runs.txt", "swarm/M78/review/ref_reruns.txt",
         "swarm/M78/review/ref_mydom.py"]
depends_on = ["8da8c3b8|qexp", "e6534b44|python-flint"]
+++
Consequences (CHECKS_REVIEW verdict 9): in qexp's raw coordinates the generator-level leading systems along L with the
quadratic and higher terms are the face leading systems at every admissible weight off Z_D, so adding N to a
leading-system scan changes nothing (I52's method is void), and a raw face cone whose leading system has no torus zero
excludes escape arcs of that weight. Not shown: the same for X41's reduced rows (S, R2, R3, A, B), where M75's classes
live (Errors 2). K78.
