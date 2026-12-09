# M171 review: careful referee of the pair and axis layer (definitions, Level2, Bridge, QZero, NOfInputs)

Referee: Claude Opus 5.5, careful statement review (`rules/lean/STATEMENT_REFEREE_CAREFUL.md`), 2026-12-09, from
14:02 EST (`date`). Lane head reviewed: `8bc1da5` (branch `M171`, worktree clean). Files of the review:
`swarm/M171/review/` (blind packet `blind/`, `back_translation.md` written blind at 14:09, `constant_controls.py`,
`q_controls.py`, `eta_identity.py` with their `.txt` outputs, `jet_test.py` with `jet_test_seed1.txt`,
`jet_test_seed2.txt`, `axioms.lean`). Ended 14:44 EST (`date`).

## Verdicts

| Lean | Verdict |
|---|---|
| `QS/Defs/FieldFunctions.lean` (`fieldDeriv`, `fieldF`, `fieldG`, `fieldH`, `fieldW`) | **FAITHFUL** |
| `QS/Defs/Frames.lean` (`IsUnitSpeedOn`, `IsBishopFrameOn`, `complexCurvature`, `curvature`, `frenetNormal`, `frenetBinormal`, `torsion`) | **FAITHFUL** |
| `QS/Defs/Profile.lean` (`IsProfile`, `partialFG`, `logProfile`, `profileConstants`, `IsNormalizedAlong`, `normalizedB`, `normalizedU`) | **FAITHFUL** |
| `QS/Defs/AxisData.lean` (`IsAxisArc`, `quadrupole`, `axisG`, `chartPoint`, `frameQuotient`, `IsChartPoint`) | **FAITHFUL** |
| `QS.Level2` (careful) | **FAITHFUL** |
| `QS.Bridge` (careful) | **FAITHFUL** |
| `QS.QZero` (careful) | **FAITHFUL** |
| `QS.NOfInputs` (light) | **FAITHFUL** |
| `QS.Level2_witness`, `QS.Bridge_witness`, `QS.Bridge_witness_axis`, `QS.QZero_witness_axis` | **FAITHFUL**, proved (standard axioms) |
| `QS.QZero_witness` | **FAITHFUL**, stated, not proved (as the brief allows; harmless, see A5) |

No edit of a Lean file is required. Three optional edits to the English texts are at the end (E1-E3: two wordings
and one citation number); none changes a statement.

## 1. Blind back-translation (step 1)

`back_translation.md` (from the blind packet only) reads the four statements as the lane's `result.md` §2 states
them, with every junk value excluded:

- divisions by `K` (in `t, c, d, a`): `K ≠ 0` on the arc follows from Level 2's `4 Im(K̄g) = W` and `W ≠ 0` on the
  profile's `U ⊇ σ(I)`; in `Bridge` a `K = 0` or `Q = 0` point has no chart point φ at all (φ exists iff
  `t c d ≠ 0`), so the junk is excluded by the quantifier, not by a hypothesis; `QZero` uses only `t`, `a`;
- divisions by `Q` (`u, v, η`): `Bridge` assumes `Q ≠ 0` on the interval (costs nothing: restrict the interval);
- `log(w/w₀)`: `w₀ ≠ 0` and continuity at (1, 0) put the quotient near 1, so the derivatives at (1, 0) are those of
  the true logarithm; `iteratedFDeriv` at (1, 0) depends on the germ only and is the true derivative since h, w
  are `ContDiffAt ℝ ∞` there;
- `deriv`/`fderiv`/`gradient`: true derivatives, because B is C^∞ on the open N ⊇ σ(I), σ' = B∘σ on an open
  interval bootstraps σ to C^∞, and the parallel-frame equation bootstraps e₁, e₂;
- unused junk: `frenetNormal`, `torsion` where κ = 0 (no statement uses them).

None of the statements is trivially true or false; `NOfInputs` would be vacuous only if one of `Level2`, `Bridge`,
`QZero` were false (a convention mismatch would do that); a vacuous `QZero` would be harmless.

## 2. Comparison with the sources and the English texts (step 2)

Sources read: M156 `composition.tex` §§0-8; M145 `hierarchy.md` §§1-3 (Dictionary); M126 `lane/result.md` §1, §4.1
(Lemma 4.1), §4.2 (Theorem 3); `statements/N_proof_nodes.md` §§1-4; graph 8af2d63b (and the titles of 64f35a61,
c0286807, 9229f3d5, d25aee00); `swarm/M146/attach/rows/README.md`; the three `lean/statements/*.md` and
`TStar4.md`.

