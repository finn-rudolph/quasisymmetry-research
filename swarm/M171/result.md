# M171 result: the pair and axis layer in Lean, the three hypotheses, and the composition

Lane M171 (Claude Fable 5.2), 9 December 2026, branch `M171`.

**Outcome.** The four definition files and the four statements `QS.Level2`, `QS.Bridge`, `QS.QZero`, `QS.NOfInputs`
are written; `lean/check.sh` passes. The English texts of the three careful statements were committed before their
Lean. The conventions were tested by computation against the frozen rows and passed, with six negative controls
(§5). Five witnesses are stated and four are proved, among them the full hypothesis blocks of `Level2` and `Bridge`
along a closed curve; `QZero_witness` is not proved (helical fields, §6). On the example of the witnesses Lean also
proves the conclusion of `Level2` and the components t, c, d, a of the conclusion of `Bridge` (§5). The composition
is proved in Lean from the step where (T*_4) enters to the end (constancy and the endgame, M156 §§5-6): `NOfInputs`
follows from one explicit hypothesis that collects what M156 §§2-3 give (field step, normalization, arclength curve
and frame, flow box), `QS.N_of_inputs_of_flowBox` (§7). No step needs more of `Level2`, `Bridge`, `QZero` than they
say. `QS.NOfInputs.proof` itself stays `sorry`.
Level: the faithfulness of the statements is my own reading, internally checked, and waits for the referee; the
witness proofs marked proved, the two example lemmas and the lemmas of §7 are checked by Lean; the convention check
is a computation (exact rational, and 60-digit floating point for the helical fields).

## 1. Files

| Lean | File | Source |
|---|---|---|
| `QS.fieldDeriv`, `fieldF`, `fieldG`, `fieldH`, `fieldW` | `lean/QS/Defs/FieldFunctions.lean` | M156 `composition.tex` §0; `definitions.md` #2 |
| `QS.IsUnitSpeedOn`, `IsBishopFrameOn`, `complexCurvature`, `curvature`, `frenetNormal`, `frenetBinormal`, `torsion` | `lean/QS/Defs/Frames.lean` | M156 §1 (Axis data); M126 `lane/result.md` §1, §4.1; `definitions.md` #3 |
| `QS.IsProfile`, `partialFG`, `logProfile`, `profileConstants`, `IsNormalizedAlong`, `normalizedB`, `normalizedU` | `lean/QS/Defs/Profile.lean` | M156 §1 (flow box, the constants), §2 (normalization), §4 (δ); `definitions.md` #4 |
| `QS.IsAxisArc`, `quadrupole`, `axisG`, `chartPoint`, `frameQuotient`, `IsChartPoint` | `lean/QS/Defs/AxisData.lean` | M156 §1 (Axis data, (C3)(ii)); M126 §4.1 Lemma 4.1; M145 `hierarchy.md` §2; `definitions.md` #5 |
| `QS.Level2` (careful) | `lean/QS/Statements/Level2.lean`, text `lean/statements/Level2.md` | M156 §1 (C2) = M126 Theorem 3(a) = M145 (11); `N_proof_nodes.md` §3 (L1) |
| `QS.Bridge` (careful) | `lean/QS/Statements/Bridge.lean`, text `lean/statements/Bridge.md` | M156 §1 (C1), (C3), §4 Lemma `lem:orbit` (a); `N_proof_nodes.md` §4 (R1); graph 64f35a61, c0286807, 9229f3d5, d25aee00 |
| `QS.QZero` (careful) | `lean/QS/Statements/QZero.lean`, text `lean/statements/QZero.md` | M156 §1 (C6) and §5; graph 8af2d63b (X73 `zero_quadrupole.md`) |
| `QS.NOfInputs` (light) | `lean/QS/Statements/NOfInputs.lean` | M156 §§2-7; `plan.md`, "Where (T*_4) enters" |
| `QS.Level2_witness`, `Bridge_witness`, `Bridge_witness_axis`, `QZero_witness`, `QZero_witness_axis` | `lean/QS/Statements/<name>.lean` | the Witnesses sections of the three texts |

Proof files, in `lean/QS/Proofs/`: one `<name>.lean` per statement (the status of each is in §6);
`AxisData_lemmas.lean` (restriction of arcs and frames; the evaluation map at a point of the chart: existence,
uniqueness, none if `t c d = 0`; the unit circle as an arc with a parallel frame, `K = 1`);
`Bridge_witness_lemmas.lean` (the fields `B_ν = ∇(φ + ν z log R)`: a C^∞ pair with `u = (-y, x, 0)` along the unit
circle, `Q = -iν/2`, and the frame quotient for `ν = 1`); `Bridge_witness_profile.lean` (a profile of `B₁` around the
unit circle, by the inverse function theorem); `Level2_example.lean`, `Bridge_example.lean` (§5, the checks in
Lean); `Bridge_TStar4.lean` (§7: the chain rule along a curve in the chart, and constancy of the frame quotient from
`Level2`, `Bridge`, `TStar4`); `Constancy_of_inputs.lean` (§7: M156 Prop. `prop:const` from the four statements);
`Endgame_of_inputs.lean` (§7: M156 Prop. `prop:end`, and `NOfInputs` from one explicit hypothesis on the top layer). The convention check: `swarm/M171/check/convention_check.py`, output `convention_check.txt`.

