+++
id = "7a3db9fc"
title = "The level-5 locus Z(kappa) is a fibre of a rank-6 profile map, a curve off codimension 2 (M163 Theorem B)"
kind = "side result"
group = "Z(kappa)"
tags = ["N", "vacuum", "near-axis"]
status = "proved"
updated = "2026-12-09 by the graph merge of round 19 (Claude Opus 5.5)"
statement = """
On X88's chart U = {t c d != 0} with the field D and the eight fixed-profile rows R_0..R_7 of [[d25aee00|X88's raw-row
field D and the eight fixed-profile rows are Laurent in t, c, d (X88 §1)]], fix the lower constants with delta != 0;
Z(kappa) = V(R_0, ..., R_7) at the fourteen constants kappa, b = a + delta t. Then det A = -delta^8 t^-2 Da Db, where
A is the coefficient matrix of (m_FFF, m_FFG, m_FGG, m_GGG) in (R_1, R_2, DR_1, DR_2), and on Da Db != 0, Z(kappa) is
the fibre of the profile map Pi = (Xi_4, M, Xi_5) (regular, depending on the lower constants only) over (h_FFF, m,
h_FFFF). The incidence variety {(P, kappa): P in Z(kappa)} is irreducible of dimension 15 and dominates the fourteen
constants, and Pi has generic rank 6. The set E_0 of kappa at which Z(kappa) has a component of dimension >= 2 lies in
a scaling-stable Zariski-closed set of dimension <= 12; for kappa not in E_0, Z(kappa) is empty or a curve, and (T)
holds there by dimension."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Theorem B.1 (profile map). det A = -delta^8 t^-2 Da Db. On U^o = {Da Db != 0}, Z(kappa) is the fibre of Pi = (Xi_4;
M; Xi_5) over (h_FFF; m; h_FFFF). Grade: ACCEPTED (exact; reproduced) (M163 REVIEW, verdict 2); Theorem B.2-B.4
(count; exceptional set). The incidence variety Z is irreducible of dimension 15 and dominates C^14, and Pi has
generic rank 6. E_0 = {kappa: Z(kappa) has a component of dimension >= 2} lies in a closed, scaling-stable set of
dimension <= 12. For kappa not in E_0, Z(kappa) is empty or a curve, so (T) holds there trivially. I read the proof
line by line. ... Grade: ACCEPTED (exact). Scope: generic constants only. E_0 is not computed ... So B does (T)'s job
at no specified kappa (verdict 3)"""
verdict_refs = ["swarm/M163/REVIEW.md#2-3"]
note = """
Exact rank tests at rational points, the stratification of Da Db = 0, the Krull bound and a Chevalley argument
(dim of the closure of pi(Y) <= dim Y - 2); reproduced by the referee (`work/fibre.py`). General form (no derivation
used): an irreducible incidence variety of dimension N + 1 over C^N with one fibre of one-dimensional Zariski tangent
space has its jumped fibres over a closed set of dimension <= N - 2."""
files = ["swarm/M163/lane/result.md (§1 Theorem B; §3.2)", "swarm/M163/lane/work/fibre.py",
         "swarm/M163/lane/work/out/fibre3.txt", "swarm/M163/review/logs/fibre.txt"]
depends_on = ["d25aee00|X88's raw-row field D and the eight fixed-profile rows are Laurent in t, c, d (X88 §1)"]
+++
- B.1 is X73's cubic recovery [[d5aef20e|Level 5 as rational first integrals of the level-<=4 flow X (X73)]] in chart
  form, with an explicit determinant. Compare [[145cd31a|Level 5: orbits are algebraic off E_6, the upper values have
  dimension <= 4 (X73 Theorem 2, Proposition 3)]] (in outline): a sharper count for (T)'s purpose, about orbits, not
  about Z(kappa) itself.
- E_0 is not computed: for a given kappa (a physical one, say) "kappa not in E_0" is an unperformed elimination.
  Whether E_0 is empty is open (M163 REVIEW, open question 1; M166).
- The readable form of (T) this serves: [[61eecf32|(T*_4): every invariant subvariety of the level-5 locus Z(kappa) is
  stationary, at every delta != 0]]; (N) uses the case tree, not this count.