**Conventions, literal comparison.** All match the sources word for word:
- Frame: positively oriented parallel frame `(T, e₁, e₂)`, `e₂ = T × e₁`, `e_j' = −κ_j T`, `T' = κ₁e₁ + κ₂e₂`,
  `K = κ₁ + iκ₂` (M156 §1, M126 §4.1, M145 §2). (M145's `ω(a, b) = det(a, b, T)` is the same orientation.)
- Q: M156/M126/M145 `q₂ = ½(c₂ ζ̄² + c̄₂ ζ²)`, `Q := c₂`, `ζ = y₁ + i y₂`. The Lean `Q = ¼(M₁₁ − M₂₂) + (i/4)(M₁₂ + M₂₁)`,
  `M_jk = ⟨DB e_j, e_k⟩` gives `½⟨My, y⟩ = p ζζ̄ + ½(Qζ̄² + Q̄ζ²)` (checked by hand, any M); the normal-normal
  Christoffel symbols of the tube vanish (M145 §2), so this is χ's `c₂`. `g = K' + 2K̄Q` as in all three.
- δ: M156 `δ := Kḡ − K̄g`, (C2) `4 Im(K̄g) = w₀` give `δ = −i w₀/2`; M145 `w₀ = 2i(Kḡ − K̄g)`; Lean `dl = −I w₀/2`.
- Constants: M156 §1, M145 §1 (with `h = Σ h_ab f^a G^b/(a!b!)`, `L = Σ L_ab …`: plain partial derivatives),
  N_proof_nodes §3: `h_F … h_FFFF = ∂_F^j h(1,0)`, `ω, ℓ, m` the derivatives of orders 1, 2, 3 of `L = log(w/w₀)`.
  Lean: the same, no factorials, in the order of `TStar.Constants` and `TStar4.md`.
- The chart: M156 (C3)(ii), N_proof_nodes (R1): `t, c, d, a, u, v, η` exactly as `chartPoint`; the decoded frozen
  `D t, D c, D d, D a` are M156's (eq:field) term by term (`D d = −2cd + 2d² − δ dt + dv`).

**Differences between source, English text and Lean** (none is an error):

| # | Difference | Kind | Flagged |
|---|---|---|---|
| 1 | Any curve γ (not closed) in the hypotheses of the three statements | harmless: the sources are flow-box-local ((C2), (C3)(i), lem:orbit, (C6) never use closedness); stronger statements; `NOfInputs` uses only closed instances; needed for a possible `QZero_witness` (helical axes) | yes (§3.1) |
| 2 | A C^∞ pair with a quantified profile `(U, h, w)` instead of M156's flow box | harmless: Lean's hypotheses imply a C^∞ flow box along every compact subarc; adding u weakens the statement; it is what the top layer delivers | yes (§3.2) |
| 3 | C^∞ instead of C⁶ / C⁴ (h, w) | decided in the brief | yes (§3.3) |
| 4 | Four rows instead of eight | decided (frozen `TStarSystem`); weaker than lem:orbit (a) | yes (§3.4) |
| 5 | Open interval `(a, b)` instead of compact `A₀` | harmless (local; open ↔ union of compact subarcs) | yes (§3.5) |
| 6 | Bridge: `P` differentiable at s, not `C^∞`; "for every evaluation map φ at P(s)" | harmless (φ unique when it exists; the bootstrap is not needed for C^∞ pairs) | yes (§3.9) |
| 7 | Level 2: `K' = g − 2K̄Q` is the definition of g, so in Lean it only says K is differentiable; `w₀` stated as `W(σ s)` | harmless (`W(σ s) = w(1,0)` by the profile, since `F = 1`, `G = 0` on the arc) | yes (§3.7) |
| 8 | QZero: "(L2) and the rows of levels ≤ 4" replaced by their cause, a pair with a profile | harmless (M156 Lemma `lem:orbit` (b)); weaker statement | yes (§3.10) |
| 9 | `ContDiffAt ℝ ∞` (C^m on a neighbourhood depending on m) vs "C^∞ near (1,0)" | harmless (only finitely many derivatives enter; a profile of a C^∞ flow box satisfies it) | yes (§4) |
| 10 | `IsProfile` does not ask `U ⊆ N` | harmless (harder to meet; `U ∩ N` works) | yes (§4) |
| 11 | Bridge.md: "the frame quotient is a point of the chart at s iff K(s) ≠ 0" | true under the standing hypothesis Q ≠ 0 only (optional edit E1) | no |
| 12 | Bridge.md cites the flow-box proposition as "Proposition 7"; in the current `composition.tex` it is Proposition 8 | citation slip (edit E3) | no |

The lane's readings of `result.md` §3, each judged:
- **No closed curve.** Does not change what (N) needs; right for `NOfInputs` (only closed instances are used, and
  the general statements are true by locality). Keep.
- **Pair with a quantified profile instead of a flow box.** Changes the statement only by adding u and the pair's
  axis conditions (weaker); every pair along a closed curve with W ≠ 0 gives such profiles around every compact
  arc (Prop. `prop:box` (a)), so it is exactly what `NOfInputs` consumes. Track H, proving the flow-box form,
  proves these. Keep. The universal quantifier over profiles is the right one: the germ of `(h, w)` at (1, 0) is
  determined by B ((F, G) is a submersion on U and the arc maps to (1, 0)), so ∀ and ∃ agree whenever a profile
  exists.
- **C^∞ for the finite orders.** Decided; matches the frozen `QS.N` (`IsPair ∞`). Keep.
- **Four rows.** Decided; exactly what `TStar4` consumes. Keep.

## 3. Conventions: is anything left untested by the stationary checks?

I reran `swarm/M171/check/convention_check.py` (`swarm/sw run M171 …`, exit 0): `ALL CHECKS PASS; every negative
control fails on at least one field`, 244 lines `ok`, output identical to the committed
`convention_check.txt` (up to float digits of the sub-1e-30 zeros). What it computes: from the Taylor series of an
exact harmonic χ at one axis point, by the formulas of the four definition files (own Python copy), F, G, H, W, the
profile jets by exact fits with residual checks, σ, a parallel frame (any constant rotation), K, Q, g, P, the
fourteen constants; then (L2), `P'(0) = D(P(0))` and `R₀..R₃(P(0)) = 0` with D and the rows decoded from the frozen
`QS/Data/TStar4.lean`. Fields: four axisymmetric (exact, frames rotated, |K| = 1) and two helical (60 digits,
`|K| ≠ 1`, `u = Q'/Q ≠ 0`, `K' ≠ 0`). On all of them P is constant, as the lane says. Case C checks the components
t, c, d, a of `P' = D(P)` symbolically for arbitrary data satisfying (L2).

My judgement, with three referee scripts (`swarm/M171/review/`):

1. **Sign and factor of Q, orientation, g.** Pinned. The Level 2 check `4 Im(K̄g) = W(p₀)` compares with W computed
   independently from the field, and `Im(K̄²Q) ≠ 0` on all six fields. `q_controls.py`: `Q → −Q`, `2Q`, `Q/2`, `iQ`,
   `g = K' − 2K̄Q`, the lane's orientation flip and `Q → Q̄` are each detected on all six fields; `Q → −Q̄` (which
   leaves `Q = −i/2` fixed) and `g = K' + 2KQ` on five and four fields. (Q from `M₁₂` alone is identical for a
   curl-free field: not a different convention, and not detected, as expected.)