## 2. The statements, every definition unfolded

**The common hypotheses** (the same block in `Level2`, `Bridge`, `QZero`). For all `γ : ℝ → E3`, `N ⊆ E3`,
`B u : E3 → E3` with `IsPair ∞ γ N B u` (the frozen predicate: N open, `γ(ℝ) ⊆ N`, B C^∞ and u C¹ on N, on N
`curl B = 0`, `div B = 0`, `div u = 0`, `[u, B] = 0`, `u · B = 1`, and at every t: `B(γ t) ≠ 0`,
`B(γ t) ∈ ℝ γ'(t)`, `u(γ t) ∈ ℝ B(γ t)`); for all `σ : ℝ → E3` and reals a, b such that for every `s ∈ (a, b)`:
`σ(s) ∈ γ(ℝ)`, σ has the derivative `B(σ s)` at s, and `‖B(σ s)‖ = 1`; for all `e₁ e₂ : ℝ → E3` such that for every
`s ∈ (a, b)`: `‖σ'(s)‖ = 1`, `σ'` is differentiable at s, `‖e₁ s‖ = 1`, `⟨σ'(s), e₁ s⟩ = 0`, `e₂ s = σ'(s) × e₁ s`,
and `e_j` has the derivative `-⟨σ''(s), e_j s⟩ σ'(s)` at s (j = 1, 2); for all `U ⊆ E3` and `h w : ℝ × ℝ → ℝ` such
that U is open, `W ≠ 0` on U, `H = h(F, G)` and `W = w(F, G)` on U, h and w are C^∞ at the point (1, 0),
`w(1, 0) ≠ 0`; if `σ((a, b)) ⊆ U`, then the conclusion. Here `F = ‖B‖²`, `G = DF · B`, `H = DG · B`,
`W = ⟨∇F × ∇G, B⟩`, and along the arc

- `K(s) = ⟨σ''(s), e₁ s⟩ + i ⟨σ''(s), e₂ s⟩`,
- `Q(s) = (M₁₁ - M₂₂)/4 + i (M₁₂ + M₂₁)/4` with `M_jk = ⟨DB(σ s) e_j(s), e_k(s)⟩`,
- `g(s) = K'(s) + 2 conj(K s) Q(s)` (`K'` is `deriv K`),
- `P(s) = (t, c, d, a, u, v, η) = (1/(K K̄), Q K̄/K, Q̄ K/K̄, g/K, Q'/Q, conj(Q')/Q̄, (Q''/Q - conj(Q'')/Q̄)/2)`,
- `κ = profileConstants h w`: `dl = -i w(1,0)/2`; `hF, hFF, hFFF, hFFFF = ∂_F^j h(1,0)`, j = 1..4; `omF, omG, lFF,
  lFG, lGG, mFFF, mFFG, mFGG, mGGG` = the partial derivatives of orders 1, 2, 3 of `log(w/w(1,0))` at (1, 0),
  F the first and G the second variable.

**`Level2`.** Conclusion: for every `s ∈ (a, b)`: K has the derivative `g(s) - 2 conj(K s) Q(s)` at s; g has the
derivative `hF · K(s) - 2 conj(g s) Q(s)` at s; `4 Im(conj(K s) g(s)) = W(σ s)`; and `h(1, 0) = 0`.

**`Bridge`.** Further hypothesis: `Q(s) ≠ 0` for every `s ∈ (a, b)`. Conclusion: for every `s ∈ (a, b)` and every
ℂ-algebra map `φ : ChartRing → ℂ` with `φ(coord i) = P(s)_i` for all seven i: for every i the function
`r ↦ P(r)_i` has the derivative `φ(D κ (coord i))` at s; and `φ(row κ j) = 0` for j = 0, 1, 2, 3.

**`QZero`.** Further hypothesis: `Q(s) = 0` for every `s ∈ (a, b)`. Conclusion: for all `s, s' ∈ (a, b)`:
`P(s)_t = P(s')_t` and `P(s)_a = P(s')_a`.

**`NOfInputs`.** `Level2 → Bridge → QZero → TStar4 → N`, with the frozen `TStar4` and `N`.

## 3. Ambiguities and the readings chosen

Marked **[changes the statement]** where another reading gives a different theorem.

