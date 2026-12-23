+++
id = "cb049dac"
title = "Uniform fourth-order vacuum residual on isolated tori"
kind = "side result"
group = "Near-axis (round 3)"
tags = ["near-axis", "QS", "vacuum"]
status = "proved"
updated = "2026-12-23 09:13 by the graph merge of round 25 (Claude Opus 5.5)"
statement = """
Fix units, a closed embedded vacuum field line of length bounded above and below, a common embedded normal tube with
positive two-sided bounds on the strength of the curl-free divergence-free field, and transverse linear return trace
in a compact subset of (-2,2) minus {-1}. On three sufficiently close regular invariant tori with 2 psi_i = a^2 t_i
for fixed distinct t_i > 0, each with one simple enclosing curve on every potential-longitude section and smooth
straight angles in this longitude, max_i E_(1,N_i) >= c a^4 uniformly for small a and all integer targets N_i, with E
as in [[365e972e|Finite-order symmetry residual on a regular core]]. No intervening filling is needed. The third
torus may be replaced by the normalized longitudinal derivative RMS of 1/|B| on the axis, and one fixed field admits
a one-torus bound with a field-dependent constant. The same order holds for the off-line strength sup norm, for
angular RMS under common equicontinuity of the scaled section curves, and for the largest off-line complex
coefficient if ||partial_theta z_i||_2 <= C rho_i in regular transverse frames. A filled core of flux pi a^2 within
a C a tube has volume RMS two-term and flux RMS off-line strength lower bounds of order a^4."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
The following analytic results are ACCEPTED within the stated scopes. ... 9. The transverse residual through degree
four cannot vanish identically. The uniform geometric-tube, filled-volume, three-torus, axis plus two, and
fixed-field single-torus bounds follow ... 11. In the nonresonant class the flux RMS of aggregate off-line strength
on a filled core in a Ca tube has the fourth-order lower bound. (X166 REVIEW, Verdicts on symmetry, fields and
sampling, items 7-11; Proposed graph text, Proved, ACCEPTED)"""
verdict_refs = [
  "swarm/X166/REVIEW.md#7-11",
  "swarm/X166/REVIEW.md#Independent check of the uniform vacuum argument",
  "swarm/X166/REVIEW.md#Proposed graph text",
]
note = """
Level exact through the particular vacuum P5 classification (constant geometry is impossible for a closed axis with I
= 0); no first-pair theorem is needed. Constants are unevaluated. Also accepted: the reciprocal-strength trace fit,
reduced returns under compatible sampling, the ten weak area moments allowing trace -1, and the target penalty on a
known section (items 7-10). Partial explanation relevant to 358b7994; it does not identify M13's harmonic, its
exponent or the prefactor in that basin."""
files = [
  "swarm/X166/tracing.md",
  "swarm/X166/strength.md",
  "swarm/X166/area.md",
  "swarm/X166/period.md",
  "swarm/X166/prescreen.md",
  "swarm/X166/target.md",
  "swarm/X166/action.md",
]
depends_on = ["3a5e47e5|Complete moving real P5 classification on the particular branch"]
+++
Two radii: [[1a143520|Two radii for the uniform vacuum residual]]. Relevant to [[358b7994|Exact vacuum fields near
precise QA stall at a near-axis floor (L1, M5, M13)]].

Round 25 (M291 REVIEW, verdicts 7-12). In the version for a filled Boozer disk the sampling step is explicit, with
constant 0.0305 for radii (1/3, 2/3, 1) and 0.0824 at the best choice, and no trace is excluded in vacuum (ACCEPTED).
The remaining constant, the gap of the fourth-order jets, is not explicit. It degenerates only near planar circles,
and as w_0 -> 0 only for N = 0 (ACCEPTED, nonconstructive). An explicit value would follow from
[[0aff3132|Quantitative stability of the vacuum fourth-order classification]] (accepted in outline).
