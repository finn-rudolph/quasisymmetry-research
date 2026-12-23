+++
id = "ac1f2a5c"
title = "Cubic-first transport with shear at P5 on conics is a curve and two points"
kind = "lemma"
group = "Fourth-order jets"
tags = ["near-axis", "pressure", "MHS"]
status = "proved"
updated = "2026-12-23 09:23 by the record's referee of round 25 (Claude Opus 5.5)"
statement = """
In the disk of [[b29712d1|Real toroidal-flux disk, transport and ten necessary pressure rows]] with free transform
derivative j_2 let K = A + sqrt(A^2-1) cos 2 omega(l-l_0), A > 1, sigma = (D log k)/omega, tau = omega(v-1/K), lambda
= n/omega != 0 of either sign, with no first or second pair and both cubic pairs allowed. If a cubic pair is active,
P5 holds only on the curve Gamma_3, lambda = 2, index one, j_2 = omega(H omega^2-1)/2, H = A v^2+5A+6v, with two
stated polynomial equations F_s = G_s = 0 in (A,v,omega^2), or at two isolated points with lambda = 4/3 and index
three. Gamma_3 contains the geometry of [[ad58b373|The unique real cubic-first P5 geometry never closes]] (j_2 = 0).
Its closure contains the a = 2 geometry of [[3a5e47e5|Complete moving real P5 classification on the particular
branch]] (zero pair). At the two isolated points successive extremal normals are skew, so those axes never close."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Gamma_3 (cubic-first with shear, on conics). ... ACCEPTED (exact, two engines) on the conic ansatz ... Only
(lambda,h)=(2,1) and (4/3,3) carry a cubic first pair. ACCEPTED, with a repaired argument (M278 REVIEW, verdicts 5-8)"""
verdict_refs = ["swarm/M278/REVIEW.md#Verdicts", "swarm/M278/REVIEW.md#Relation to the graph"]
note = """
Numerical inside the ACCEPTED verdicts: the two named geometries are found on Gamma_3 to 12 digits (verdict 6), and
at lambda = 4/3 the real roots are selected after an exact elimination (residuals 1e-33) and the normals are skew by
plain integration (verdict 7), without interval certificates. The other thirteen ratios are excluded one by one, the
rest by the degree in k. Points of Gamma_3 with p_psi(0) = 0 are not strict jets."""
files = [
  "swarm/M278/result.md (§3.3)",
  "swarm/M278/curve.txt",
  "swarm/M278/conic_solve43.txt",
  "swarm/M278/cross_check_43.txt",
  "swarm/M278/review/conic_x162_2_13.txt",
  "swarm/M278/review/compare_gs.txt",
  "swarm/M278/review/check43.txt",
  "swarm/M278/review/closure_mine.txt",
]
depends_on = ["b29712d1|Real toroidal-flux disk, transport and ten necessary pressure rows"]
+++
