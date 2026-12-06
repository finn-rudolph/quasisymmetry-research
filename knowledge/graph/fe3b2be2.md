+++
id = "fe3b2be2"
title = "Z_5^sigma: does the order-5 equation vanish at a point of Z_4^sigma? (M140)"
kind = "open question"
group = "(R4), (R5)"
tags = ["N", "vacuum", "near-axis", "sym"]
status = "open"
updated = "2026-12-05 22:25 by the graph merge of round 16 (Claude Opus 5.5)"
statement = """
(M140 REVIEW, open question 2.) Does the ninth (order-5) equation vanish at any point of Z_4^sigma, the real and complex
points of Z_4 on the symmetric stratum of [[c1e7083a|The symmetric stratum is an excess component of the level-5 loci
Z'_J (M140)]] (8 equations in 8 unknowns, the constants free)? No gives the symmetric part of (E_5) and (D_5) of
[[73fb89f3|Finite uniform forms of (N), (T), (R5) on the guarded level-5 chart (M140)]], and the guarded part of the
stratum S_1 of [[e4580e3d|(R5_sigma) at a symmetry point, by the order of stationarity of the slope (M136)]]."""

[[evidence]]
level = "heuristic"
grade = "none"
verdict = """
Heuristic and numerical results ... No real point of Z_4 off sigma; no real point of Z_5 or Z_6 (least-squares floors
1e-5 .. 1e-2); ... complex Z_4^sigma: 91 distinct points up to conjugation, the ninth equation >= 8.6e-6 at all ... All
heuristic, as the lane labels them (M140 REVIEW, verdict 8)"""
verdict_refs = ["swarm/M140/REVIEW.md#8"]
note = """
The census is far from complete (two repeats in 93 finds). At two real points far out in the constants the ninth
equation is small (1.6e-6, 1.4e-5 in the referee's scaling; M140 REVIEW, open question 3)."""
files = ["swarm/M140/lane/runs/sym4c_census.txt", "swarm/M140/lane/runs/sym5_from4.txt"]
+++
Route: enumerate Z_4^sigma completely by monodromy with a trace test, certify each point and evaluate the ninth
equation (half a day on the workstation; M140 REVIEW, Next steps 1).
