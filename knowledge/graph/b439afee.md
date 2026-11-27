+++
id = "b439afee"
title = "Stage 10 excludes the 1464 certified real E_T jets over h = 1 (M81)"
kind = "finite statement"
group = "Q2 E_T"
tags = ["AX", "real", "cert"]
status = "proved"
supersedes = ["9ce2c912|Stage 10 excludes the 1237 certified real E_T jets over h = 1 (M81)"]
updated = "2026-11-27 16:37 by the graph cleanup agent of round 11's close (Claude Opus 5.5)"
statement = """
At each of the 1464 real points of E_T over h = 1 of [[9afce359|E_T(R) meets h = 1 in at least 1464 points, 572 in
D_ell (M79, M81)]] (572 of them in D_ell), the CORE10 stage-9 point with nr2 = q/2, ni2 = -r/2 exists and the five
informative stage-10 rows core[8], core[5], core[9], core[6], core[17] are all non-zero there: stage 10 excludes each
of these real jets. On the points in D_ell each row takes both signs, and all 32 sign patterns of the five rows
occur."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Stage 10 excludes all 1464 certified real points of E_T over h = 1 ... ACCEPTED (exact, computer-assisted), relative
to M40's engine through M56's Q-model, CORE10 and the identification of the CORE10 point by (nr2, ni2) = (q/2,
-r/2): the standard of 13aaadad and 9ce2c912 (M81 REVIEW, cluster-result check, verdict C2)"""
verdict_refs = ["swarm/M81/REVIEW.md#Cluster-result check of M81/ARCS"]
stage = "10"
engines = "CORE10 (referee's FastPoly and Krawczyk at all 1464; lane's c10.py, arb, at 1237 + 225 of the 227)"
note = """
The 1237 of 9ce2c912 and the 227 new points of 9afce359: at each, the M81 referee's ref81_newpts.work unchanged
(CORE10 candidates by M81's elimination continued in arb; exactly one keeper of (nr2, ni2) at all 227; parametric
Krawczyk on M65's FastPoly with the E_T box as parameter box; the five rows on X x P, all certified; 400 bits, two
at 1000 bits). Second engine: the lane's refine.py (c10.py's own Krawczyk and rows) at 225 of the 227 (its E_T
driver fails at one point near s = 0; one needs the old tangent rule), signs equal at all 225. Identification as in
13aaadad and 9ce2c912 (the CORE10 box's (nr2, ni2) overlap the E_T box's (q/2, -r/2); one keeper among the
candidates; dictionary [[e78f3c05|Identification nr2 = q/2, ni2 = -r/2 (M40's jets and the
line coordinates)]], ACCEPTED (exact) for all s0 (M89 REVIEW verdict 1; E_T jets have s != 0). Ten further real
E_T jets, at the smallest minima of N on the cluster arcs (dyadic h*), are excluded the same way, with certified
N = 1e-12.4 .. 1e-15.0, at the nine minima equal to the float64 arc values within 0.06 decades
(`swarm/M81/review/ref81_newpts_cl.txt`); 23 arc points in all with verdict 5's thirteen."""
files = ["swarm/M81/review/ref81_newpts_cl.py", "swarm/M81/review/ref81_newpts_cl_summary.py",
         "swarm/M81/review/ref81_newpts_cl.txt", "swarm/M81/review/refine_cl.txt",
         "swarm/M81/review/ref81_newpts.py", "swarm/M81/review/ref81_check.py", "swarm/M81/refine.py"]
requests = ["M81/ARCS"]
depends_on = ["9afce359|E_T(R) meets h = 1 in at least 1464 points, 572 in D_ell (M79, M81)", "73a41666|CORE10",
              "388e24d8|M40's engine", "e6534b44|python-flint",
              "e78f3c05|Identification nr2 = q/2, ni2 = -r/2 (M40's jets and the line coordinates)"]

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Stage 10 excludes all 1237 certified real points of E_T over h = 1 ... ACCEPTED (exact, computer-assisted), relative
to M40's engine through M56's Q-model, CORE10 and the identification of the CORE10 point by (nr2, ni2) = (q/2, -r/2):
the standard of 13aaadad, now at 1237 points (M81 REVIEW, verdict 1)"""
verdict_refs = ["swarm/M81/REVIEW.md#1", "swarm/M81/REVIEW.md#2", "swarm/M81/REVIEW.md#4"]
covers = "the 1237 points of 141d5b89 (9ce2c912)"
stage = "10"
engines = "CORE10 (lane: c10.py, arb; referee: M65's FastPoly with the referee's Krawczyk, all 1127 + 110)"
files = ["swarm/M81/result.md (Sec. 1-4)", "swarm/M81/points.py", "swarm/M81/c10.py", "swarm/M81/points_summary.txt",
         "swarm/M81/review/ref81_all.txt", "swarm/M81/review/ref81_sample.txt", "swarm/M81/review/ref81_audit.txt",
         "swarm/M81/review/ref81_newpts.txt"]
depends_on = ["9afce359|E_T(R) meets h = 1 in at least 1464 points, 572 in D_ell (M79, M81)", "73a41666|CORE10",
              "388e24d8|M40's engine", "e6534b44|python-flint",
              "e78f3c05|Identification nr2 = q/2, ni2 = -r/2 (M40's jets and the line coordinates)"]
+++
- Adds the 227 points of the cluster arcs M81/ARCS to the 1237 of the superseded fact. Extends [[13aaadad|Stage 10
  excludes the real E_T jet (M65)]] (M65's jet is point 167796 of M79's 1127, signs + + - + +). For Theorem 1's
  exceptional set ([[30948700|Theorem 1, container form: (AX)(i) replaced by pi(E_T(R))]]) these jets are removed:
  none of them is the stage-9 part of a field's crossing jet.
- A sample of E_T(R), not a decision. The arcs between the points are numerical: along the 2004 cluster half-arcs
  (9.8e6 float64 steps, h in [0.0002, 108]) every row changes sign and no common near-zero of the five rows shows away
  from g s ~ 0 and h ~ 0 (N >= 1e-13.7 where |g|, |s|, |h| > 0.1; N < 1e-14 only at |g| < 0.08 or |s| or |h| < 0.05;
  M81 REVIEW, cluster-result check).
- No row and no product of a row with the signs of g, s, g - 4h + 4s, q, r is sign-definite on the sample (M81 REVIEW
  verdict 4, on the 1237). The rows' size falls with |g| (slope about 2; along the cluster arcs log10 N = -8.8 + 2.0
  log10|g| - 1.0 log10|h|, scatter 1.7 decades): a fit, not a structural law (M81 REVIEW verdict 7;
  `rounds/R10/IDEAS.md` U28).