1. **The pair need not lie along a closed curve [changes the statement; more general than the brief's "arc of Γ"].**
   The three hypotheses assume `IsPair ∞ γ N B u` for any `γ : ℝ → E3`, and no `IsClosedCurve`. The sources are local
   (M156 (C2), (C3), (C6): "a flow box along an arc"; M126 Theorem 3: a QS germ), and the predicate `IsPair` already
   forces γ to be differentiable with `γ' ≠ 0` and tangent to B. For closed curves the statements say what the brief asks. The
   reason for the choice: by Theorem 1, the hypotheses of `QZero` cannot be met on a closed curve at all
   (`Q ≡ 0` on an arc gives a helix), so a closed-curve form of `QZero` would have no witness. The general form is
   the stronger statement; `NOfInputs` uses only its closed-curve instances.
2. **A pair with a quantified profile, not a bare flow box [changes the statement; weaker than M156 (C2), (C3),
   (C6)].** M156 states the three inputs for a flow box: `B = ∇χ` harmonic near the arc with `H = h(F, G)`,
   `W = w(F, G)`, `W ≠ 0`, and no field u. The Lean statements assume in addition that B belongs to a pair. This is
   what the brief asks ("for C^∞ pairs") and what `NOfInputs` uses. The profile is a hypothesis (quantified
   `U, h, w` with `IsProfile`), since its existence is M156 Prop. `prop:box` (a), a theorem of the top layer. A
   proof of the flow-box form (track H) proves these.
3. **C^∞ in place of C⁶ and of the finite orders in (C1)-(C3), (C6) [changes the statement; decided in the brief].**
4. **`Bridge` has the four rows of the frozen data, not M156's eight [changes the statement; decided by the frozen
   `TStarSystem`].** `row k j`, `j : Fin 4`, are `R0_Xi, R1_W12, R2_W21, R3_H04`. The Lean `Bridge` says nothing on
   `H13, H22, H31, H40`.
5. **The arc.** The source's arc is a compact subset `A₀ ⊂ Γ`. In Lean an arc is an open parameter interval `(a, b)`
   of a curve σ that is parametrized by arclength in the direction of B (`σ' = B ∘ σ`, `‖B ∘ σ‖ = 1`) and has values
   in `γ(ℝ)`. Every compact arc lies in such an open one, and conclusions on open arcs give those on compact
   subarcs, so nothing is lost. The definitions `IsAxisArc` and `IsBishopFrameOn` take any parameter set, so that
   the top layer can use `Set.univ` for a whole closed curve (as the `_axis` witnesses do).
6. **Normalization inside the hypothesis.** `IsAxisArc` contains `‖B‖ = 1` on the arc: M156 normalizes `b = 1`
   before §3, and the constants are derivatives at the point (1, 0). `NOfInputs` therefore applies the hypotheses
   to the normalized pair `(B/b, b u)` (`normalizedB`, `normalizedU`).
7. **Level 2: which equations.** All of (L2) and `h(1,0) = 0`, as M156 (C2). The first equation `K' = g - 2K̄Q`
   is the definition of g, so in Lean it says that K is differentiable at s. `w₀` is stated as the value of W at
   the point of the arc (`4 Im(K̄g) = W(σ s)`), as the source's `w₀ := W|_{A₀}`; by `IsProfile` it equals
   `w(1, 0)`.
8. **`Bridge`: "at the pair's own constants" is "at the constants of every profile around the arc".** The
   constants are `profileConstants h w` of the quantified profile. They do not depend on the profile (two
   profiles agree near (1, 0), since (F, G) maps U onto a neighbourhood of (1, 0)); this is a lemma for the top
   layer and is not used by the statement.
9. **`Bridge`: `P' = D(P)` and `R_j(P) = 0` through an evaluation map.** `ChartRing` is a quotient ring, and the
   value of an element at a point of `ℂ⁷` exists only for `t c d ≠ 0`. The statement quantifies over the ℂ-algebra
   maps φ with `φ(coord i) = P(s)_i`. Such a φ exists iff `P(s)_t P(s)_c P(s)_d ≠ 0`, and is then unique (proved:
   `QS.isChartPoint_exists`, `QS.IsChartPoint.ne_zero`, `QS.IsChartPoint.unique`). Under the hypotheses, Level 2
   gives `K ≠ 0`, so with `Q ≠ 0` the point `P(s)` is in the chart and the statement is not vacuous; at a
   (non-existent) point with `K = 0` it would say nothing.
10. **`QZero`: the conclusion.** "t and a are constant on the arc", as equality of the two coordinates of `P` at any
    two parameters. The other five coordinates of `P` are junk when `Q = 0` and are not mentioned. The hypothesis
    "the rows of levels ≤ 4" of (C6) is replaced by the pair and its profile, from which M156 Lemma `lem:orbit` (b)
    derives it; `w₀ ≠ 0` is `IsProfile.W_ne_zero`.
