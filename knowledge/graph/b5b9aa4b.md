+++
id = "b5b9aa4b"
title = "E_T(R) at the wall g = 0: two kinds of ends (M94)"
kind = "side result"
group = "Q2 E_T"
tags = ["AX", "real", "num"]
status = "open"
updated = "2026-11-27 16:35 by the graph cleanup agent of round 11's close (Claude Opus 5.5)"
statement = """
Of the 70 half-arcs of M81/ARCS whose kernel-form point stays bounded as g -> 0 (M94's prior-art check), re-tracked
to the wall g = 0: on 21 (19 distinct ends) the low jet (levels 3-5 of M40's model) converges to the low part of a
real (AX0) stage-9 jet with s != 0, and the stage-9 jet escapes along k0 at order 1/g (class 1); on 28 (26 distinct
ends) the low jet converges to a point that is not such a low part, and the jet escapes at order 1/g^2 along k0 and
1/g along k1 (class 2); on one the order is 3 (e5_1 escapes too); 20 are unresolved (k0, k1:
[[68342c39|Shear chain of M40's stage-9 model at g = 0 (M94)]]). In the jet normalisation, F1..F4 (M63) tend to
finite non-zero limits on both classes, and F5 has a simple pole on classes 2 and 3 and a finite limit on class 1."""

[[evidence]]
level = "numerical"
grade = "CLAIM"
verdict = """
What escapes ... ACCEPTED as numerical (float64), and now explained quantitatively (verdict 7); The classification
of the 70 half-arcs ... CLAIM (numerical); the counts need correcting (verdict 8); "In the jet model F1..F4 stay finite
and non-zero; F5 has a simple pole on classes 2, 3": numerical (arb midpoints, 300 bits) (verdict 10) (M94 REVIEW)"""
verdict_refs = ["swarm/M94/REVIEW.md#7-8", "swarm/M94/REVIEW.md#10"]
engines = """
M81's tracker (float64) and M79's lift Model56; the (AX0) defect delta (classify2.py); jetF.py (arb midpoints, 300
bits); the prior-art check's escape exponents and core[17] slopes (an independent observable, same tracker)"""
note = """
Classes by the defect delta of the (AX0) stage-9 system at the arc point's low jet (slope 1 in |g|: class 1; slope 0:
class 2) over 2e-6 < |g| < 2e-3; the prior check's escape exponent of |y| (1.51-2.63 on all 28 class 2) and core[17]'s
slope (about 0 on class 2, about 1 on class 1) agree on every resolved half-arc. Counts corrected by the referee:
45067- and 42487- stop at |g| = 1.8e-3 (tracker stepfail) and are unresolved; 60558- is class 2. F_i: five arcs (two
class 2, two class 1, one class 3) at |g| = 1e-2..1e-5, and 17 class-1 half-arcs (16 ends) at |g| ~ 1e-4; at
50437+ F4 does converge: 1.383 on the arc extrapolated to g = 0, 1.385 at the (AX0) jet of the end (M94's referee's
1.617 was the (AX0) jet over the last point's h; M99 REVIEW, Errors 2; 53478+ not rerun). The escape vectors are those
of [[ec538089|Escape of the stage-9 jet at the wall g = 0, (N) automatic on h s kappa_6 != 0 (M94, X52)]] to 3-4
digits on four class-2 arcs. Scope: half-arcs of M81/ARCS through the certified points over h = 1, not E_T(R) as a
whole."""
files = ["swarm/M94/result.md (Sec. 1-4)", "swarm/M94/jetorders_7.txt", "swarm/M94/classify2_70.txt",
         "swarm/M94/jetF_75293_minus_400.txt", "swarm/M94/jetF_63876_minus_400.txt", "swarm/M94/jetF_class1.txt",
         "swarm/M94/prior/gedge_classify_cl.txt", "swarm/M94/review/ref_classify2_sample12.txt",
         "swarm/M94/review/ref_trackend.txt", "swarm/M94/review/ref_lead.txt", "swarm/M94/review/ref_jetF_50437p.txt",
         "swarm/M94/review/ref_jetF_75293m_rerun.txt"]
depends_on = ["388e24d8|M40's engine", "e6534b44|python-flint"]
checked_by = ["73a41666|CORE10"]

[[evidence]]
level = "numerical"
grade = "CLAIM"
verdict = """
The first-order footprint of the chain is one read row ... Numerical, ACCEPTED as numerical (verdict 2); the residue
formula, class 2 ... numerical as a measurement (verdict 3); class 1 ... Numerical, ACCEPTED as numerical (verdict 4)
(M99 REVIEW)"""
verdict_refs = ["swarm/M99/REVIEW.md#2-4"]
covers = """
F5's simple pole at two class-2 ends (75293-, 24712+) and the limits F_i -> F_i(y0) (i <= 5, F5 with its c' term) at
two class-1 ends (52560-, 50437+), extrapolated to g = 0, with the (AX0) jet y0 followed to the end"""
stage = "10 (functionals) on stage-9 jets"
engines = "M94's tracker, lift and jetF.Jet9 (arb midpoints, 300 bits); the exact chain vector k(g) of 68342c39"
note = """
The residue and the class-1 limit as formulas: [[d6cc5cff|F5 at the wall g = 0 of E_T(R): residue 2240 h s rho C
on class 2, F5(y0) + 2240 h s rho c' on class 1 (M99)]]."""
files = ["swarm/M99/review/ref99_res.py", "swarm/M99/review/ref99_res_75293_minus.txt",
         "swarm/M99/review/ref99_res_24712_plus.txt", "swarm/M99/review/ref99_res_52560_minus.txt",
         "swarm/M99/review/ref99_res_50437_plus.txt"]
depends_on = ["388e24d8|M40's engine", "e6534b44|python-flint"]
+++
- Reading (heuristic): the ends are the boundary pieces D1 = {(AX0) stage-9 jet} x {c' = lim g e7_1} and D2 = the
  14-of-15 points (`swarm/M94/result.md` Sec. 1.5); small rows near g = 0 are CORE10's factor
  ([[9c93afb9|CORE10's rows carry the factor g h^a s^b (M94)]]), not near-failures.
- Class-1 ends are real (AX0) stage-9 jets: [[6aa2ca0d|(AX0)(i) fails at stage 9 (exceptional curve)]].
- Near-failures of (i) at this wall reduce to Z_0 (a common zero of F1..F4 on (AX0)'s stage-9 jets) where
  h s kappa_6 P5 != 0: [[bb37a100|Z_0 excludes near-failures of (i) at the wall g = 0 on h s kappa_6 P5 != 0, without
  (N) (M94, M97)]].
- Class-1 ends, odd sector (R11 U37; numerical, M103 REVIEW verdict 8): M96's S along the arc tends to S(y0 + t k1),
  t = -30 c'/kappa_6, not to S(y0) (k0 moves M on row 500 only, k1 off Z). Two kinds: (1, -1) in Pi of that limit
  with q + 4hs != 0 at y0 (52560-, 29225+), or y0 in V = {q + 4hs = 0} with v -> 0 like g (50437-, 73837-: M97's
  q + 4hs ~ 1e-5 there). Pi along the arc and Pi of the limit agree to 0.005 degrees at |g| ~ 1e-4 (73837-).