2. **The fourteen constants.** Pinned. `constant_controls.py` changes each constant inside D and the rows (×2,
   ×½, +1): every one of the 42 changes is detected; the odd-in-G constants `ω_G, ℓ_FG, m_FFG, m_GGG` are zero on
   A0 and the helical fields and are seen (scaled) on A1-A3, (shifted) on all. So factorial conventions, the
   log-derivative reading and the order of the constants are tested at the stationary points.
3. **η.** Its sign and scale are *invisible* at the stationary points (η = 0 for real stationary data:
   `constant_controls.py`, `−η` and `2η` undetected), but they are fixed algebraically by the frozen field:
   `D_u − D_v = 2η − u² + v²` holds exactly (`eta_identity.py`, ten random rational points, exact), and with
   `u = Q'/Q`, `v = Q̄'/Q̄` one has `u' − v' = (Q''/Q − Q̄''/Q̄) − u² + v²`; so the u and v components of `P' = D(P)`
   hold only for η = ½(Q''/Q − Q̄''/Q̄), the Lean definition. (Same for u, v themselves: forced by `D c`, `D d`, case C.)
4. **Off the stationary points: the jet test (run).** What the stationary fields cannot see is not a convention
   of these definitions but the content of the frozen derivation off P' = 0: `A` (from C3), `D η` (from W11) and
   the rows, as functions of P (M145 Theorem (H), X88's chart, ACCEPTED: d25aee00, 9229f3d5). I ran a
   **single-point non-stationary jet test** (`review/jet_test.py`, outputs `jet_test_seed1.txt`,
   `jet_test_seed2.txt`): a harmonic polynomial χ of degree 7 at p₀ = 0 is solved for (75 equations, 93 unknowns:
   `|B(p₀)| = 1`, `(B·∇)^j F(p₀) = 0` for j ≤ 4, `H − h(F,G) = O(|x|⁵)`, `W − w(F,G) = O(|x|⁵)` with unknown
   Taylor polynomials h, w), by damped Gauss-Newton from the lane's field A1 plus a random harmonic perturbation
   (size 1e-6) and polished in mpmath to a residual of 4e-46 (seed 1) and 9e-42 (seed 2). Then the lane's own
   `analyse()` runs unchanged on it. Results (both seeds): all 30 checks of levels ≤ 4 pass (normalization,
   profile fits, `h(1,0) = h_G(1,0) = 0`, relations (D), frame, (L2), δ); **P is not stationary**: u, v, η ≠ 0
   at p₀ and `|D(P(0))|` is 1.4e-4 to 6.5e-3 per component; and **all seven components of `P' = D(P)` hold** to
   ≤ 1.4e-50 (seed 1), ≤ 5.1e-46 (seed 2); **R₀ holds** (4e-48, 2.5e-44). R₁-R₃ do not vanish (0.05-0.19), as
   expected: they need the jet conditions to a higher order than a degree-7 χ carries (Q⁽³⁾..Q⁽⁶⁾ enter through
   D-iterates), so they stay tested only at the stationary points. Negative controls on the same jet: the lane's
   frame-orientation, `Q → Q̄`, δ-sign and W-sign controls break all seven components; G-derivatives swapped and
   `−η`, `2η` (inside D and the rows) break u, v, η; u, v swapped breaks c, d, u, v, η. So the sign and scale of
   η, `A` and `D η` are now tested directly off the stationary points as well. (Two convergence notes: from
   perturbations of size ≥ 1e-4 this simple Gauss-Newton stalls; an earlier FFT-product version lost ~1e-5 in
   the profile fits and did not converge. Neither touches the lane.)

So no convention mismatch can hide behind the stationary tests in a way that would make `Bridge` false or vacuous.

## 4. Mechanical (step 3)

- `SW_MEM_GB=5 swarm/sw lean M171 lean/check.sh` on `8bc1da5`: **PASS** (exit 0). 28 register rows, 15 frozen,
  hashes ok; 0 forbidden constructs; build exit 0; sorry only in the seven named `X.proof` stubs (`Bridge`,
  `Level2`, `N`, `NOfInputs`, `QZero`, `QZero_witness`, `TStar4`); axioms of 1231 declarations allowed.
- `#print axioms` (`review/axioms.lean`): `propext, Classical.choice, Quot.sound` only, for
  `QS.N_of_inputs_of_flowBox`, `hF_pos_of_inputs`, `constancy_of_inputs`, `frameQuotient_const_of_inputs`,
  `const_of_rows`, `hasDerivAt_polyEval`, `tau_eq_zero_of_isBounded`, the four proved witnesses, and the two
  example lemmas `AxisWitness.level2_B1`, `AxisWitness.bridge_tcda_B1`.
- The lane changed only its own files (38 files, all additions); no data file, so no generator to rerun.
- Witnesses: `Level2_witness` and `Bridge_witness` give the full hypothesis blocks on a nonempty interval along a
  closed curve, `Bridge_witness` with `Q ≠ 0` and an evaluation map at every point: the hypotheses of `Bridge` are
  not vacuous. `Bridge_witness_axis` fixes the arithmetic of the definitions on one field (I re-derived by hand on
  `∇(φ + z log R)`: `e₁ = −R̂`, `e₂ = ẑ`, `K = 1`, `Q = −i/2`, `g = −i`, `W = −4 = 4 Im(K̄g)`, `h_F = 1 = 4|Q|²`).
  The two example lemmas prove the conclusion of `Level2` and the t, c, d, a components of `Bridge` in Lean on
  that field for every profile: a test of the Lean definitions themselves, not of the script's copy.
  `QZero_witness` is not proved; its hypotheses force `h_F = −τ² < 0` and a helical, non-closed axis (QZero.md is
  right about this).

## 5. The composition from (T*_4) on, and `hTop`

`Bridge_TStar4.lean`, `Constancy_of_inputs.lean`, `Endgame_of_inputs.lean` compile with the standard axioms only
(above). `QS.N_of_inputs_of_flowBox : hTop → NOfInputs` checks that the three statements are what the composition
needs; I read steps 5-11 of `result.md` §7 against M156 §§4-6: step 5 (h_F the same for all profiles, from (L2):
`h_F = (g' + 2ḡQ)/K`), step 8 (`|Q|` locally constant on {Q ≠ 0} because `|c| = |Q|`; open-closed argument
instead of ODE uniqueness), step 11 (`τ = 0` from `⟨σ, V⟩' = τ` and boundedness, instead of the period integral)
are correct and simpler than M156.

**`hTop` against M156 §§2-3.** For a closed curve γ with a C^∞ pair elliptic at `γ(t₀)`, `hTop` asks for: a C^∞
pair `(B', u')` along γ, `σ : ℝ → Γ` with `σ' = B'∘σ`, `|B'∘σ| = 1`; a parallel frame on all of ℝ; a profile of B'
around an interval through every parameter; and one such profile with `h_F < 0`. This is what the top layer gives:
`(B', u') = (B/b, b u)` (Prop. `prop:field` (a): `|B| = b` constant on Γ; `B × u` unchanged, so still elliptic);
σ is the flow of B' on Γ (γ is only C¹, but `σ = γ∘θ` with θ the inverse of `∫ 1/λ`, λ > 0 periodic, exists on all
of ℝ); the profiles are Prop. `prop:box` (a) on compact arcs (W ≠ 0 on Γ by Prop. `prop:field` (b), (c)); `h_F < 0`
is Prop. `prop:box` (c). **The frame on all of ℝ** is not an extra assumption: M156 §4 itself uses the parallel
frame on the periodic cover ("the holonomy of the Bishop frame is a constant rotation"), and it exists because the
frame equation is linear with C^∞ coefficients on ℝ (global solutions; or explicitly
`e₁ + i e₂ = e^{−iΘ}(n + i m)`, `Θ = ∫τ`, from the Frenet frame, which exists since κ > 0 on a closed curve by
Prop. `prop:field` (c)). So `hTop` is right for a pair elliptic at a point; I recommend the global frame (it is what
the Lean lemmas use; frames on arcs would cost the rotation invariance in steps 8-11).

