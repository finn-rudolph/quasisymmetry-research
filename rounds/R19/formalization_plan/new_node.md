Last updated 2026-12-09 by S5 (Claude Opus 5.5)

# Proposed graph node: (N) in the C^∞ one-point form (= the frozen `QS.N`)

For the orchestrator to add as `knowledge/graph/a221f893.md` (the id is `swarm/sw facts id` of the statement below,
computed 9 Dec from `scratch/S5/new_statement.txt`; recompute after any edit of the statement). Placement: group
"(N)", in `layout.toml`'s `[order]` right after 2f15dd88. Then `swarm/sw facts check`.

Choices to confirm: **kind** "lemma" (a proved step: with Weyl's lemma it gives [2f15dd88]; "side result" would also
fit); no `assumes` (the assumption (T) of M156's Corollary 2 is discharged by [a282cf5c], which the evidence depends
on); `depends_on` = M156's entry on [2f15dd88] plus [d25aee00], which M156 cites as (C3)(ii) and M147's entry already
lists; [f27f23fa] (Theorem 1, its third entry) is mentioned in the body, not as an edge, because M156's entry cites the
inputs of Theorem 1 directly.

```
+++
id = "a221f893"
title = "(N) for C^infinity pairs elliptic at one point (Lean QS.N)"
kind = "lemma"
group = "(N)"
tags = ["N", "vacuum", "near-axis"]
status = "proved"
updated = "2026-12-09 by the orchestrator (proposed by S5)"
statement = """
(N) for C^infinity pairs elliptic at one point, the Lean statement QS.N. Let Gamma be a closed embedded C^1 curve in
R^3 (gamma: R -> R^3 of class C^1 with a period L > 0, injective on [0, L), with gamma' != 0 everywhere) and N an open
set containing Gamma. There is no pair (B, u) of vector fields on N with B of class C^infinity and u of class C^1 such
that curl B = 0, div B = 0, div u = 0, [u, B] = 0 and u.B = 1 on N, B != 0 and B tangent to Gamma at every point of
Gamma, u parallel to B on Gamma, and Gamma elliptic at one of its points p: the bilinear form beta_p(v, w) = <D_v(B x
u)(p), w> is definite on the normal plane of Gamma at p."""
missing = "none"

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Theorem 1 and Corollary 2 (composition.tex §0, §2-7). Statement. Assume (T) at h_F != 0 [a282cf5c]. Let (B, u) be a
pair with B in C^6, u in C^1 along an embedded closed curve Gamma, with W(p) != 0 at one point. Then W = w_0 != 0 on
Gamma. If h_F != 0, then (t, a, c) is constant on all of Gamma, Gamma is a circle, and h_F > 0. So no C^6 pair is
elliptic at a single point (Corollary 2). Grade: ACCEPTED, as an implication from (T) at h_F != 0 and the inputs in
their C^6 form (verdicts 3, 9) (M156 REVIEW, verdict 1); (C5) read for C^infinity data: ACCEPTED ... (C6) read for
C^infinity data: ACCEPTED, line by line (M156 REVIEW, verdict 9)"""
verdict_refs = ["swarm/M156/REVIEW.md#1", "swarm/M156/REVIEW.md#3-9"]
note = """
A C^infinity pair is a C^6 pair, so M156's Corollary 2 applies verbatim, and its assumption (T) at h_F != 0 is
[[a282cf5c|(T) at h_F != 0]] (exact, ACCEPTED). With B in C^infinity, M156's Lemma 5 (regularity bookkeeping) and the
bootstrap of its Lemma 10 are not needed. Level exact through (T) at h_F != 0."""
files = ["swarm/M156/composition.tex (§0 Corollary 2; §2-7)", "swarm/M156/count/jet_count.txt",
         "lean/QS/Statements/N.lean", "lean/statements/N.md"]
depends_on = [
  "a282cf5c|(T) at h_F != 0",
  "c398917b|(R5) for algebraic orbits (X75)",
  "8af2d63b|Quadrupole-free axes at every sign of h_F: Killing at level 4 (real), at level 5 (complex) (X73)",
  "90f798f4|(R5) for constant curvature: solutions of levels <= 5 with constant curvature are Killing (X73)",
  "9229f3d5|Genuine rows of the near-axis hierarchy, levels 3-5 (M145 Theorem (H'))",
  "d25aee00|X88's raw-row field D and the eight fixed-profile rows are Laurent in t, c, d (X88 §1)",
  "64f35a61|M126's near-axis hierarchy, levels <= 4 (vacuum, strong-QS form)",
  "c0286807|Level-5 near-axis rows: M126's engine with the quintupole (X73's export res_L45.json)",
]
+++
- The form of (N) formalized in Lean (the user, 8 Dec): `QS.N` in `lean/QS/Statements/N.lean`, English text
  `lean/statements/N.md`, frozen 9 Dec (`swarm/M168/REVIEW.md`; equivalent to X90's and X92's `QS.N`,
  `swarm/M168/review/Equiv.lean`; physics reading `rounds/R19/N_to_physics.md`).
- Relation to [[2f15dd88|(N): no exactly QS vacuum field with a closed elliptic axis]]: ellipticity at one point is a
  weaker hypothesis than ellipticity everywhere, and with Weyl's lemma (a C^1 field with curl B = div B = 0 is
  C^infinity; M156 Corollary 3, M156 REVIEW verdict 2) this statement gives 2f15dd88 for C^2, indeed C^1, fields.
  Weyl's lemma is not part of this statement.
- The proof: M156's Theorem 1 ([[f27f23fa|Closed QS vacuum axes with W not identically 0 and h_F != 0 are Killing
  circles with h_F > 0]], third entry) with M156 Props. 6(c), 7(c): ellipticity at p gives W(p) != 0, and h_F < 0,
  against h_F > 0. The Lean plan: `rounds/R19/formalization_plan/`.
```

Check before adding: the verdict quote is verbatim from `swarm/M156/REVIEW.md` verdicts 1 and 9 except the elisions
marked "..."; `files` exist; every `depends_on` title is the target's current title (copied from the graph on 9 Dec).