11. **The frame is given by both vectors.** `IsBishopFrameOn σ e₁ e₂ I` takes `e₂` as an argument and demands
    `e₂ = T × e₁` (positive orientation: `(T, e₁, e₂)` is right-handed), and the parallel equation for both. A few
    fields are redundant (unit speed follows from `IsAxisArc`; the equation of `e₂` from that of `e₁`); they are
    kept so that the predicate stands alone.
12. **Q is the symmetrized expression.** `Q = (M₁₁ - M₂₂)/4 + i (M₁₂ + M₂₁)/4`. For a curl-free B, `M₁₂ = M₂₁`
    and this is the `c₂` of M126 Lemma 4.1: the degree-2 part of χ in the frame coordinates is
    `½(Q ζ̄² + Q̄ ζ²)`, `ζ = y₁ + i y₂`. Track H must prove this identification; the definition does not mention χ.
13. **The barred coordinates are conjugates.** `d, v` and the second half of η use `conj Q`, `conj (Q')`,
    `conj (Q'')`; M156 has independent barred variables that are conjugates for real data. `chartPoint` takes
    nine independent complex arguments (for track H); `frameQuotient` fills in the conjugates.

## 4. How the Lean represents things; junk values

- **Derivatives of fields and functions** are `fderiv`/`gradient`, zero where the function is not differentiable.
  In the statements B is C^∞ on the open N, so F, G, H, W are the true functions on N. `IsProfile` does not ask
  `U ⊆ N`; outside N it would constrain junk values. This makes the hypothesis harder to meet and changes
  nothing: `IsProfile B (U ∩ N) h w` follows, and the arc is in `U ∩ N`.
- **`deriv σ`, `deriv (deriv σ)`** at points of an open interval where `σ' = B ∘ σ`: true derivatives
  (`IsBishopFrameOn.differentiableAt_T` asks differentiability of `σ'`; for a pair it holds).
- **`deriv K` in `axisG`**: K is a combination of `σ''`, `e₁`, `e₂`, all differentiable on the arc, so it is the
  true derivative; `Level2` states the differentiability.
- **`deriv Q`, `deriv (deriv Q)` in `frameQuotient`**: Q is C^∞ on the arc for a C^∞ pair (the frame equation
  bootstraps), so these are true derivatives. `Bridge` asserts the differentiability of the coordinates of `P`.
- **Divisions in `chartPoint`**: by `K`, `K̄` (nonzero on the arc by Level 2, since `W ≠ 0`) and by `Q`, `Q̄`
  (`Bridge` assumes `Q ≠ 0`; `QZero` uses only `t` and `a`, which do not divide by Q). At `K = 0` Lean gives
  `t = 0`, `a = 0`; in `Bridge` no evaluation map exists there (reading 9); in `QZero` the junk case does not occur
  when Level 2 holds.
- **`Real.log (w p / w (1,0))`**: `w(1,0) ≠ 0` is a field of `IsProfile`; near (1, 0) the quotient is near 1, so
  the logarithm is the true one and its derivatives at (1, 0) are the true ones. (Lean's `log` of a negative
  number is the log of its absolute value; this case does not occur near (1, 0).)
- **`ContDiffAt ℝ ∞ h (1, 0)`** means: for every finite m, h is C^m on a neighbourhood of (1, 0), which may
  depend on m. This is weaker than C^∞ on one neighbourhood, so the statements are slightly stronger than the
  English text; they stay true, because the sources use finitely many derivatives of h and w (M156: h, w ∈ C⁴).
- **`partialFG f i j p`** is `iteratedFDeriv ℝ (i + j) f p` on i copies of (1, 0) and j copies of (0, 1); h, w and
  `log(w/w₀)` are C^∞ at (1, 0), so these are the partial derivatives, in any order.
- **`normalizedB`, `normalizedU`** divide and multiply by `‖B(γ 0)‖`, nonzero for a pair.
- **Frenet data** (`curvature`, `frenetNormal`, `frenetBinormal`, `torsion`): `frenetNormal` is zero where the
  curvature is zero; the top layer's statements must assume `curvature > 0` (closed curves: M156 Prop.
  `prop:field` (c)). My four statements do not use them.
- **`4 * (conj K * g).im`**: no junk.

## 5. The convention check

**By computation.**
`swarm/sw run M171 swarm/M171/check/convention_check.py` (8 s; output `convention_check.txt`, `ALL CHECKS PASS`,
244 lines `ok`). The script reads the frozen `lean/QS/Data/TStar4.lean` (decoding the base-24 term codes as
`TStarTerms.lean` describes) and computes everything else from the Taylor series of a harmonic potential χ at a
point of the axis, by the formulas of the four definition files and not by those of the sources: F, G, H, W; the
jets of h and w by solving `H = h(F, G)`, `W = w(F, G)` (with a residual check); the arclength curve and a Bishop
frame by series; K, Q, g, P and the fourteen constants. Then it checks (L2), `P' = 0 = D(P)` and
`R0 = R1 = R2 = R3 = 0`.