## 6. Will the definitions serve the top layer and the hierarchy?

- **Top layer** (plan track M). Theorem 1 (W constant, h_F of the normalized pair, `(t, a, c)` constant, circle,
  `h_F > 0`), the field step (`fieldF/G/H/W`, `beta`, `curvature`, `normalizedB/U`), the flow box (`IsProfile`,
  `partialFG h 0 1` for `h_G(1,0) = 0`), Riccati (`frameQuotient`, `torsion`), constancy and the endgame (done by the
  lane) are all expressible. The Frenet quadrupole of Theorem 1 is `frameQuotient … Coord.c` (`c = QK̄/K = Q̃`, M126
  Lemma 4.1); no new definition is needed. Statements that use `frenetNormal`/`torsion` must assume κ > 0 on an
  open set (junk 0 otherwise).
- **Hierarchy** (track H). `quadrupole` is defined from `DB` in the frame, never from χ; the identification with
  χ's `c₂` is a short lemma (`DB = D²χ`, the tube map affine in y at fixed s, `½D²χ[y, y] = pζζ̄ + ½(Qζ̄² + Q̄ζ²)`).
  `chartPoint` takes the nine jets with independent barred slots, as the hierarchy's complexified identities need.
  Nothing has to be redefined.

## Ambiguities for the user

