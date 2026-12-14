STATUS 13:25 | now: full check.sh running (first full build of the worktree, SW_TIMEOUT=3600) | since last: 09 signed witness assembled; proved except the two named open lemmas exists_signedLabel (X154 convergent label) and exists_signedSolid (solid + Boozer charts, as M214) | next: prove parts of exists_signedSolid (label topology from the Hessian), result.md
# M224 notes

## State (13:25)

`QS.ZeroHessianMoments_witness.proof` (`lean-pressure/QS/Proofs/ZeroHessianMoments_witness.lean`)
builds. It uses exactly two named `sorry` lemmas, both in
`lean-pressure/QS/Proofs/ZeroMomentExampleLabel.lean`:

- `exists_signedLabel : ∃ W v, IsSignedLabel W v` — X154 (87)–(89) at k = 2. `IsSignedLabel`
  records: open rotation-invariant `W ⊇ Γ` in `q > 0`; `v` smooth and rotation invariant;
  `curl (rankOneField (v²)) = 16 v K` on `W`; on `Γ`: `v = 0`, `dv = 0`,
  `D²v(w₁,w₂) = 2(⟨x,w₁⟩⟨x,w₂⟩ + w₁₂ w₂₂)`.
- `exists_signedSolid h : ∃ W b, W ⊆ W₀ ∧ SignedSolid v W b ∧ ∀ ε = ±1, SignedCharts v W b ε` —
  the small solid (open solid torus, image `(0,b)`, regular, compact connected leaves, enclosed,
  shrinking) and per-leaf primitive representations with the rotation as angular orbit.

Proved modules (all new, namespace `QS.ZeroMomentExample`):

| module | content |
|---|---|
| `ZeroMomentExampleLabel` | the two structures and the two open lemmas |
| `ZeroMomentExampleCircle` | η = (cos, sin, 0): Frenet data (k = 1, N = −η, L = e_z, τ = 0), closed curve, range Γ |
| `ZeroMomentExampleField` | B = rankOneField(εv²): smooth, B·K = 1, B = K on Γ, rotation equivariance (gradient_rot, cross_rot) |
| `ZeroMomentExampleBalance` | curl B = 16εvK, force balance with p = p₀ − 32v³/3 (ε² = 1), div rankOneField Ψ = 0 for any C² Ψ off the z-axis, IsEquilibrium |
| `ZeroMomentExampleCurrent` | λ = 16εv/F, λ = dλ = 0 on Γ, V = e_z on Γ, d(Vλ)(w) = 32ε w₂ on Γ |
| `ZeroMomentExampleQuartic` | iteratedFDeriv on the diagonal = iterated directional derivative; D⁴(εv²)[d⁴] = 6ε(D²v[d,d])² where v = dv = 0 |
| `ZeroMomentExampleMoments` | HasPhysicalMoments with E = 1/4, λ₀ = γ = 0, m ≡ 1, (α,β) = (4ε,−4ε), quartic ε(4,−2,4/3,−1,1) |
| `ZeroMomentExampleFilling` | rank-zero signature, regular label, extended action, IsAngularFilling, HasCoreData |

Notes for a successor:
- `prim ε v = fun x => ε * v x ^ 2` and `pres p₀ v = fun x => p₀ - 32 * v x ^ 3 / 3` are defeq
  to the witness's `let`s.
- The full `check.sh` needs `SW_TIMEOUT=3600` the first time (whole worktree build).