- A0: `χ = φ + z log R`, the field of the Lean witness; exact rational. `K = 1`, `Q = -i/2`, `g = -i`, `W = -4`,
  `h_F = 1`, `δ = 2i`, `P = (1, -i/2, i/2, -i, 0, 0, 0)`.
- A1-A3: three more axisymmetric potentials `φ + f(R, z)`, frames rotated by general constant angles; exact.
- B: two helical potentials `z + ε I₁(kr) sin(φ - kz)` (ε = 0.6, k = 1; ε = 0.35, k = 1.7); 60 digits, zero means
  below 1e-30. Here `u = Q'/Q ≠ 0`, `v ≠ 0` and `τ ≠ 0`.
- C: for arbitrary data satisfying (L2), the components t, c, d, a of `P' = D(P)` hold identically (sympy).
- Negative controls, each of which must fail and does on at least one field: the other frame orientation, Q
  conjugated, the sign of δ, the sign of W, `ω_F ↔ ω_G`, `u ↔ v` (this one passes on the axisymmetric fields, where
  `u = v = 0`, and fails on the helical ones).

**What it does not test.** All exact solutions known are Killing (axisymmetric or helical), and on them P is
constant. So `P' = D(P)` is tested at stationary points only; off them only its components t, c, d, a (case C).
The components `D u`, `D v`, `D η` and the four rows are tested as "they vanish at P", which tests the conventions
(a wrong sign or order fails) but not the bridge as a theorem. The sign of η is fixed by the frozen
`D_u = A + η - u²`, `D_v = A - η - v²` and tested by the control `u ↔ v`.

**In Lean, on the field of case A0.** The script computes with its own copy of the definitions. Two lemmas, used
by no statement, test the Lean definitions themselves on `B₁ = ∇(φ + z log R)`, the unit circle and the frame
(inward normal, `(0, 0, 1)`), for every profile `(U, h, w)` of `B₁` with `circle s ∈ U`:

- `QS.AxisWitness.level2_B1` (`lean/QS/Proofs/Level2_example.lean`): the four conclusions of `Level2` at s. On the
  way: `K = 1`, `Q = -i/2`, `g = -i`, `W = -4` on the circle, `h(1, 0) = 0`, and `∂_F h(1, 0) = 1` for every profile
  (`hF_B1`). These are the values of the script.
- `QS.AxisWitness.bridge_tcda_B1` (`lean/QS/Proofs/Bridge_example.lean`): the conclusion of `Bridge` in the
  components t, c, d, a, for every evaluation map at `P(s)`: `P` is constant, `δ = 2i`, `h_F = 1`, and the frozen
  `D_t, D_c, D_d, D_a`, decoded by Lean, vanish at `P = (1, -i/2, i/2, -i, 0, 0, 0)`. A wrong sign of δ or of W, or
  another order of the coordinates, would make this false. `IsChartPoint.map_specialize` gives the value of any
  frozen table at a point of the chart.

Not done in Lean: `D_u, D_v, D_η` and the rows on the example. They contain the other twelve constants (derivatives
of h up to order 4 and of `log(w/w₀)` up to order 3 at (1, 0)), and the rows have 381 KB of terms.

## 6. Witnesses

| Witness | Says | Proved |
|---|---|---|
| `QS.Bridge_witness` | the whole hypothesis block of `Bridge` can be met along a closed curve (arc over `a < b`, frame, profile, `Q ≠ 0`), with `P(s)` a point of the chart | yes |
| `QS.Level2_witness` | the whole hypothesis block of `Level2` can be met along a closed curve | yes, from `Bridge_witness` |
| `QS.Bridge_witness_axis` | there are a closed curve, a C^∞ pair along it, an arclength curve `σ` on all of ℝ and a frame with, at every s: `K = 1`, `Q = -i/2`, `P = (1, -i/2, i/2, -i, 0, 0, 0)`, and an evaluation map at `P(s)` exists | yes |
| `QS.QZero_witness_axis` | the same with `Q = 0`, `K = 1` at every s | yes |
| `QS.isChartPoint_exists`, `IsChartPoint.unique`, `IsChartPoint.ne_zero` | an evaluation map at `p ∈ ℂ⁷` exists iff `p_t p_c p_d ≠ 0`, and is unique | yes |
| `QS.QZero_witness` | the whole hypothesis block of `QZero` can be met (no closed curve) | no |

