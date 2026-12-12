+++
id = "beca9ab9"
title = "The velocity boundary of the fixed-profile level-5 rows (X88)"
kind = "lemma"
group = "(T) tree"
tags = ["N", "vacuum", "near-axis", "cert"]
status = "proved"
updated = "2026-12-11 by the graph merge of round 20 (Claude Opus 5.5)"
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

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
(K3) and the velocity boundary for rows 0-8 (result.md §3, n0/boundary9.py). Statement. On a = 0 the top of row 0 is
16(us-eta)(eta+vs), and rows 0-8 vanish on both conics. In the chart a = 1 the tops of rows 0-8 generate exactly
(3(U+V)-4G, 2E-(U-V), UV) in Q[U,V,E,G]. So the reduced boundary is that of the 24 rows, at every position and every
G. Grade: ACCEPTED (exact), re-derived on the second exporter (M160 REVIEW, verdict 3)"""
verdict_refs = ["swarm/M160/REVIEW.md#3. (K3)"]
covers = "the zero set and the chart a = 1 ideal with rows 0-8 (6H03, W12/i, W21/i to derivative order 2) only"
note = """
The Hilbert polynomials change to 4n + 28 (G != 0) and 4n + 32 (G = 0) for rows 0-8 (CLAIM, mod 32003, brief and
referee; not used). At (3,5) 4n + 32 is equivalent to the Hilbert polynomial 4n + 74 of the 9-row state limit (M165
REVIEW verdict 5)."""
files = ["swarm/M160/n0/boundary9.py", "swarm/M160/n0/boundary9.txt"]
depends_on = [
  "64f35a61|M126's near-axis hierarchy, levels <= 4 (vacuum, strong-QS form)",
  "c0286807|Level-5 near-axis rows: M126's engine with the quintupole (X73's export res_L45.json)",
  "8940ea6a|Singular",
]
+++
Used by [[bd5c8b3e|dim S <= 3 and degree <= 23 for a fixed-profile level-5 invariant variety (X88)]] and by X78's
generic-position reduction [[5d4db2d5|A level-5 invariant threefold dominates the positions; p >= 1 at its generic
position prime (X78)]] (the conics for p > 1).
- The velocity-top layer, read in X89's radial grading (M159 REVIEW verdict 1, ACCEPTED, exact, two exporters, all
  profiles): every row's top is t^nu c d f(a, u, v, eta, G) with a^(2j) dividing the G^j part. The next velocity layer
  contains only omega_F, k = 2 l_FG + omega_F omega_G, omega_G, l_GG and h_F omega_G, with k only in 6H03 and its two
  derivatives (rows 0-2) (M162 REVIEW verdicts 1.6-1.7, ACCEPTED, exact, three exports; that the tops depend on the
  profile only through G is not new). G's numerator omega_F - 4 is C3's |g|^2 coefficient: [[556a6c5b|The 4 in omega_F
  = 4 comes from C3 at Q = 0: 5 - 1/2 - 1/2 (M162 Prop. 4)]]. The radial depths: [[0d40f6e8|Radial depths of X89's rows:
  depth 0 profile-free, constants at fixed depths (M159, M162)]].
- Lean: `QS.VelocityBoundary` (register source this fact, N_proof_nodes §4 (R5), M160 REVIEW 3, M165 Lemma 4; light,
  frozen 9 Dec, `swarm/X95/REVIEW.md`) proved, kernel-checked (X112 REVIEW §8: `VelocityBoundary`, commit f94c429,
  check passed); the guard delta h_F != 0 is unused in parts (ii) and (iii) (X112 REVIEW §5).
