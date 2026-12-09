# Lean statement lane X90: (N) and its definitions

**Rules:** `rules/lean/STATEMENT_LANE.md`.

**Statements:** all careful. The rows are planned in `lean/STATEMENTS.md`; file names there are proposals: fix them
and say so in `result.md`.
- `QS/Defs/Space.lean`: `QS.E3`, the cross product on `E3`, curl and divergence of a vector field on `E3`.
- `QS/Defs/Curves.lean`: closed embedded C^1 curves in `E3`, with the tangent and the normal plane at a point.
- `QS/Defs/Pairs.lean`: a pair (B, u) along a closed curve Γ: fields on an open neighbourhood of Γ with B C^∞, u C^1
  and the conditions (eq:pair) of `swarm/M156/composition.tex` §0; Γ elliptic at a point p of Γ ("Ellipticity
  without ψ" there: the bilinear form β_p(v, w) = ⟨D_v(B × u)(p), w⟩, restricted to the normal plane at p, is
  definite).
- `QS/Statements/N.lean`: `QS.N`: no pair along a closed curve is elliptic at a point of the curve. Source:
  `swarm/M156/composition.tex` §0, Corollary 2 (cor:N), with B C^∞ in place of C^6; graph [2f15dd88]
  (`knowledge/graph/2f15dd88.md`); the original (N) in `swarm/M126/BRIEF.md`.
- The witnesses (`rules/lean/STATEMENT_LANE.md`): `QS.N_witness_pair` (every hypothesis of (N) but ellipticity can be
  met) and `QS.N_witness_elliptic` (ellipticity can hold, for fields that drop some other hypothesis of (N); which
  one is your choice).

**Decisions already taken:**
- (N) with B in C^∞, u in C^1, along a closed embedded C^1 curve, definite at one point (the user, 8 Dec). The C^6,
  C^2 and C^1 forms follow from Weyl's lemma later; Weyl's lemma, the C^1 form and (T) are not part of this lane.
- `QS.N` is unconditional. Corollary 2 assumes (T) at h_F ≠ 0; that is an input of its proof, to be formalized
  later, not a hypothesis of `QS.N`.
- Ellipticity through β_p (no primitive ψ). It agrees with the Hessian of ψ of [2f15dd88] where dψ = (B × u)·dx;
  flag the choice in `result.md`.

**Small proofs:** the witnesses. If a witness proof grows long, leave its proof `sorry` and say so.

**Setup:** cores 0-3; memory 5 GB: you run inside a capped scope of that size, Codex included, and `swarm/sw lean`
uses it (`SW_MEM_GB` does not apply); worktree `~/Code/mhd_wt/X90` (branch `X90`); time limit 5 h from the start
named in your prompt.
