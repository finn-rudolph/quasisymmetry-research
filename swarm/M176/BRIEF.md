# M176: the surfaces' two non-algebraic steps in place form, for track K4

Round 19's aim: the main definitions and statements of the proof of (N) in Lean. Track K4 (surfaces) cannot write its
statements while two sources use tools outside algebra: [b400eeac] (smooth proper models, the saturated foliation,
holomorphic leaf discs) and [0d12eb98] 5(b3) (an embedding of a countably generated field in C, analytic
continuation, a regular singular point). Plan: `rounds/R19/formalization_plan/plan.md`, track K, item 4; S4:
`rounds/R19/strategy/strategy.tex` §1.3 (last bullet), §4.1, §4.6, §4.7. This is a research lane: no Lean files.

## The problem

Notation: `statements/N_proof_nodes.md` §§4-5 (NPN); places, shift, residue derivation, transversal, tangent,
D-regular: M152 `swarm/M152/lemma.md` §0 (Lemma 0). Fix complex constants with δ h_F ≠ 0; S ⊂ U irreducible,
D-invariant, with the rows in I(S) and D ≠ 0 on S; x = a + δt/2, ℓ = −Dt/t, z = 2(c − d) − βt, β = −δ/2.

1. **[b400eeac]** (NPN (P3.1)). Restate it without models, foliations or analysis, as a statement about places: at
   least in the form (N) uses, and in general if that costs little. (N) uses it once: [0e11e0c0] (i), at a place
   over t = 0 of C(S) (or a finite extension) extending the generic valuation over t = 0 of C(t, x), where x ∈ O and
   its residue X is transcendental over C, in the case "ℓ has a larger pole than Dx" (entry II of M154's table). Give
   a complete proof at the level a referee can check line by line, every input named with its grade, and say which
   tools it needs (Mathlib terms where you can).
2. **[0d12eb98] 5(b3)** (the varying-centre continuation, X78 `logarithmic_unbounded.md` l. 51-68). The brief writer
   found it off (N)'s route (see "What is known"). Check that reading; then state [0d12eb98] in the part (N) uses.
   Do not re-derive accepted computations.
3. **The statement sheet for K4.** For every surface node on (N)'s route, its statement in the objects of the frozen
   and running Lean files (below): hypotheses, guards, rows (the four rows and J, with M163 Theorem A where a source
   uses R_4..R_7), conclusion, inputs, and the hand steps that remain. Correct the node list of `plan.md` K4 and of
   `nodes.md` where the route differs. Say whether [5dc10038] and the Φ-form [d5aef20e] are needed.
4. **If a restatement fails,** say so at once in the status line and in `result.md`: what exactly fails, and what the
   surfaces then need (S4 §1.3: smooth proper models with foliations; M153's L-SURF).

## What is known

**The surface route of (N).** [0e11e0c0] (X84 `slope_projection.md`, `algebraic_centre.md`; M164 `G_proof.md`) with
M154's case table over t = 0 (`swarm/M154/result.md` §2.1-2.2) and its referee's verdicts (`swarm/M154/REVIEW.md`).
At the generic (t, x)-prime: R (D-regular) with spin order w: w ≤ 0 [a5f03b8f], 0 < w < 1 [e7997b82], w = 1
[1acb4528], 1 < w ≤ 2 [0d12eb98] 5(b), w > 2 by level two; II (transversal) [b400eeac]; Lo [0e11e0c0] (i). Entry A
(x algebraic over C(t)): [0e11e0c0] (ii), (iii) with [5dc10038]. In M152's terms, entry II is a transversal place
(Lemma 0 (c)): after scaling by the logarithmic loss, the residue derivation is 0 and the multiplier is not.

**[b400eeac].** Proof: X75 `orbit_closure.md`, last section; read line by line in `swarm/X75/REVIEW.md`, "Addendum
2026-12-05" (with "A precision for the formal version"). A general leaf through a transverse divisor carries
Puiseux series in k^(−1/N) with D = ℓ k d/dk, the setting of M137's pole classification (`swarm/M137/a_proof.md`),
whose exclusions ([c398917b]) the referee found local. Two proposals, neither written out:
- M153 `swarm/M153/scoping.tex` §5 item 1 (l. 781-800): a formal leaf (the Taylor map f ↦ Σ τ^j/j! (v^j f)(p) at a
  general point of the centre), then clause C. Clause F (M152 `lemma.md` §6) is the Taylor flow at D-regular places;
  clause C (§4) is stated for curves only.
- M154 `result.md` §2.4 and §9: entry II needs only the first coefficients of a type-(ii) germ. In the type-(ii) chart
  (t = −p²/4, D = V d/dp, V(0) = 1, integral exponents; X75 `arclength.md` without its last paragraph), [p^−4]R_1,
  [p^−3]R_1 and the field residuals at p^0 give 2x_0² = h_F, with no δ, no profile constant and no case split. Since
  x_0 = X is transcendental, this closes entry II. Grade: identities ACCEPTED (X75 `alt2.md` l. 27-31); the leaf step
  accepted in outline (M154 REVIEW verdict 6: "the leaf through a general point p of the divisor has x(p) = X(p) and
  ℓ polar there, hence type (ii) by M137 `a_proof.md`").
- The type-(ii) normal form is a hand input of every type-(ii) closing; its hypotheses (ℓ²/k → −1, bounded torsion)
  come from the curve classification (M158 `result.md` §5.1; M158 REVIEW verdict 5(b)). M152 REVIEW, open question 1,
  asks to derive it from "x bounded, ℓ unbounded" alone.

**5(b3).** At moving centre the sub-square-root interval 0 < w < 1 is [e7997b82] (M154 `subwall.md`, ACCEPTED exact,
all h_F; `subwall.md` l. 21-25 says it replaces the Taylor flow and continuation of X78 l. 51-68). For (N), [1acb4528]
and hence [0d12eb98] are used only at moving centre (M153 REVIEW l. 65-69, Relation 3; the note on [1acb4528]); the
constant-centre parts (5(a), the speed-two Taylor proof of the constant-X sub-wall, C8) are not needed. The part of
[0d12eb98] that remains: X78 `logarithmic_unbounded.md` l. 7-37 (x, ℓ bounded, w ≤ 2, 1 < w ≤ 2 excluded); the
reading is in `swarm/X78/REVIEW.md`, "Addendum 2026-12-04 (second)". Round 18's strategy
(`rounds/R18/strategy/strategy.tex` l. 85) already routes the surfaces this way; the K4 list in `plan.md` omits [e7997b82] because the graph links it to
[0d12eb98] by a note only.

**The brief writer's first test** (`swarm/M176/BRIEF_NOTES.md`): the identity 2x_0² = h_F regenerated from the rows
that the frozen Lean data come from (R_1 and the field only), and a scan of the surface sources on the route for
non-algebraic tools: only [b400eeac] and X78 l. 51-68 use them.

**The Lean objects** (read, never edit):
- frozen: `lean/QS/Defs/TStarChart.lean`, `TStarSystem.lean` (ChartRing, D k, the rows, J k), `TStarPrimes.lean`
  (IsDStable, Moving, ConstMod, trdegMod; M170), `QS.TCore` (`statements/TCore.md`);
- running now, K2 (M174, until about 21:20, worktree `~/Code/mhd_wt/M174`): `lean/QS/Defs/Places.lean` (IsPlace,
  HasShift, IsTransversal, IsDRegular, IsGraded, LiesOver, xMean, ell, spin, ...) and the curve leaves
  `QS/Statements/CurveNoPoleII.lean`, `PlaceCurve.lean`, `CurvePoleCells.lean`. These state the curve leaves for
  places of trdeg-1 primes. A formal leaf through a divisor of a surface is a differential map C(S) → k((τ)) (k the
  residue field, or C after choosing a point) that need not come from a curve. If the restatement needs the curve
  statements in such a germ form, say so in the status line at once (`STATUS HH:MM | FOR K2: ...`), because M174 is
  writing them today.
- A caution for the sheet: M152 REVIEW open question 3 (chart-form rows against true-jet rows at D-regular places).

## What is wanted, and what each outcome teaches

- **Wanted:** `swarm/M176/result.md` with the restated [b400eeac] and its proof, the [0d12eb98] reading, and the K4
  statement sheet (a separate file if long), each item graded.
- **If it works:** K4's statements need only places (`definitions.md` #9) and clauses E, S, G, R, F of the place
  lemma, plus the curve statements in the form you name; S4's "+23-66k lines" for models and Fuchs theory drop out.
  Nothing changes in the truth of (N), which is proved. What could still hide a gap afterwards: the transfer of the
  curve analysis (pole classification or fan, arclength normal form) to a germ that is not on an algebraic curve, and
  the dictionary between the surface proofs' raw Frenet rows and the chart rows.
- **If it fails:** the exact step, and the cheapest of: the model-and-foliation library, a different exclusion of
  entry II at the generic (t, x)-prime, or a new surface argument.

## Setup

Opus xhigh; cores 2-3; memory 1 GB (raised once other runs end); time limit 3 h; the cluster through requests (not
expected to be needed). Scripts into `swarm/M176/`. No Lean files and no edits outside `swarm/M176/`.

## Reading

Essential: NPN §5; M152 `lemma.md` §0, §4, §6; X75 REVIEW "Addendum 2026-12-05"; M154 `result.md` §1-2.4 and REVIEW
verdicts 1, 3, 6; X84 `slope_projection.md`; X75 `arclength.md`, `alt2.md` l. 1-31; M174's `Places.lean` and
`CurveNoPoleII.lean`. For the sheet, the graph entries (`swarm/sw facts show <id>`) of 0e11e0c0, 1acb4528, 0d12eb98,
a5f03b8f, e7997b82, 5dc10038, b400eeac.
