# M211 result: 06 `QS.PrimitiveRanks.proof`

No GAP found. No proposed change to a frozen statement.

## Status

`QS.PrimitiveRanks.proof` (`lean-pressure/QS/Proofs/PrimitiveRanks.lean`) is **proved**, with no sorry and no
named sorry lemma. `check.sh` reports `QS.PrimitiveRanks.proof  frozen  proved` and PASS.

| clause of 06 | lemma | module | state |
|---|---|---|---|
| quotient area (`HasHamiltonianProjection`) | `hamiltonianProjection` | `PrimitiveRankProjection` | proved |
| uniform estimates (`HasCoreEstimates`) | `coreEstimates` | `PrimitiveRankEstimates` | proved |
| rank and signature | `exists_signature` | `PrimitiveRankSignature`, `PrimitiveRankHessian` | proved |
| rank zero: cubic | `cubic_of` | `PrimitiveRankCubic` | proved |
| rank zero: six cubic estimates | `zeroEstimates_of` | `PrimitiveRankZero` | proved |
| rank zero: identity linear return | `linearReturn_of` | `PrimitiveRankReturn` | proved |
| ranks one and two (`HasSignedLabel`) | `signedLabel` | `PrimitiveRankLabel` | proved |
| one-variable even-profile step | `even_profile` | `PrimitiveRankProfile` | proved |

All helper modules are `QS/Proofs/PrimitiveRank*.lean`; all lemmas are in namespace `QS.PrimitiveRank`. No further
proof task remains for 06 (the witness is a separate lane).

## Routes (and departures from the sources)

- **Projection.** `(q, Z) = DX(0,z)⁻¹(B/F)(X(0,z))`, `j` the quotient density at longitude 0. Longitude independence
  from `DX(v,z) = DΦ_v ∘ DX(0,z)` and the invariances in `HasCoreData`; `j ≠ 0` and its invariance by triple products
  (`triple_map`: the triple product scales by `det`). `q(0,0) = A₀⁻¹` from `K = (A₀/F₀)B` on `Γ`.
- **Uniform estimates** (S6 Appendix C, Q5 §2c). On the band, 03's averaged identity at `∇s` gives the leaf relation
  `A' + A μ̃/F + λ̄ a = 0`, `μ̃ = dp(∇s)/|∇s|²` constant on leaves (M194 `level_deriv_eq`). Hence on a leaf of nonzero
  speed `λ̄` is affine in `1/F` with slope `−κ`, `κ = A μ̃/a` (`secant_eq`). The slope bound `|κ| ≤ M/m` comes from
  the mean value theorem on the line through a core point along `∇F = 2F₀k ≠ 0` (M203 `Axial.two_rays`), not from
  a compactness argument over leaves. Then `dp = (μ̃/a) dΨ`, `dA = (A'/a) dΨ = (−κ/F − λ̄) dΨ`, and
  `Bλ = κ BF/F²` (M194 `fderiv_parallelCurrentCoeff`, `∇Ψ = B × K`, `dF(K) = 0`). At zero speed 03's `zero_speed`
  gives `dp = dA = 0`; on `Γ` all of `dp, dA, dΨ` vanish.
- **Rank and signature.** Hessian transported by `DΦ_v` at critical points (`rank_transport`), no opposite signs on `Γ`
  by rays and leaves (`no_opposite_signs`), kernel contains `K` (`hessian_tangent`), rank-nullity.
- **Rank zero.**
  - *Cubic.* With `Q_w = D²(∂_wΨ)(x)` (so `D³Ψ(x)(u,v,w) = Q_w(u,v)`): if `Q_b(b,b) ≠ 0` then `σ ∂_bΨ` has a strict
    minimum along `b`, so `Ψ − Ψ₀` changes sign across `x` on the line `x + r b`; every small leaf meets both rays
    with one value of `Ψ`, a contradiction (`no_odd_line`). Symmetry and polarization (`cubic_polarize`) give `Q = 0`.
  - *Estimates.* Three mean value steps on the ball around a nearest core point (`ball_step`, with
    `‖D iteratedFDeriv k‖ = ‖iteratedFDeriv (k+1)‖`) give `|dΨ| ≤ M d³`. Then `dp, dA, Bλ` by the uniform estimates,
    `A·BF = dF(B × ∇Ψ)` and `Y − K/A = (B × ∇Ψ)/(AF)` from `A B − F K = B × ∇Ψ`.
  - *Linear return.* The axis is `γ(t) = Φ_{F₀t/A₀}(γ 0)` (`axis_eq_orbit`). Along `Γ`, `DB = (F₀/A₀)DK + (dF/F₀)B`
    (differentiate `A B − F K = B × ∇Ψ`; `∇Ψ = D∇Ψ = dA = 0` on `Γ`). Then
    `ξ(t) = DΦ_{F₀t/A₀}(γ 0)w + (t dF(w)/F₀) B(γ t)` solves the variational equation (M194 `hasDerivAt_fderiv_apply`)
    and `ξ(L) − w = (L dF(w)/F₀) B(γ 0)`, since `Φ` at the full period is the identity (`free`).
