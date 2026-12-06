+++
id = "beca9ab9"
title = "The velocity boundary of the fixed-profile level-5 rows (X88)"
kind = "lemma"
group = "(T) tree"
tags = ["N", "vacuum", "near-axis", "cert"]
status = "proved"
updated = "2026-12-05 21:20 by the graph merge of round 16 (Claude Opus 5.5)"
statement = """
On the fixed-w_0 quotient chart (t, c, d, a, u, v, eta) give a, u, v velocity degree 1 and eta degree 2; s = u + v and
G = (omega_F - 4)/(16 t c d). The velocity-leading field is Dt = -2at, Dc = cu, Dd = dv, Da = -a^2,
Du = G a^2 - a s/4 + eta - u s, Dv = G a^2 - a s/4 - eta - v s, D eta = 5a^2(v - u)/4 + 5 a eta/2 - eta s. At every
position and every complex profile, the zero set at infinity (h = 0) of the fixed Xi_4 row, the seven level-5 rows and
their prolongations is the union of the two smooth conics a = 0, eta = u(u + v) and a = 0, eta = -v(u + v), generically
reduced for every G, and the scheme 3(U + V) = 4G, 2E = U - V, UV = 0 in the chart a = 1 (U, V, E for u, v, eta), of
length 4 on the cover eta = 2w^2. Its Hilbert polynomial on the cover is 4n + 26 at transcendental G and 4n + 30 at
G = 0."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
(VI): velocity-leading field and boundary classification ... The field. The velocity-leading field is (3); with all
profiles symbolic only omega_F enters, through G. Plane a = 0. At every position and profile, the boundary meets a = 0
exactly in the two smooth conics eta = u(u+v) and eta = -v(u+v). ... Grade. ACCEPTED (X88 REVIEW, verdict 6)"""
verdict_refs = ["swarm/X88/REVIEW.md#6. (VI)"]
engines = "X88's raw-row engine; the referee's own engine (all 13 profiles and delta symbolic)"
note = """
Own recomputation: the seven velocity-leading parts with all profiles symbolic; the first face at a = 0; all 24 faces
vanish on both conics; the ideal equality in the chart a = 1 for all 24 forms and for the 8 order-zero forms;
reducedness by the linear coefficient 4 and X88's G-free normal minors -124416 and 497664 (rerun). It certifies X75's
velocity inputs to X78 (velocity-leading field and boundary classification) in characteristic 0."""
files = ["swarm/X88/proof.md (Sec. 3)", "swarm/X88/boundary.py", "swarm/X88/review/own_hilb_boundary.txt"]
depends_on = [
  "64f35a61|M126's near-axis hierarchy, levels <= 4 (vacuum, strong-QS form)",
  "c0286807|Level-5 near-axis rows: M126's engine with the quintupole (X73's export res_L45.json)",
  "8940ea6a|Singular",
]
+++
Used by [[bd5c8b3e|dim S <= 3 and degree <= 23 for a fixed-profile level-5 invariant variety (X88)]] and by X78's
generic-position reduction [[5d4db2d5|A level-5 invariant threefold dominates the positions; p >= 1 at its generic
position prime (X78)]] (the conics for p > 1).
