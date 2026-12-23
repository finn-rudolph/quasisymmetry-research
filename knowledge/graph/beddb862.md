+++
id = "beddb862"
title = "Strict fourth-order jets: solvability of the next radial equation"
kind = "lemma"
group = "Fourth-order jets"
tags = ["near-axis", "pressure", "MHS"]
status = "proved"
updated = "2026-12-23 09:22 by the record's referee of round 25 (Claude Opus 5.5)"
statement = """
In the disk of [[b29712d1|Real toroidal-flux disk, transport and ten necessary pressure rows]] with n != 0 let k > 0
be periodic and let the P5 rows hold with |B| independent of l through degree 4 and beta through degree 3, transform
w/g = n + j_2 r^2 + O(r^4) with j_2 free. The degree-4 radial force equation (D + n partial_theta) beta_4 = -j_2 r^2
partial_theta beta_2 + [l-independent terms] has a periodic solution exactly if j_2 H_2 = 0, with H_2 the transported
part of beta_2. If p_psi(0) = 0, the degree-5 equation gives in the same way j_2 H_3 = 0. Both are conditions on the
P5 data alone, and every smooth equilibrium satisfies them."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
(R4). ... the degree-4 radial equation ... has a periodic solution iff j_2 H_2=0 ... If pp=0, the same holds at degree
5 with H_3 (R5_0). This is a condition on P5 data alone. ACCEPTED (proof). (M278 REVIEW, verdict 1)"""
verdict_refs = ["swarm/M278/REVIEW.md#Verdicts", "swarm/M278/REVIEW.md#Relation to the graph"]
files = ["swarm/M278/result.md (§1)"]
+++
Convention (the user, 20 Dec 2026): in this group a fourth-order QS jet is strict, that is P5 together with these two
conditions. Literal counting (embedding and |B| through degree 4, beta through degree 3 and nothing more) is P5 alone,
as in the near-axis literature. The two differ for quadratic-first transport with shear, see [[95acf1bb|Literal P5:
quadratic-first transport with shear has closed noncircular axes]], and at p_psi(0) = 0 for cubic-first transport with
shear.
