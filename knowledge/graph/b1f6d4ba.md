+++
id = "b1f6d4ba"
title = "The v_s0 = 0 half of J10 is injective on X41's chart (M75/LEAVES)"
kind = "finite statement"
group = "Q2 symmetric family"
tags = ["AX", "sym"]
status = "partial"
updated = "2026-11-23 05:26 by the cluster-result checker of M75 (Claude Opus 5.5)"
statement = """
Let J10(h0, g0, a) be the linear part along the symmetric jets of qexp's raw conditions of nominal stage <= 10, as J11
of [[a43ac028|Normalized Gamma11 is finite (X41)]]. For every (h0, g0) on X41's chart D = h0 g0 (g0 + 8h0)(g0 +
16h0)(g0 - 2h0)(g0 - 8h0) != 0 and every finite background a, the restriction of J10(h0, g0, a) to the normal columns
other than s0 is injective."""
missing = """
Exactly (over Q): everything but the five points below; the linear criterion of M75 (K77) fails at stage 10 (rank
difference 2), so the route of [[f835a25f|The v_s0 = 0 half of J11 is injective off a curve of X41's chart (M75)]]
does not apply as it stands. Off the chart (the lines g0/h0 = -16, -8, 2, 8 and h0 = 0) not tested at stage 10."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
(a) At (h0, g0) = (3, 5), (1, 6), (-2, 7), (2, 10), (5, -3) no kernel with v_s0 = 0 at any background (Singular std
over Q, all three charts of U, rows of stage <= 10): ACCEPTED (exact, relative to qexp and X41's reduction) ... Since
only stage <= 10 rows are used, this holds for the v_s0 = 0 half of J10 at these points as well (M75 REVIEW, verdict
4)"""
verdict_refs = ["swarm/M75/REVIEW.md#4"]
covers = "the five points (h0, g0) above, every background"
stage = "10"
engines = "X41's reduced rows of stage <= 10, scaled (swarm/M75/iiscaled.py); Singular std over Q"
files = ["swarm/M75/runs/iiscaled_Q_points.txt", "swarm/M75/review/rerun_points.txt"]
depends_on = ["8da8c3b8|qexp", "8940ea6a|Singular"]

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = """
J10's v_s0 = 0 half is injective on the whole chart D != 0 at every background (mod 65521 and 65519): CLAIM (M75
REVIEW, Addendum 2026-11-23); kernels with v_s1 = 0 on the whole chart ... CLAIM (M75 REVIEW, verdict 5 (b))"""
verdict_refs = ["swarm/M75/REVIEW.md#Addendum 2026-11-23", "swarm/M75/REVIEW.md#5"]
stage = "10"
primes = "65521, 65519 (v_s1 != 0); 65521, 65519, 251, 241 (v_s1 = 0)"
engines = "X41's reduced rows of stage <= 10, scaled (swarm/M75/review/leaf_gen.py, swarm/M75/iiscaled.py); msolve -g 1"
note = """
By M75 REVIEW verdict 1 the residual and pivot rows of stage <= k of X41's reduction are the reduction of J_k (k >= 7):
the 23 scaled residual rows of stage <= 10 are J10's half. v_s1 != 0: M75/LEAVES leaf 0 (U1 = 1, chart guard, no
phi), UNIT at both primes; v_s1 = 0: charts (0, 1, *) [1] at four primes, (0, 0, *) exact. Implies the chart part of
[[5dcb6653|The v_s0 = 0 half of J11 along the symmetric jets is injective]] (the stage-11 columns are pivoted by
chart units)."""
files = ["rounds/R10/cluster_out/M75_LEAVES/LEAVES_65521_0.txt", "rounds/R10/cluster_out/M75_LEAVES/LEAVES_65519_0.txt",
         "swarm/M75/review/leaf_gen.py", "swarm/M75/runs/iiscaled_charts23.txt"]
requests = ["M75/LEAVES"]
depends_on = ["8da8c3b8|qexp", "cf2727dc|msolve"]
+++
The stage-10 step of the pattern in [[a2ecf21b|The v_s0 = 0 half fails at stage 9 (M75)]]: stage 9 fails on a curve,
stage 10 repairs it on the whole chart (mod p). It removes, on the chart and mod p, the second alternative of the
a7-lowest escape regime along L (`swarm/M75/REVIEW.md` verdict 11, Errors 2): what remains there is I48.
