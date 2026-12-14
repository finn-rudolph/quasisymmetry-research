STATUS 09:31 | now: check 09/12/17 applications, then signed label | since last: projection and signature clauses proved (no sorry) | next: signed label modulo a 1D even-profile lemma, then estimates

# M211 notes (06 `QS.PrimitiveRanks`)

## Plan and state

`lean-pressure/QS/Proofs/PrimitiveRanks.lean` assembles 06 from five lemmas in namespace `QS.PrimitiveRank`:

| clause | lemma | module | state |
|---|---|---|---|
| quotient area | `hamiltonianProjection` | `PrimitiveRankProjection` | proved |
| rank and signature | `exists_signature` | `PrimitiveRankSignature` (+ `PrimitiveRankHessian`) | proved |
| uniform estimates | `coreEstimates` | `PrimitiveRankOpen` | sorry |
| rank zero | `zeroRankData` | `PrimitiveRankOpen` | sorry |
| ranks one and two | `signedLabel` | `PrimitiveRankOpen` | sorry |

## Routes

- Projection: `(q, Z) = DX(0,z)⁻¹ (B/F)(X(0,z))`, `j = quotientDensity` at longitude 0; longitude independence from
  `DX(v,z) = DΦ_v ∘ DX(0,z)` and the invariances of HasCoreData; `j ≠ 0` and density invariance by triple
  products (`triple_ne_zero`, `triple_map`: triple product scales by det).
- Signature: `inner_hessian` (⟨u,Hv⟩ = D²Ψ v u), `hessian_tangent` (∇Ψ = 0 along the orbit), `rank_transport`
  (D²Ψ transported by DΦ_v at critical points, kernels correspond, rank-nullity), `no_opposite_signs`
  (`pos_on_ray` + M203 `exists_leaf_on_ray` + Ψ = ψ(s) on leaves), `eq_zero_of_semidefinite`, `rank_le_one`.

## Ideas for the open parts

- Signed label: g = σ(ψ − Ψ₀) with ψ from `radial`; a ≠ 0 below t₁ since every small leaf meets a ray with
  σ∂ᵣΨ > 0; sign of σa from ψ → Ψ₀ at the core end; profiles from a 1D lemma (Morse in 1D + Whitney even).
- Estimates: dp = μ dΨ, dA = ν dΨ on nonzero-speed leaves; secant of λ̄ vs 1/F on opposite rays at a core
  point (dF ≠ 0 on all of Γ: curvature_pos and axial) bounds Aμ; Bλ = μ A G / F² from M194's
  `fderiv_parallelCurrentCoeff`.
