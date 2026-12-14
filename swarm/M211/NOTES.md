STATUS 10:25 | now: even_profile (1D Morse + Whitney), time-boxed to 13:15 | since last: rank-zero estimates and linear return proved; only even_profile open; check.sh PASS; result.md drafted | next: even_profile, final check, result.md

# M211 notes (06 `QS.PrimitiveRanks`)

## Plan and state

`lean-pressure/QS/Proofs/PrimitiveRanks.lean` assembles 06 from five lemmas in namespace `QS.PrimitiveRank`:

| clause | lemma | module | state |
|---|---|---|---|
| quotient area | `hamiltonianProjection` | `PrimitiveRankProjection` | proved |
| rank and signature | `exists_signature` | `PrimitiveRankSignature` (+ `PrimitiveRankHessian`) | proved |
| uniform estimates | `coreEstimates` | `PrimitiveRankEstimates` | proved |
| rank zero: cubic | `cubic_of` | `PrimitiveRankCubic` | proved |
| rank zero: estimates | `zeroEstimates_of` | `PrimitiveRankZero` | proved |
| rank zero: linear return | `linearReturn_of` (+ `zeroRankData`) | `PrimitiveRankReturn` | proved |
| ranks one and two | `signedLabel` | `PrimitiveRankLabel` | proved modulo `even_profile` (1D Morse + Whitney even) |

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

## Log

- 09:44 estimates: leaf relation `A' + A μ̃/F + λ̄ a = 0` from 03's averaged identity at ∇s; secant identity;
  slope bound by MVT along ±∇F at a core point (`Axial.two_rays`); `Bλ = κ BF/F²` via ∇Ψ = B×K and
  dF(K) = 0. Constant `2C₁/A₀ + C₁|M_F| + |Λ| + C₁|M_F|² + C₁ + 1`.
- 10:03 cubic: `Q_w = D²(∂_w Ψ)(x)`; diagonal zero by `pos_on_ray` on ∂_bΨ + two rays; polarization.
  Note: under the module system `E3 →L E3 →L E3 →L ℝ` gets no `NormedAddCommGroup` instance (the instance
  unification needs non-exposed bodies), so triple operator spaces are avoided.
- 10:07 rank-zero estimates: three mean value steps on a ball (`ball_step`) on `iteratedFDeriv k Ψ`, k = 3, 2, 1;
  the rest from `A B − F K = B × ∇Ψ`, `dF(K) = 0` and the uniform estimates.
- 10:13 linear return: `axis_eq_orbit`, `DB = (F₀/A₀)DK + (dF/F₀)B` on Γ, explicit ξ; M194 `hasDerivAt_fderiv_apply`.
- 10:20 check.sh PASS; 06 `sorry: QS.PrimitiveRank.even_profile` only.