- A1. Curve of the three hypotheses: any γ (lane) vs closed γ only. Any γ is stronger, true by locality, and lets
  `QZero_witness` exist; recommend: keep any γ.
- A2. Profiles: ∀ (lane) vs ∃. Equivalent when a profile exists (the germ is determined by B); ∀ is the usable form
  in the composition; recommend: keep ∀.
- A3. `hTop` (not a statement yet): parallel frame on all of ℝ vs on arcs. Recommend ℝ, and freeze `hTop` as the top
  layer's target statement (e.g. `QS.TopInputs`), so that `NOfInputs` becomes `TopInputs → NOfInputs` already proved.
- A4. Level 2's first equation (only "K differentiable" in Lean): keep (mirrors (L2)) or drop; recommend keep.
- A5. `QZero_witness` unproved (needs Bessel functions or Cauchy-Kovalevskaya): a vacuous `QZero` would only make the
  input easier; recommend leave it stated and unproved.

## Optional edits (wording of the English texts only)

- E1. `lean/statements/Bridge.md`, statement paragraph, last sentence: replace
  "The frame quotient is a point of the chart at $s$ if and only if $K(s)\neq0$; by Level 2 this holds at every $s$."
  by "Since $Q(s)\neq0$, the frame quotient is a point of the chart at $s$ if and only if $K(s)\neq0$; by Level 2
  this holds at every $s$."