The example of the first three: the unit circle, `B₁ = ∇(φ + z log R)` on `{R > 0}`, `u = (-y, x, 0)`, `e₁` the
inward normal, `e₂ = (0, 0, 1)`. Its profile: F, G, H, W are functions of `(s, z) = (x² + y², z)`, the map
`(s, z) ↦ (F, G)` has the derivative `(a, b) ↦ (-a, -2b)` at (1, 0), and Mathlib's inverse function theorem gives
`h = H ∘ Ψ`, `w = W ∘ Ψ` with Ψ the local inverse (`exists_profile_B1`). The example of `QZero_witness_axis`: the
same with `B₀ = ∇φ`, the pair of `N_witness_pair`; there `W = 0`, so it has no profile.

`QZero_witness` is not proved. By M156's Theorem 1 its hypotheses cannot be met on a closed curve; the examples are
helically symmetric fields with a helical axis and vanishing quadrupole (M126 Lemma 6.1(iii), with `W = 4κ₀²τ₀ ≠ 0`),
given by modified Bessel functions or by the Cauchy-Kovalevskaya theorem, and Mathlib has neither.

"A strong hypothesis can hold": the strong hypotheses are `Q ≠ 0` on the arc (`Bridge`), shown by `Bridge_witness`
with all other hypotheses, and `Q ≡ 0` on the arc (`QZero`), shown by `QZero_witness_axis` on a closed curve without
the profile and stated in full by `QZero_witness`.

## 7. Proof sketch of `NOfInputs`, against M156; what of it Lean has checked

**Summary.** Steps 5 to 11 below are proved in Lean. What remains of the composition is one statement of the top
layer (steps 1 to 4), and `lean/QS/Proofs/Endgame_of_inputs.lean` proves

```
QS.N_of_inputs_of_flowBox : hTop → NOfInputs
```

where `hTop` is the following hypothesis, written out in the lemma (it is not a statement of `STATEMENTS.md`; it
is my reading of what M156 §§2-3 give, for the top-layer lane to take or change):

> For every closed curve `γ` (`IsClosedCurve γ L`), every C^∞ pair `(B, u)` along it (`IsPair ∞ γ N B u`) and
> every `t₀` with `IsEllipticAt γ B u t₀`, there are `N'`, `B'`, `u'`, `σ`, `e₁`, `e₂` with: `IsPair ∞ γ N' B' u'`;
> `IsAxisArc γ B' σ Set.univ`; `IsBishopFrameOn σ e₁ e₂ Set.univ`; for every `s₀ : ℝ` there are `a, b, U, h, w` with
> `s₀ ∈ (a, b)`, `IsProfile B' U h w`, `σ((a, b)) ⊆ U`; and there are `a, b, U, h, w` with `(a, b)` nonempty,
> `IsProfile B' U h w`, `σ((a, b)) ⊆ U` and `partialFG h 1 0 (1, 0) < 0` (that is, `h_F < 0`).

`QS.NOfInputs.proof` itself is left `sorry`, as the rules ask of a statement lane; with a proof of `hTop` it is one
line. No step needs a stronger form of `Level2`, `Bridge` or `QZero` than the statements give: this is now a
theorem of Lean for steps 5 to 11, and for steps 1 to 4 the three statements are not used at all.

Assume `Level2`, `Bridge`, `QZero`, `TStar4`. Let `(B, u)` be a C^∞ pair along a closed curve `γ`, elliptic at
`γ(t₀)`.

1. **Field step (Prop. `prop:field`).** `F = b²` is constant on Γ; ellipticity at one point gives `W = w₀ ≠ 0` on Γ
   and `κ > 0`. **[top layer, in `hTop`]**
2. **Normalization (end of §2).** `(B', u') = (B/b, b u)` is a C^∞ pair along γ with `‖B'‖ = 1` on Γ and the same
   `B × u`, hence the same β, elliptic at the same point. **[top layer, in `hTop`; `normalizedB`, `normalizedU`]**
3. **The arclength curve and the frame.** There is `σ : ℝ → Γ` with `σ' = B' ∘ σ` (so `IsAxisArc γ B' σ univ`), and
   a frame with `IsBishopFrameOn σ e₁ e₂ univ` (a linear ODE; `e₂ = T × e₁` then has `e₂' = -⟨T', e₂⟩ T`). K, Q, g,
   P are then functions on ℝ. **[top layer, in `hTop`: ODE existence; Mathlib has Picard-Lindelöf, global solutions
   of linear systems may need work.]** M156 works with frames on arcs and invariance under constant rotations
   instead; `hTop` could be weakened to frames on arcs at the price of that invariance in steps 8 to 11.
4. **Flow box (Prop. `prop:box` (a), (c)).** Every `s₀` has an interval `(a, b) ∋ s₀` and a profile `(U, h, w)`
   of `B'` with `σ((a, b)) ⊆ U`; and ellipticity at `γ(t₀)` gives `h_F < 0` for the profile of an interval around
   that point. **[top layer, in `hTop`: the inverse function theorem, the Poincaré lemma on a ball, the flow of u]**
