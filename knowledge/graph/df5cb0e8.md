+++
id = "df5cb0e8"
title = "Characteristic-p lemma for symmetric mod-p jet censuses: the artefact locus L_p (M141 referee)"
kind = "lemma"
group = "Near-axis pressure"
tags = ["census", "near-axis", "pressure", "vacuum", "sym"]
status = "proved"
updated = "2026-12-05 21:46 by the record's referee of round 16 (Claude Opus 5.5)"
statement = """
Let X be a vector field over F_p regular at y0, f a function and N_n = (X^n f)(y0) the Hurwitz jets of f along the
orbit of X through y0. If the p-curvature X^[p] = X^p (a derivation in characteristic p) satisfies X^[p](y0) = lam
X(y0), then N_(n+p) = lam N_(n+1) for all n >= 0. Hence a stellarator-symmetric mod-p jet census in d even
coordinates with an m-dimensional odd space contains the locus L_p = {N_0 = N_2 = ... = N_(p-1) = 0, X^[p](y0)
parallel to X(y0)}, every component of which has dimension >= d - (m - 1) - (p + 1)/2, and census points on algebraic
orbits lie on L_p. Such a census can be decisive (L_p expected empty) only for p > 2(d - m) + 1."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
Characteristic-p lemma (referee, new; replaces main finding 1's mechanism). Statement. Let X be a vector field regular
at y0 over F_p (here the reduced field, regular where k0 T0 != 0), f a function, and N_n = (X^n f)(y0), the Hurwitz
jets of f along the orbit. If X^[p](y0) = lam X(y0), then N_(n+p) = lam N_(n+1) for all n >= 0. ... Grade: ACCEPTED
(written proof plus checks; the parallelism at the survivors is a CLAIM per prime, exact mod p) (M141 REVIEW,
verdict 3)"""
verdict_refs = ["swarm/M141/REVIEW.md#3"]
note = """
The referee's own lemma, graded ACCEPTED in the review (verdict 3; Important 1; Relation to the graph), with a written
proof: Z = X^[p] - lam X commutes with X and vanishes at y0, so it vanishes along the Hurwitz orbit. Corollary: on Fix
the even conditions of order < p suffice; parallelism of two vectors in the m-dimensional odd space is m - 1
conditions. Checks: the identity at all 55 parallel points among 20,000 random points mod 7 (n <= 33), failing at 200
of 200 non-parallel controls; generic Jacobian rank 12 at random points mod 7 and 13. For M141's chart (d = 12, m = 4)
L_p has dimension >= (17 - p)/2: 5, 3, 2 at p = 7, 11, 13 (the census's tangent dimensions), expected 0 at 17, expected
empty from p = 19 on."""
files = ["swarm/M141/REVIEW.md (Important 1, verdict 3)", "swarm/M141/review/pcurv.py",
         "swarm/M141/review/pcurv_identity.py", "swarm/M141/review/pcurv_identity_p7.txt",
         "swarm/M141/review/pcurv_p13.txt", "swarm/M141/review/pcurv_p11.txt", "swarm/M141/review/generic_rank.py",
         "swarm/M141/review/generic_rank_p7.txt", "swarm/M141/review/generic_rank_p13.txt"]
+++
- Use: survivors of a mod-p census off L_p (X^[p](y0) not parallel to X(y0)) are the candidates; a one-line classifier
  by the p-th jets. Applies to every mod-p jet census in the project (pressure, vacuum, level 5); every census brief
  should state d, m and the decisive prime (M141 REVIEW, Tools; Next steps 5). M132's vacuum census (8 coordinates,
  p >= 13) is consistent with it (M141 REVIEW, open question 5).
- First use: [[3fc450df|Pressure census, levels <= 4: are the non-Killing symmetric germs X31's family and
  the helical family? (M141)]].
- Open (M141 REVIEW, open question 4): is every survivor either on L_p or the reduction of a genuine point (a
  converse)? Genuine families with transcendental orbits would lie off L_p.