- **Signed label.** `g = σ(ψ − Ψ₀)` from `radial`; `a ≠ 0` below a level because every small leaf meets a ray where
  `σ ∂_rΨ > 0`; `σa > 0` from `g → 0` at the core end (`pos_of_limit`); profiles by `even_profile`, applied on the
  diameter `r ↦ x + r b` through a core point with `φ(r) = σ(Ψ(x + r b) − Ψ₀)` and `f` the pairing resp. the pressure
  (equal values of `φ` lie on one leaf or on `Γ`).
- **Even profile** (X162 §3 in one variable; departure: no Morse coordinate `ρ = √φ` and no Whitney theorem). With
  `r₊` the inverse of `φ` on `[0, r₁]`, `G = f ∘ r₊` directly. Hadamard division (`hadamard`, via
  `ContDiffOn.parametric_intervalIntegral` on `∫₀¹ h'(tr) dt`) gives `φ' = r Hφ`, `Hφ(0) = φ''(0) > 0`. Cauchy's mean
  value theorem (`inverse_slope`) gives `(g ∘ r₊)' = Dg ∘ r₊` within `[0, δ)` with `Dg = Hg/Hφ`, `g' = r Hg`. The
  class "smooth on `(−r₁, r₁)` and equal wherever `φ` is" is closed under `g ↦ Dg`: `g'(0) = 0` by Rolle between
  the two roots of `φ = u`, and `Dg ∘ r₊ = Dg ∘ r₋` by uniqueness of the one-sided derivative of
  `g ∘ r₊ = g ∘ r₋` (`r₋` by reflection). Induction over `contDiffOn_succ_iff_derivWithin` on `Ico 0 δ`.

## Applications in 09, 12, 17

09 (`ZeroHessianMoments`) uses 06 with `HasPrimitiveSignature Γ K Ψ 0 σ`; 12 and 17 with ranks 1 and 2. Since `Γ`
is nonempty the rank `d` in 06 is unique, and for `d ≥ 1` the sign `σ` is unique (a nonzero semidefinite form fixes
its sign), so each application can recover the branch of 06 it needs; the rank-zero estimates are stated on an
open `W ⊇ Γ` with `0 < A` there, as 09 needs. No mismatch found.

## Observations

- The projection clause uses only the three invariances (strength, field, volume) of `HasCoreData`
  (confirms X174's note); `commute` and `solenoidal` are not used anywhere in 06.
- `HasCoreEstimates` holds with the explicit constant `2C₁/A₀ + C₁|M_F| + |Λ| + C₁|M_F|² + C₁ + 1`, `C₁` the slope bound.
- The linear return needs only `D∇Ψ = 0` on `Γ` (the rank-zero hypothesis) and gives the explicit tangential
  defect `c = L dF(γ0)(w)/F₀`.
- In the cubic step the leaf topology (both rays of every line meet every small leaf) replaces any Taylor argument.
- Lean: under the module system `E3 →L E3 →L E3 →L ℝ` gets no `NormedAddCommGroup` instance (instance unification
  needs non-exposed bodies), so third derivatives are handled as `cubicForm` or through `iteratedFDeriv`.
- Reusable: `ball_step`, `cubic_polarize`, `fderiv_dir_apply`, `iteratedFDeriv_three_apply`,
  `fderiv_action_generator` (`DΦ_v K = K ∘ Φ_v`), `axis_eq_orbit`, `norm_cross_le`, `field_combination`,
  and the one-variable `hadamard`, `inverse_slope`, `even_profile` (`PrimitiveRankProfile`, Mathlib only).