5. **`h_F` is the same for all these profiles.** M156 takes this from Prop. `prop:box` (a) (the germ does not depend
   on the arc). It also follows from `Level2` alone: `g' = h_F K - 2ḡQ` and `K ≠ 0` give
   `h_F = (g' + 2ḡQ)/K` at s, an expression in the axis data; so the `h_F` of two profiles agree where their
   intervals overlap, and ℝ is connected. **Proved in Lean:** `QS.hF_eq_of_level2` (two profiles around one arc),
   `QS.hF_eq_of_mem` (two arcs with a common parameter), `QS.hF_eq_of_cover` (all profiles of a covered curve), with
   `QS.complexCurvature_ne_zero_of_level2`. So `h_F < 0`, in particular `h_F ≠ 0`, for every profile; `δ ≠ 0` is
   `IsProfile.w_ne_zero`. (The other twelve constants are not needed to agree, and `hTop` asks nothing of them.)
6. **`Level2`** on each interval: `K ≠ 0` (from `4 Im(K̄g) = W ≠ 0`), K and g differentiable, (L2).
7. **Constancy where `Q ≠ 0` (replaces Steps 1-2 of Prop. `prop:const`).** Let `(a', b') ⊆ (a, b)` with `Q ≠ 0` on
   it. `P(s)` has `t, c, d ≠ 0`, so the evaluation map `φ_s` exists (`isChartPoint_exists`). `Bridge` gives
   `P_i'(s) = φ_s(D κ (coord i))` and `φ_s(row κ j) = 0`. For every `f ∈ ChartRing`, `s ↦ φ_s(f)` is differentiable
   with derivative `φ_s(D κ f)` (the chain rule for Laurent polynomials; M156 Step 1, second bullet). By induction
   `φ_s(D^n (row κ j)) = 0` for all n, so `φ_s` vanishes on `J κ`, hence on its radical (ℂ is reduced). `TStar4` at
   κ gives `D κ (coord i) ∈ (J κ).radical`, so `P_i'(s) = 0`: P is constant on `(a', b')`. No Noetherian induction,
   no Nullstellensatz and no (C5) are used. **Proved in Lean** (`lean/QS/Proofs/Bridge_TStar4.lean`):
   `QS.hasDerivAt_polyEval` is the chain rule, `QS.const_of_rows` the argument for a curve in the chart, and
   `QS.frameQuotient_const_of_inputs : Level2 → Bridge → TStar4 → …` says: on an arc of a C^∞ pair with `Q ≠ 0` and a
   profile with `h_F ≠ 0` around it, the frame quotient is constant. In particular the quantified evaluation map of
   `Bridge` is usable.
8. **`Q ≠ 0` everywhere or nowhere (replaces Step 3).** Q is continuous (`QS.continuous_quadrupole`: B is C¹ and σ,
   e₁, e₂ are continuous). Near a parameter with `Q ≠ 0`, `Q ≠ 0` and P is constant (step 7), and `|c| = |Q|`. So
   `{s : |Q(s)| = |Q(s₁)|}` is open and closed for any `s₁` with `Q(s₁) ≠ 0`: it is ℝ. So either `Q ≠ 0` on ℝ and P
   is constant, or `Q ≡ 0` on ℝ. No uniqueness theorem for ODEs is needed. **Proved in Lean**, with step 9:
   `QS.constancy_of_inputs : Level2 → Bridge → QZero → TStar4 → …` (`lean/QS/Proofs/Constancy_of_inputs.lean`) is
   Prop. `prop:const`: t, a, c are constant on ℝ, and `Q ≡ 0` or (`Q ≠ 0` everywhere and P constant).
9. **`Q ≡ 0` on ℝ.** `QZero` on each interval of step 4: t and a are locally constant, so constant on ℝ; `c = 0`.
   (`QZero` is used only in this case, as M156 uses (C6).) **Proved in Lean**, inside `QS.constancy_of_inputs`.
10. **Riccati (Lemma `lem:riccati`), as far as (N) needs it.** From `K' = g - 2K̄Q`, `K ≠ 0` and t, a, c constant:
    `K' = (a - 2c) K`; `K K̄` constant gives `Re(a - 2c) = 0`; so `K' = iτK` with the real constant
    `τ = Im(a - 2c)`. **Proved in Lean:** `QS.exists_tau_of_const`. The third identity of the lemma is used only at
    `τ = 0`, in step 11; the general identity `h_F = x' + |a|² - 2ωτt` is not needed and not proved.
