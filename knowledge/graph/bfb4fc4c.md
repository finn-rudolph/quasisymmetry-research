+++
id = "bfb4fc4c"
title = "Bundle form: a full-profile equilibrium is planar data plus a fibre-periodic metric (X76 Section 4)"
kind = "lemma"
group = "Q4"
tags = ["pressure", "sym", "Q5"]
status = "proved"
updated = "2026-12-23 09:16 by the graph merge of round 25 (Claude Opus 5.5)"
statement = """
In the setting of [[cd3e43ce|Period normalization: a free circle action and the profile identity D = (1/tau) d(tau C)/dp
(X76)]] with the one system, choose a section with fibre angle t of period 2 pi, so that K = d_t, the volume form is mu
= dt ^ omega, B = b + v d_t and B^flat = a + F dt with base data. Then on the quotient i_b omega = -d Psi and da = -(P'
+ F' v) omega, and the Euclidean metric g satisfies vol_g = dt ^ omega and g(B, .) = a + F dt. Conversely, base data
with these two equations and P' != 0, together with any positive fibre-periodic metric g with these two properties, give
an exact solution of the one system for g. K is Killing iff g is t-independent; the strain S = (1/2) L_K g has S(B, .) =
0 and tr S = 0, so only the conformal class of g on ker B^flat can depend on t, and the fibre-averaged metric has volume
>= mu with equality iff K is Killing."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
Reduction to the quotient ... (4): i_K mu = pi^* omega, i_b omega = -dPsi, volume = 2 pi x base area; the fibre return
angle Delta; (6) da = -(P' + F' v) omega; (7) vol_g = dt ^ omega, g(B, .) = a + F dt; converse: base data with (6) and
any positive metric with (7) give an exact solution of the one system for that metric. ACCEPTED (re-derived in forms
...) (X76 REVIEW, verdict 8); Strain and averaging ... ACCEPTED (read; S(B, .) = 0 is the graph's strong-QS condition
S_u B = 0) (verdict 9)"""
verdict_refs = ["swarm/X76/REVIEW.md#8-9"]
note = """
For the physical problem g must also be the pullback of the Euclidean metric by a single-valued embedding (flatness is
the local necessary condition; monodromy and injectivity matter). The closed-line qualification ((8): without the
profile D, the fibre average of B^flat satisfies the same base equations and the remainder is h d Psi with B(h) = 0 and
mean zero) is accepted in outline (verdict 8)."""
files = ["swarm/X76/lane/result.md"]
depends_on = [
  "cd3e43ce|Period normalization: a free circle action and the profile identity D = (1/tau) d(tau C)/dp (X76)",
]
+++
- Everything beyond the quotient is that g be Euclidean (flat, embedded); the planar data are unconstrained. The
  pressure analogue of the Riemannian strong-QS model of [[3ce08a68|Scalar Bochner is not enough: positive-definite
  curved QS tubes with h_F < 0 (X65)]]. K Killing iff a Euclidean symmetry (X76 verdict 10, known in substance:
  [[ce977e39|A magnetic symmetry forces u = fK on the rank-two stratum, Killing if K.B is nonzero]], [[46c1e2cb|Frame
  symmetries of B/|B| on nested tori are multiples of u (M14 Lemma F)]]).
- Which part of flatness forces the fibre loop (the t-dependence of the conformal class, a closed loop in the
  hyperbolic plane) constant (X76 REVIEW, open question 1)? X77's answer: with area preservation, the two flux-normal
  Codazzi equations do: [[6628b8e7|Torus-area criterion for the symmetry of a full-profile equilibrium (X77)]]; the
  flatness system reduces by Bianchi: [[8c538d6a|Bianchi reductions of the flatness system in the bundle form (X77)]].
