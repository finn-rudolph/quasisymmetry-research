+++
id = "c4cdbab1"
title = "X51's pole-chart tests at the g0-edge have no point mod 65521 (stratum A)"
kind = "finite statement"
group = "(AX)(i)"
tags = ["AX", "cert"]
status = "open"
updated = "2026-11-27 16:07 by the referee of X51 (Claude Opus 5.5)"
statement = """
Over the algebraic closure of F_65521, with X48's footprints of the EC9 chart at g = 0 (`swarm/X48/i104_sigma.py`) in
the notation of X51 `pole.md` (t = 1/e5_1, Z = g e5_1, P = e5_1 P5; the rows c0 + Z (c11 - u p1) + u P, P eliminated
by the row (9,041)), with h s != 0 and kappa_6 = P5 = 0: (A1) the EC9 rows, these rows and the fifth row's z-slope
C_H^(1) have no common zero with Z != 0; (A2) at Z = 0 they have none with W2 != 0, nor with P != 0; (F) on X48's graph
F at t = Z = 0, with normals (e3_2, e3_3, e4_4, Z) and the pole-chart tangent v = (n_c, n_d, n_r, R): where R != 0 some
4-minor of the three low normal columns and the order-two column along v is non-zero; where R = 0 and n_j != 0
(j = c, d, r) the 366-minor projection of `pole.md` has 150 points, at each of which the normal columns other than j
have rank 3 and rank 4 with the order-two column; on K_inf = {A_1 = D = 0} the three pivots of `pole.md` have no common
zero, and on each pivot chart some quotient L_i is non-zero and the binary quadratic pencil has no projective zero;
(V) on the graphs 4 h^2 + 1 = 0 with e3_3 = 1/8 the five normal columns (h included) have rank 5, and with e3_3 = 3/8
the normal rank is 4 and the order-two augmented rank is 5."""
missing = "a second prime is not needed for the lift at 65521; over Q"

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = """
A1 and A2 units: CLAIM at 65521 (one prime, two engines) (verdict 4); F, the vertical graphs and the rank divisor: the
units and finite algebras CLAIM at 65521 (verdict 5); K_inf: cover, quotient columns and projections CLAIM at 65521
(verdict 6) (X51 REVIEW)"""
verdict_refs = ["swarm/X51/REVIEW.md#4-6"]
stage = "stage 9 and F1..F5 in X45's two-link coordinates, pole chart at t = 0 (residue)"
primes = "65521"
engines = "X48's exact footprints (python-flint); msolve master (exact -g 2 -l 2); Singular 4.4.1"
note = """
(h, s) symbolic throughout (the plane), guards by Rabinowitsch rows of weight 1; 24 decisive inputs lint clean. A1:
15 rows, UNIT (9fcbad7d); A2: basis of 69 (8588f417), UNIT with W2 (61eac00e) and with P (098c82e8). F, R != 0: 821
4-minors, UNIT (464afbaa). Rank divisor: 366 minors and R, guard h s, exact basis of dimension 2 (80e836b0); with n_j
inverted length 150 (a91ff586, f4dfeff8, ac4f5459), msolve parametrization of degree 150, every Galois orbit verified
against the generators (degrees 2, 6, 6, 10, 63, 63), ranks (3, 4) at all 150 points. K_inf (h, e4_2): pivot cover
UNIT (18675b14); per chart quotient column UNIT (e69ba6bc, 74da12da, fabc7d2a) and resultant/3-minor projection
UNIT (1312b71c, cb8941c7, fcd977d5). Verticals: 94 and 226 minors, UNIT at both roots of 4h^2 + 1 (81a58661,
9b0454af, edd8ae60, d60687d6). The referee reran every input (identical hashes) and recomputed with Singular on the
whole plane: A1, A2 with W2, A2 with P, F with R != 0 (UNIT), the K_inf cover, quotient columns and projections (UNIT),
and the three rank-divisor algebras from the 366 minors themselves (vdim 150 each)."""
files = ["swarm/X51/pole.md", "swarm/X51/a_residue.py", "swarm/X51/a1_plane.txt", "swarm/X51/a2_plane.txt",
         "swarm/X51/a2_w2.txt", "swarm/X51/a2_product.txt", "swarm/X51/a_f2.py", "swarm/X51/a_f2_exact.txt",
         "swarm/X51/a_f2_full.txt", "swarm/X51/a_vertical1.txt", "swarm/X51/a_v3.txt", "swarm/X51/a_rank.py",
         "swarm/X51/a_rank_plane.txt", "swarm/X51/a_rank_algebra.py", "swarm/X51/a_rank_algebra0.txt",
         "swarm/X51/a_rank_algebra1.txt", "swarm/X51/a_rank_algebra2.txt", "swarm/X51/a_rank_locus.txt",
         "swarm/X51/a_k_plane.py", "swarm/X51/a_k_cover.txt", "swarm/X51/a_k_project.txt", "swarm/X51/a_k_wall1.txt",
         "swarm/X51/a_k_wall2.txt", "swarm/X51/slice_unit.txt", "swarm/X51/review/ref_reruns.txt",
         "swarm/X51/review/ref_singular_a1_plane.txt", "swarm/X51/review/ref_singular_a2_w2.txt",
         "swarm/X51/review/ref_singular_a2_P.txt", "swarm/X51/review/ref_singular_f2.txt",
         "swarm/X51/review/ref_singular_kinf.txt", "swarm/X51/review/ref_singular_rankdivisor.txt"]
depends_on = ["176699ef|Even core EC9 and K45 for Pi (M70)", "cf2727dc|msolve", "e6534b44|python-flint"]
checked_by = ["8940ea6a|Singular"]
+++
- Assumed by [[420abca6|The stratum A and M93's finite g0-edge of W11ALL above 65521 are empty (X51)]]. Built on X48's
  footprints (the evidence of [[00f9e6e1|The strata I105 and I104 of W11ALL's g0-edge above 65521 are empty (X48)]]).
