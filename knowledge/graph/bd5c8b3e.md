+++
id = "bd5c8b3e"
title = "dim S <= 3 and degree <= 23 for a fixed-profile level-5 invariant variety (X88)"
kind = "lemma"
group = "(T) tree"
tags = ["N", "vacuum", "near-axis", "cert"]
status = "proved"
part_of = "29f45d4d|Restrictions on a transcendental level-5 closure (X75, X78)"
updated = "2026-12-07 22:40 by the graph merge of round 18 (Claude Opus 5.5)"
statement = """
Fix complex lower constants and w_0 != 0. Let S be an irreducible D-invariant subvariety of the fixed-w_0 quotient
chart (t, c, d, a, u, v, eta), t c d != 0, on which the eight fixed-profile rows hold (Xi_4 = h_FFF and the seven
level-5 rows at fixed values; equivalently Phi of [[d5aef20e|Level 5 as rational first integrals of the level-<=4 flow
X (X73)]] constant where it is regular on S), with t not constant on S. Then dim S <= 3. If S dominates the positions
(t, c, d), then [C(S) : C(t, c, d)] <= 23 (<= 21 if omega_F = 4), and so is every ramification index over a
divisorial valuation of C(t, c, d). All complex profiles, h_F = 0 and omega_F = 4 included; no exceptional set."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
(D3): dim S <= 3 ... Scope: all complex profiles, including h_F = 0 and omega_F = 4, with no exceptional set. ...
Grade. ACCEPTED (X88 REVIEW, verdict 1); (I): dim S <= 2 dim B ... Grade. ACCEPTED (elementary) (verdict 2); (III):
no fourfold over a position surface ... Grade. ACCEPTED: the projective argument (verdict 3); (IV): the generic
position fibre is finite ... Grade. ACCEPTED (verdict 4); (V): degree <= 23, or <= 21 if omega_F = 4 ... Grade.
ACCEPTED (verdict 5)"""
verdict_refs = ["swarm/X88/REVIEW.md#1. (D3)", "swarm/X88/REVIEW.md#2. (I)", "swarm/X88/REVIEW.md#3. (III)",
                "swarm/X88/REVIEW.md#4. (IV)", "swarm/X88/REVIEW.md#5. (V)"]
engines = """
X88's raw-row engine (section K = 1); the referee's own engine (section Kb = 1, literal derivatives, Dp ordering, own
Hilbert-series conversion, Macaulay ranks mod 1000003)"""
note = """
Proof: dim S <= 2 dim B (level two and the unit eta^2-coefficient -16 t^2 c d of the fixed Xi_4 row); dim B = 2: the
dense velocity plane projected to infinity meets at most two boundary directions with a != 0 (second proof at level
four, surface.md); dim B = 3: Macaulay ranks are semicontinuous towards the profile-free state limit (Hilbert
polynomial 4n + 72, exact over Q) and the two boundary conics take the whole linear coefficient 4; the degree bound:
2N + P_boundary <= 4n + 72 with P_boundary = 4n + 26 over Q(G) and 4n + 30 at G = 0 ([[beca9ab9|The velocity boundary
of the fixed-profile level-5 rows (X88)]]). Characteristic 0 throughout, no modular transfer. The rows are imposed
directly on S (X88 REVIEW, Errors: the form the graph should state). X75's mod-p numbers agree."""
files = ["swarm/X88/proof.md", "swarm/X88/surface.md", "swarm/X88/raw.py", "swarm/X88/top.py", "swarm/X88/boundary.py",
         "swarm/X88/hilbert.py", "swarm/X88/review/"]
depends_on = [
  "beca9ab9|The velocity boundary of the fixed-profile level-5 rows (X88)",
  "64f35a61|M126's near-axis hierarchy, levels <= 4 (vacuum, strong-QS form)",
  "c0286807|Level-5 near-axis rows: M126's engine with the quintupole (X73's export res_L45.json)",
  "8940ea6a|Singular",
]
+++
- Settles, for (T)'s fixed-profile closures, the dimension and degree inputs that X75 had at CLAIM (X75 REVIEW,
  verdict 9): [[29f45d4d|Restrictions on a transcendental level-5 closure (X75, X78)]] (a). Still CLAIM there: the
  upper values have dimension <= 1.
- At h_F = 0 too: (T) there reduces to surfaces and to dominant threefolds of degree <= 23 (X88 REVIEW, Relation 4).
- Round 17: [[866bc8b6|N = 0: the generic affine velocity fibre is empty at every profile (X88, X89)]] excludes every
  dominant S, so for dominant S the finiteness (IV) and the degree bound (V) are superseded (no such S exists); (D3)
  and (I)-(III) are still used for non-dominant S (X89 REVIEW, Relation 4).
- The route of (N) uses only (I) dim S <= 2 dim B and (III) (no fourfold), with the velocity boundary; (IV) and the
  degree bound (V) are off the route (round 18 strategy, Fig. 1). Both hold with rows 0-8: (I) uses only the eta^2
  coefficient of row 0, (III) row 0 and the two a != 0 directions of (K3) (M160 REVIEW verdict 5). The length 42 of
  X89's corrected closed fibre is 72 - 30 at (3,5): [[866bc8b6|N = 0: the generic affine velocity fibre is empty at
  every profile (X88, X89)]] (Remark 7).