- E2. `lean/statements/Level2.md`, Profiles: after "$h$ and $w$ are $C^\infty$ at the point $(1,0)$" add
  "(for every $k$, $C^k$ on some neighbourhood of $(1,0)$, which may depend on $k$)".
- E3. `lean/statements/Bridge.md`: the flow-box proposition of the current `composition.tex` is Proposition 8, not 7
  (the shared counter numbers the unlabelled remark after `prop:field` as 7; the lane's own Lemma 9, Lemma 10,
  Proposition 11 are consistent with 8). Replace "Proposition 7(d)" by "Proposition 8(d)" (twice: the quoted
  Lemma 10 and the paragraph after it) and "M156 Prop. 7(a)" by "M156 Prop. 8(a)". (M156's own `REVIEW.md` says
  "Prop. 7" and its `result.md` "Prop. 8(d)"; the label `prop:box` avoids the question.) The script's label
  "h_G(1, 0) = 0 (M156 Prop. 7(b))" in `convention_check.py` has the same slip; cosmetic.

## Check summary

`lean/check.sh` on `8bc1da5`: PASS. Convention check rerun: PASS, identical output. Referee controls: Q/g/
orientation and all fourteen constants detected at stationary points; η pinned by the exact identity
`D_u − D_v = 2η − u² + v²` of the frozen field. Non-stationary jet test (two seeds): the seven components of
`P' = D(P)` and R₀ hold at a point where P' ≠ 0; R₁-R₃ out of reach of a degree-7 jet. Composition lemmas and
witnesses: standard axioms only.

## For the graph and other lanes

- Nothing changes in the graph from this review. If the orchestrator records the composition: "(N) for C^∞ pairs
  follows in Lean from `Level2`, `Bridge`, `QZero`, `TStar4` and the top-layer hypothesis `hTop`
  (`QS.N_of_inputs_of_flowBox`, M171, standard axioms)" — Lean-checked, statements reviewed FAITHFUL here.
- Top-layer lane: `hTop` (result.md §7) is its target; the global parallel frame is available from M156 §4 / linear
  ODE / Frenet with κ > 0.
- Track H: must prove `Level2`, `Bridge`, `QZero` with the Lean `quadrupole` (identify with χ's `c₂`, do not
  redefine). The jet test of §3.4 (`review/jet_test.py`) already checks `A`, `D η` and `R₀` off the stationary
  points; a degree-10 version would reach R₁-R₃ (optional, for track H or a check lane).
- M170 (merged on `swarm`): no overlap with M171's definitions; only `STATEMENTS.md` rows touch both (a textual
  merge).

## Re-check (14:45-14:46 EST, `date`)

`git diff 8bc1da5 9bcf214 -- lean/` (HEAD `9bcf214`): three files, no Lean source (`lean/QS`, `lean/gen`, `check.sh`
unchanged), so no Lean run. `lean/statements/Bridge.md`: E1 and E3 applied verbatim (Proposition 8(d) twice, M156
Prop. 8(a) once; no "Proposition 7" left; the quoted Lemma 10 now matches the rendered numbering of `composition.tex`).
`lean/statements/Level2.md`: E2 applied verbatim. `lean/STATEMENTS.md`: exactly the 13 M171 rows changed, and only in
the status column (draft → reviewed 9 Dec, FAITHFUL, freeze waits for the user's go); hash column still empty, as
it should be before the freeze. My `REVIEW.md` and `review/` are committed unchanged. Verdicts stand: all FAITHFUL.