11. **Endgame (Prop. `prop:end`).** The vector `V = τ T + κ₁ e₂ - κ₂ e₁` (M156's `τ T + κ m`, written in the parallel
    frame, `K = κ₁ + iκ₂`) has `V' = 0`, and `⟨σ, V⟩' = ⟨T, V⟩ = τ`. Γ is bounded, so `τ = 0`
    (`QS.tau_eq_zero_of_isBounded`; no Frenet frame and no torsion are needed, and M156's integral over a period
    is replaced by boundedness). Then `K' = 0`, `a = 2c`, `g = aK` is constant, and `g' = h_F K - 2ḡQ` gives
    `h_F = 2āc = |a|²`; `a ≠ 0` because `4 Im(K̄g) = W ≠ 0` (`QS.hF_eq_normSq_of_const`). So `h_F > 0` for every
    profile (`QS.hF_pos_of_inputs`), against `h_F < 0`. **Proved in Lean.** (M156 writes `h_F = x² + ω²t²`; this
    is `|a|²` since `y = ωt`. On the example of §5, `a = -i` and `h_F = 1`: the same identity.) That the curve is a
    circle is not needed for (N).

**Does any step need more than the three hypotheses say?** No. Three remarks:

- `Bridge` is used with the profile of a small interval and that profile's constants; the independence of all
  fourteen constants of the profile is not needed (step 5 needs it for `h_F` only, and gets it from `Level2`).
- `Bridge` must hold on every subinterval with `Q ≠ 0` of an interval that has a profile; the Lean statement
  quantifies over all `(a, b)` and so covers this.
- The hypotheses give no regularity of P beyond differentiability, and the proof needs none (M156's bootstrap in
  Lemma `lem:orbit` (a) is inside `Bridge`).

What the Lean proof of steps 5 to 11 uses of the pair beyond the three statements: `B` is C¹ on the open set N
(for the continuity of Q), the closed curve is bounded, and the definitions. `u` enters only through `IsPair` as a
hypothesis of the statements.

## 8. What could not be stated; what Mathlib lacks

Everything the brief asks is stated. Missing in Mathlib, and therefore quantified or left to the top layer:

- Bishop (parallel) frames and Frenet frames of space curves; the frame is quantified with its defining equations.
- The Poincaré lemma (`curl B = 0` on a ball gives `B = ∇χ`); the statements do not mention χ.
- The flow box: existence of the profile for a general pair (inverse function theorem applied to `(χ, F, G)`, and
  the flow of u). For the axisymmetric example the profile is constructed (§6).
- Modified Bessel functions, for the helical fields of the witness of `QZero`.
- "A closed curve with constant curvature and torsion is a circle": not needed for (N). What (N) needs, `τ = 0`,
  is proved in the parallel frame (`QS.tau_eq_zero_of_isBounded`, §7 step 11). Theorem 1 (the circle) still needs
  the rest, in the top layer.

## 9. For the users of the definitions

- **Top layer.** `IsAxisArc` and `IsBishopFrameOn` take a set of parameters: `Set.univ` for a closed curve,
  `Set.Ioo a b` for an arc. The evaluation map at `P(s)` is `QS.chartEval` with `QS.isChartPoint_chartEval`
  (`lean/QS/Proofs/AxisData_lemmas.lean`). `fieldDeriv B f` is `B(f)`; `IsProfile.W_ne_zero` is `W ≠ 0` on U.
  For the composition: `lean/QS/Proofs/Endgame_of_inputs.lean`, `QS.N_of_inputs_of_flowBox`, states what is left
  to prove for `NOfInputs` (§7). Its hypothesis uses a frame on all of ℝ for the normalized pair; the lemmas
  `QS.constancy_of_inputs` and `QS.hF_pos_of_inputs` take the curve, the frame and a cover by profiles as
  hypotheses and can be used separately.
- **Track H.** `quadrupole` is defined from `DB` in the frame, not from χ: the lemma to prove is that for
  `B = ∇χ` the degree-2 part of χ in the coordinates `x = σ(s) + y₁ e₁ + y₂ e₂` is `½(Q ζ̄² + Q̄ ζ²)`,
  `ζ = y₁ + i y₂`. `chartPoint` takes the nine jets `K, K̄, g, Q, Q̄, Q', Q̄', Q'', Q̄''`
  as independent arguments.
- **Possible addition before freezing.** A predicate "F is 1 on the curve" exists as `IsNormalizedAlong`; the
  statements use the arc's own `norm_B` instead.

## 10. Names, rules, memory

- Statement names are the brief's. Definition names are mine; `IsBishopFrameOn` (not `IsBishopFrame`) because it
  takes the parameter set.
- Witness names: `X_witness` is the full hypothesis block of X; `X_witness_axis` is the block without the profile,
  with explicit values of the axis data.
- Memory: 5 GB was enough for every build and for `lean/check.sh`.
- Rules: nothing found wrong or missing.
