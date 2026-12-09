# X96 · light statement review

Light statement review of lane X96 at worktree head `d5b6c1b` (branch `X96`), following
`rules/lean/STATEMENT_REFEREE_LIGHT.md`. Lean was run on cores 0-1 with a 2 GB cap and `LEAN_NUM_THREADS=1`. 2 GB was
enough for every check: the composition check peaked at 1.34 GB.

## Verdicts

| Statement | File | Verdict |
|---|---|---|
| `QS.TopInputs` | `lean/QS/Statements/TopInputs.lean` | **FAITHFUL** |
| `QS.NOfInputsOfTopInputs` | `lean/QS/Statements/NOfInputsOfTopInputs.lean` | **FAITHFUL** |

No Lean edit is needed. The register rows (`lean/STATEMENTS.md` l. 90-91) are correct as written: `light`,
`draft X96`, and the sources.

### `QS.TopInputs`

**It is `hTop`, term for term.** `review/compose.lean` unfolds `QS.TopInputs` and nothing else. It then checks with
`with_reducible rfl` that the type of M171's `QS.N_of_inputs_of_flowBox` equals `TopInputs → NOfInputs`. The check
passes (`review/compose.txt`). The negative control `review/control.lean` runs the same check on a copy whose last
comparison is `≤ 0` in place of `< 0`, and it fails as it should (`review/control.txt`). So `TopInputs` says exactly
what M171's referee read against M156 §§2-3 (`swarm/M171/REVIEW.md` §5). The Lean also says the decisions already
taken:
- the frame is on all of ℝ (A3): `IsAxisArc … Set.univ`, `IsBishopFrameOn … Set.univ`, with no periodicity of
  `e₁` or `e₂`;
- the regularity is `IsPair ∞`, as in the frozen `QS.N`; the `∞` elaborates to `↑⊤`, that is C^∞, not `ω`;
- it is a single statement, which the brief allows.

**Reading against the source, definitions unfolded.**
- Hypotheses: a closed embedded C¹ curve, a pair `IsPair ∞` on an open `N ⊇ Γ`, and definiteness of `β` at one point
  `γ(t₀)` on the normal plane. This is M156 Cor. `cor:N` with "elliptic at a point of the curve". The quantifier
  order is the same as in `QS.N`.
- Conclusion: there exist a C^∞ pair `(B', u')` along the same γ; a parametrization `σ : ℝ → Γ` with `σ' = B'∘σ` and
  `|B'∘σ| = 1`; a parallel frame on ℝ; a profile `(U, h, w)` of `B'` along an open interval through every parameter;
  and one profile along a nonempty interval with `∂_F h(1, 0) < 0`. This is the source's output (Prop. `prop:field`
  (a)-(c), the normalization after it, Prop. `prop:box` (a)-(c), the frame of §1/§4), weakened in harmless ways:
  existential fields, and no germ-independence or `h_G = 0`. The endgame does not need those (M171 proves the
  composition without them).
- Junk values: none. `β` is the `fderiv` of `B × u` at a point of the open `N`, where `B` is C^∞ and `u` is C¹. The
  normal plane is defined because `deriv γ ≠ 0`. `partialFG h 1 0 (1,0)` is a real derivative, because `IsProfile`
  makes `h` C^∞ at `(1, 0)`. In the conclusion, junk values in `fieldF/G/H/W` off `N'` could only help the prover
  through the choice of `U`. They cannot change the sign of `∂_F h(1, 0)`: on any valid `U` that meets the curve,
  `(F, G)` is a submersion near `Γ`, so the germ of `h` at `(1, 0)` is determined by `B'`.

**Is it plausibly true as stated? Yes.** I re-derived each part against `swarm/M156/composition.tex`; the details
are below. Two general remarks first:
- (N) implies `TopInputs`, because the hypotheses of `TopInputs` are a counterexample to (N). So a false
  `TopInputs` would already falsify (N), and the route through `NOfInputs` cannot be vacuous for that reason alone.
