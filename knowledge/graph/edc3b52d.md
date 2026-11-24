+++
id = "edc3b52d"
title = "E_T's component through M65's jet meets h = 1 in >= 183889 points (M79)"
kind = "side result"
group = "Q2 E_T"
tags = ["AX", "num"]
status = "open"
updated = "2026-11-24 16:57 by the graph cleanup agent of round 10's close (Claude Opus 5.5)"
statement = """
The irreducible component over C of E_T (M40's model) through M65's certified real E_T jet over (1, 2.98762817...,
1.15386001...) (the point of 45dd7b17) meets the plane h = 1 in at least 183889 distinct points."""

[[evidence]]
level = "numerical"
grade = "accepted in outline"
verdict = """
(a) D_h >= 183889 ... ACCEPTED (numerical) as a lower bound on the number of points of E_T over h = 1; for the
component through M65's jet accepted in outline (numerical) (M79 REVIEW, verdict 1; verdict 3)"""
verdict_refs = ["swarm/M79/REVIEW.md#1", "swarm/M79/REVIEW.md#3"]
note = """
Numerical monodromy of E_T -> h-line in M70's 11 x 11 kernel form (float64), local runs and the cluster request
M79/ORBIT (its outputs as M79 merged them): 183952 distinct points (closest pair at scaled distance 2.9e-3, closed under
conjugation), 183889 re-verified (residual <= 1e-14 relative to the term scale, scaled condition < 1e13); recount by
the referee's code. Membership in E_T: 5240 uniform random points certified exactly by the referee, none failed
([[902f1626|E_T has more than 10^4 points over h = 1 (M79)]]). The component: every point ends a recorded chain of
continuations from M65's jet; 18 of 40 random edges re-tracked in another system land on the recorded child, the
others took detours in one tracker or failed in the referee's, none contradicts; no loop sends two points to one in
seed 13's final run (356854 tasks); 54193 points were reached by two or more independent runs. Size (heuristic):
pooled overlaps 2.3e5, one orbit's saturation 2.5e5, both rising with the
sample; no upper bound."""
files = ["swarm/M79/result.md (Sec. 0, 2, 3)", "swarm/M79/final_merge.txt", "swarm/M79/verify_union_final.txt",
         "swarm/M79/review/ref_merge.txt", "swarm/M79/review/ref_multi.txt", "swarm/M79/review/ref_track_edges.txt",
         "swarm/M79/review/ref_edges_det.txt", "swarm/M79/review/ref_track_diag.txt",
         "swarm/M79/review/ref_collisions.txt"]
requests = ["M79/ORBIT"]
depends_on = ["176699ef|Even core EC9 and K45 for Pi (M70)", "e5f61417|Odd core N of M40's model (M70)",
              "388e24d8|M40's engine"]
+++
- Exact part: [[902f1626|E_T has more than 10^4 points over h = 1 (M79)]]. Route 1 of the round-10 panel (one
  section h = c lifted along h, 7-30 core-min a point) would cost 2e4-9e4 core-h on this component alone. Other
  components of E_T: no complex start point is known.
