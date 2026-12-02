+++
id = "5adf6cb4"
title = "Boundary of W11ALL's lift at 65521: charts and edge orders (M93)"
kind = "side result"
group = "(AX)(i)"
tags = ["AX", "vacuum", "cert"]
status = "open"
updated = "2026-12-01 22:16 by the record's referee of round 13's close (Claude Opus 5.5)"
statement = """
For W11ALL ((AX)(i) at stage 11 with h0, g0, s0 symbolic, M60's core) at 65521: the fibre boundary at jet infinity
is never empty (57781 weightings at a point of the calibration line, 7501 at a three-parameter point; best P(1;
2,1,3,2,2)); on the calibration line its charts nr3, s1v, nr2, ni2, ni3 have orders 1, 3, 3, 3, 8 with D = 1; the
parameter edges s0, h0, g0 -> 0 at finite core coordinates have orders 8, 4, 3, and single parameters at infinity
are empty; the order-1 chart nr3 has D = 1 on the whole torus."""

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = """
The boundary at jet infinity is never empty (57781 weightings at a point of the calibration line, 7501 at a
three-parameter point; best P(1; 2,1,3,2,2)). CLAIM (mod 65521, one engine pair, sample points). ... (T1f) orders on
the calibration line, family form: charts nr3, s1v, nr2, ni2, ni3 of orders 1, 3, 3, 3, 8 with D = 1. CLAIM (mod
65521). ... Parameter edges at finite core coordinates: s0, h0, g0 -> 0 of orders 8, 4, 3; single parameters at
infinity empty. CLAIM (one random line per edge). ... the order-1 chart nr3 has a 24-element basis and tau in Jbar +
tau^2 (D = 1 on the whole torus ...). CLAIM for the first (M93 REVIEW, verdicts 2-5)"""
verdict_refs = ["swarm/M93/REVIEW.md#2-5"]
stage = "11"
primes = "65521"
files = ["swarm/M93/PRIOR_ART.md"]
depends_on = ["8da8c3b8|qexp", "7ec0b7a5|M60's weighted F4", "cf2727dc|msolve", "8940ea6a|Singular"]
+++
Measurements of the lift problem, one prime; nothing closed. Every order >= 3 unit with three parameters was walled by
memory (M93 REVIEW, verdicts 5-6; the s0-edge's plain 380 G rerun too, a job log: `rounds/R12/JOBS.md` 11-27 22:23); the
g0-edge was then taken pointwise ([[00066630|Valuation lemma at the g0-edge of W11ALL above 65521: bounded low jet
(X45)]], [[00f9e6e1|The strata I105 and I104 of W11ALL's g0-edge above 65521 are empty (X48)]], [[420abca6|The stratum A
and M93's finite g0-edge of W11ALL above 65521 are empty (X51)]]). Open strata: [[0ff527cf|(AX)(i) at stage 11 on h0 g0
s0 != 0 (M88)]].