- The real content is that M156 §§2-3 prove `TopInputs` without (T) and without (N). They are elementary
  differential calculus, so a proof of `TopInputs` must not go through (N).

The derivation:
- `(B', u') = (B/b, b u)` with `N' = N` and `b = |B(γ 0)| > 0` (`IsPair.B_ne_zero`). Every condition of `IsPair` is
  either linear or `u'·B' = 1`, so it survives the scaling, and `B' × u' = B × u` leaves `β` unchanged.
  `|B'| = 1` on Γ holds by `prop:field` (a). Its proof is Cartan's formula for `u(F) = 0`, then `u = B/F` on Γ, so
  `B(F) = 0` and `F` is constant on the connected Γ. It needs only `B ∈ C²` and `u ∈ C¹`, which `IsPair ∞` gives.
- σ: write `B'∘γ = λ γ'`, where `λ = ⟨B'∘γ, γ'⟩/|γ'|²` is continuous, L-periodic and has no zero. Then
  `Φ(θ) = ∫₀^θ dt/λ` is a C¹ bijection ℝ → ℝ. With `θ = Φ⁻¹`, the curve `σ = γ∘θ` has `σ' = λ(θ)γ'(θ) = B'∘σ`, and it
  is C^∞ by bootstrap. This also works when γ is only C¹, and it needs no ODE uniqueness.
- The frame: `e' = -⟨T', e⟩ T` is linear with continuous coefficients (`T' = DB'(σ)B'(σ)`), so it has a solution on
  all of ℝ. `⟨T, e₁⟩` and `|e₁|` are constant. Then `e₂ := T × e₁` has `e₂' = T' × e₁ = -κ₂ T = -⟨T', e₂⟩ T`, which
  is the last field of `IsBishopFrameOn`.
- Profiles through every parameter: apply `prop:box` (a) to a short compact arc around `σ(s₀)`. The arc must be
  shorter than a full turn, because the potential χ is multivalued around Γ (`∮ B'·dx` = the length ≠ 0). The `∃`
  over `(a, b)` lets the prover choose such an arc. Take `U ⊆ N ∩ {W ≠ 0}`. Then `h` and `w` are C^∞ near `(1, 0)`:
  `F, G, H, W` are C^∞, and `(F, G)` restricted to a transversal disc is a local diffeomorphism. Values of `h` and `w`
  away from `(1, 0)` are irrelevant.
- `∂_F h(1, 0) < 0` is the delicate step, and I agree with the lane on this. `prop:field` (c) gets `W(p) ≠ 0` from
  ellipticity at the single point `p = γ(t₀)`. The chain is: κ > 0 on the closed Γ, from the invariance of `dF` under
  the C¹ flow of `u`; then `Z_p = ∇F × B ≠ 0` in `Π_p`; then `W(p) = -β_p(Z_p, Z_p)`. Next, `prop:box` (b): on `U`,
  `B × u = λ∇F + μ∇G` with `λ = h/w` and `μ = -G/w`, and both vanish at `p` because `h(1,0) = H(p) = 0` and
  `G(p) = 0`. So `w₀β_p = h_F dF⊗dF + h_G dG⊗dF - dG⊗dG`; I re-derived this. On `Π_p`, the map `(dF_p, dG_p)` is an
  isomorphism, so `β_p|Π_p ≅ diag(h_F, -1)/w₀`. This is definite iff `h_F < 0`, for either sign of `w₀`. The
  profile through `σ⁻¹(p)` therefore gives the last conjunct.

### `QS.NOfInputsOfTopInputs`

