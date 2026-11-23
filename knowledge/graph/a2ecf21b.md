+++
id = "a2ecf21b"
title = "The v_s0 = 0 half fails at stage 9 (M75)"
kind = "finite statement"
group = "Q2 symmetric family"
tags = ["AX", "sym"]
status = "open"
updated = "2026-11-23 05:26 by the cluster-result checker of M75 (Claude Opus 5.5)"
statement = """
Let J9(h0, g0, a) be the linear part along the symmetric jets of qexp's raw conditions of nominal stage <= 9, as J11 of
[[a43ac028|Normalized Gamma11 is finite (X41)]]. Its restriction to the normal columns other than s0 is not injective
at every finite symmetric jet over X41's chart D != 0: on the line g0 = 6 h0 there are finitely many nonzero values of
1/h0^2 (170 with multiplicity) over each of which some finite background a carries a kernel vector v != 0 with v_s0 =
0."""

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = """
Stage 9 alone fails: on g0 = 6 h0 the stage <= 9 block has a kernel with v_s0 = 0, v_s1 != 0 over a
zero-dimensional set of (1/h0^2, a2..a5) of degree 170 ... CLAIM (two primes, two lines) (M75 REVIEW, verdict 5 (f))"""
verdict_refs = ["swarm/M75/REVIEW.md#5"]
stage = "9"
primes = "65521, 65519 (referee); g0 = 7h0/2: vdim 171 at 65521"
engines = "X41's reduced rows of stage <= 9 (the reduction of J9), scaled; msolve"
note = "Charts U1 = 0 are [1]; at (h0, g0) = (1, 6) the block is injective (X41's left inverse)."
files = ["swarm/M75/iiscaled.py", "swarm/M75/review/stage9_lines.txt", "swarm/M75/NOTES.md (Route 1, item 2)"]
depends_on = ["8da8c3b8|qexp", "cf2727dc|msolve"]
+++
The v_s0 = 0 analogue of U2 (`rounds/R10/IDEAS.md`): stage 9 fails on a curve of (h0, g0), stage 10 repairs it on the
whole chart D != 0, mod p ([[b1f6d4ba|The v_s0 = 0 half of J10 is injective on X41's chart (M75/LEAVES)]]). It matters
for escape along L with a6 the lowest growing background (`swarm/M75/REVIEW.md` verdict 11).
