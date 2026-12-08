+++
id = "d5aef20e"
title = "Level 5 as rational first integrals of the level-<=4 flow X (X73)"
kind = "lemma"
group = "(N) structure"
tags = ["N", "vacuum", "near-axis"]
status = "proved"
updated = "2026-12-07 22:40 by the graph merge of round 18 (Claude Opus 5.5)"
statement = """
On M126's chart K Kb Q Qb w_0 != 0, with a = g/K, b = gb/Kb and D(a) D(b) != 0, the five level-5 constants are
rational functions of the state of the field X of [[7f4c1a9f|Levels <= 4: a flow on 9 dimensions with one conserved
function (M126 Prop. 7.1)]]: M (the third derivatives of log w) and L (h_FFFF). The seven level-5 rows have
coefficient rank 3 + 1_{Da != 0} + 1_{Db != 0} in the five new constants, and they are consistent where Da Db != 0;
along an X-orbit in that set, levels <= 5 hold iff Phi = (w_0, Xi_4, M, L) is constant. Every moving real orbit has a
subarc in that set."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Cubic recovery and the compatibility lemma ... along an X-orbit in that set, levels <= 5 <=> Phi = (w_0, Xi_4, M, L)
constant. ... ACCEPTED (proof read line by line; inputs confirmed by verdict 0) (X73 REVIEW, verdict 1); Stationary
slope (one_slope.md). Real and complex case ACCEPTED (verdict 2, addendum 2026-12-05: "Verdict 2, complex case:
accepted in outline -> ACCEPTED")"""
verdict_refs = ["swarm/X73/REVIEW.md#1", "swarm/X73/REVIEW.md#2", "swarm/X73/REVIEW.md#Addendum 2026-12-05"]
note = """
The proof uses the vacuum identity {F, R} = B(E) - h_G E + w_G R (from M126 Prop. 2.2 and div B = 0), re-derived by
the referee; `compatibility_check.py` reproduces ranks 3, 4, 4, 5 on the four strata. Level exact, not proved: it
rests on 7f4c1a9f and the exported rows. The complex case of the stationary slope is ACCEPTED (X73 REVIEW verdict 2
and its 2026-12-05 addendum: own exact model-curve faces, review/late/os_faces.txt)."""
files = ["swarm/X73/fibers.md (Lemma 1)", "swarm/X73/one_slope.md", "swarm/X73/compatibility_check.py",
         "swarm/X73/compatibility_check.txt", "swarm/X73/review/os_indep.txt", "swarm/X73/review/late/os_faces.txt"]
depends_on = [
  "7f4c1a9f|Levels <= 4: a flow on 9 dimensions with one conserved function (M126 Prop. 7.1)",
  "c0286807|Level-5 near-axis rows: M126's engine with the quintupole (X73's export res_L45.json)",
  "5dc10038|A stationary metric slope forces constant data (X73 one-slope)",
]
+++
Refines [[7f4c1a9f|Levels <= 4: a flow on 9 dimensions with one conserved function (M126 Prop. 7.1)]]: level 5 adds
first integrals of X; the same argument should make every level n >= 5 add rational first integrals (X73 REVIEW,
Tools; M126 Remark 5.2 structurally). The question it reduces to: (R5) ([[4033d044|(R5): non-Killing solutions of
levels <= 5 (X73, M132)]]).
At a symmetry point of a stellarator-symmetric solution the rank formula refines: the first independent W12 row is at
the order of stationarity of a ([[e4580e3d|(R5_sigma) at a symmetry point, by the order of stationarity of the slope
(M136)]], (i)).
- The stationary-slope theorem used for "every moving orbit has a subarc with Da Db != 0" is its own fact:
  [[5dc10038|A stationary metric slope forces constant data (X73 one-slope)]]. The genuine-row form of the
  compatibility lemma: [[9229f3d5|Genuine rows of the near-axis hierarchy, levels 3-5 (M145 Theorem (H'))]].
- On the route of (N) only as the form of the statements of [[a282cf5c|(T) at h_F != 0]] and [[0e11e0c0|No invariant
  surface at h_F != 0 (X84)]] (round 18 strategy, Fig. 1); the rest is off the route.