`TopInputs → NOfInputs`, that is `TopInputs → Level2 → Bridge → QZero → TStar4 → N`. It is the statement of M171's
`QS.N_of_inputs_of_flowBox`, with the four frozen inputs in the frozen order. In fact it is already proved:
`fun h => QS.N_of_inputs_of_flowBox h` checks, with only `propext`, `Classical.choice` and `Quot.sound`
(`review/compose.txt`). The brief said "stated, not proved", so the `sorry` in `QS/Proofs/NOfInputsOfTopInputs.lean`
is as instructed. Once the statement is frozen, a one-line proof closes it (see below).

## Ambiguities for the user (one line each)

- U1. Fields in the conclusion: existential `(N', B', u')` (Lean) or the explicit normalization
  `normalizedB/normalizedU`. The existential form is weaker, so easier to supply, and it is all the endgame uses.
  **Keep the existential.**
- U2. The negative profile: on some nonempty arc (Lean) or on the arc through `σ⁻¹(p)`. Any arc is weaker, and M171
  propagates the sign itself (`hF_eq_of_cover`). **Keep.**
- U3. Ellipticity: only "elliptic at p ⇒ h_F < 0" (Lean) or the plan's "⇔" (plan track M, item 1). Only ⇒ is
  consumed. **Keep ⇒.** Put the ⇔ in a separate flow-box lemma only if the proof lane wants one.
- U4. One bundled statement (Lean) or the field step and the flow box as two statements (the plan, M1a). The bundle
  is exactly `hTop`, so the composition is already proved. **Keep the bundle.** Split statements can be lemmas of the
  proof lane.

(The frame on ℝ, A3, is a decision already taken; the Lean says it.)

## Optional edit (docstring only, meaning unchanged)

- E1. `lean/QS/Statements/TopInputs.lean`, first docstring line. The README asks for a graph id in the docstring.
  Replace
  `/-- M156, \`swarm/M156/composition.tex\` §§2–3 (field step and flow box), in the form of`
  by
  `/-- M156, \`swarm/M156/composition.tex\` §§2–3 (field step and flow box; graph [f27f23fa], M156 Theorem 1), in the form of`.

## Check

- `SW_CORES=0-1 SW_MEM_GB=2 LEAN_NUM_THREADS=1 SW_TIMEOUT=3600 swarm/sw lean X96 lean/check.sh` on `d5b6c1b`:
  **PASS**. The register has 82 rows, 80 of them frozen, and every hash matches. There are 0 forbidden constructs.
  `lake build` exits 0, with 19 `sorry` declarations, all in `QS/Proofs/`. 2,473 declarations were checked, with
  only the allowed axioms. `QS.TopInputs.proof` and `QS.NOfInputsOfTopInputs.proof` are drafts, each depending on its
  own named `sorry`. Transcript: `review/check_referee.txt`.
- `review/compose.lean`: passes, with the standard axioms only, at a peak of 1.34 GB. `review/control.lean`: fails
  with one error, as expected.

## For the graph and other lanes

- Graph: nothing changes.
- `QS.NOfInputsOfTopInputs.proof` needs no proof lane. Once the statement is frozen, its proof is
  `fun h => QS.N_of_inputs_of_flowBox h` (the file then needs `public import QS.Proofs.Endgame_of_inputs`).
- Track M proof lanes (M1b/M1c): proving `TopInputs` needs four things:
  - the field step;
  - the flow box (on short arcs, inside `N ∩ {W ≠ 0}`);
  - the arclength reparametrization `σ = γ∘Φ⁻¹` of a C¹ curve;
  - the global parallel frame, from a linear ODE on ℝ.

  So it uses the M1b curve library as well as M1c, and no input beyond M156 §§2-3 and calculus.
- Plan M1a: `TopInputs` replaces the separate "field step (Prop. 6)" and "flow box (Prop. 7, ⇔)" statements for the
  purpose of the composition (U3, U4). If the orchestrator still wants them, they are new statements, not edits of
  X96. The plan's "Prop. 7" is Prop. 8 (`prop:box`) of the current `composition.tex` (M171 REVIEW E3).
