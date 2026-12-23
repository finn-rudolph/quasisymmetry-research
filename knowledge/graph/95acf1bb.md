+++
id = "95acf1bb"
title = "Literal P5: quadratic-first transport with shear has closed noncircular axes"
kind = "side result"
group = "Fourth-order jets"
tags = ["near-axis", "pressure", "MHS"]
status = "proved"
updated = "2026-12-23 09:18 by the graph merge of round 25 (Claude Opus 5.5)"
statement = """
In the disk of [[b29712d1|Real toroidal-flux disk, transport and ten necessary pressure rows]] with free transform
derivative j_2 and literal P5, take the matched conic K = A + sqrt(A^2-1) cos 2n(l-l_0), sigma = (D log k)/n, tau =
I_2 - n/K, A > 1, and a quadratic pair V(K sigma, K-A) in beta_2. Then P5 holds exactly if F_4(n,A,I_2) = 0, M23's
first fourth-order polynomial, V + j_2 = n(1-2A I_2^2)/4, and j_2 has one stated rational value in (n,A,I_2) with
denominator A^2(3A I_2^2-1). So this is a surface that contains the curves j_2 = 0 and V = 0. For j_2 V != 0 none of
these jets is the truncation of an equilibrium with the same |B| through degree 4."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Sigma (literal P5). ... ACCEPTED (exact, two engines). ... F_q=F_4/n of M23 Thm 7 (M278 REVIEW, verdict 2)"""
verdict_refs = ["swarm/M278/REVIEW.md#Verdicts", "swarm/M278/REVIEW.md#Relation to the graph"]
note = """
X87 engine and the Cartesian disk, with separate pivot orders. The last sentence is [[beddb862|Strict fourth-order
jets: solvability of the next radial equation]]. Not reduced off the conic."""
files = [
  "swarm/M278/result.md (§3.6)",
  "swarm/M278/quad_shear.txt",
  "swarm/M278/cross_check_sigma.txt",
  "swarm/M278/review/sigma_x162.txt",
]
depends_on = [
  "b29712d1|Real toroidal-flux disk, transport and ten necessary pressure rows",
  "beddb862|Strict fourth-order jets: solvability of the next radial equation",
]

[[evidence]]
level = "numerical"
grade = "ACCEPTED"
verdict = """
Closed embedded member of Sigma. A=1.92060739413504156..., v=0.47201723129682578..., n=0.81357769253370827...; 3
periods, w_0=3/2, meeting angle 2 pi/3. ... ACCEPTED as numerical (to 10^-30, nondegenerate root) (M278 REVIEW,
verdict 3)"""
verdict_refs = ["swarm/M278/REVIEW.md#Verdicts", "swarm/M278/REVIEW.md#Relation to the graph"]
covers = """
A closed embedded noncircular axis on the surface, v = I_2/n, with p_psi(0) = 0.2517 and j_2 V != 0."""
note = """
Two independent integrations. No interval certificate."""
files = [
  "swarm/M278/sigma_closed_hp.txt",
  "swarm/M278/review/closure_mine.txt",
  "swarm/M278/review/embedded_mine.txt",
]
+++
Literal fourth order therefore does not force a circular axis. Statements such as "P5 forces axisymmetry up to
arithmetic exceptions" need the strict notion of [[beddb862|Strict fourth-order jets: solvability of the next radial
equation]] or zero transform derivatives.

Open: does the surface contain closed axes with p_psi(0) = 0 (M278 REVIEW, open question 5)?
