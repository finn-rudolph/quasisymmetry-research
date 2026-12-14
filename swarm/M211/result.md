# M211 result: 06 `QS.PrimitiveRanks.proof`

No GAP found. No proposed change to a frozen statement.

## Status

`QS.PrimitiveRanks.proof` (`lean-pressure/QS/Proofs/PrimitiveRanks.lean`) is **proved except one named sorry lemma**,
`QS.PrimitiveRank.even_profile` (a one-variable real-analysis fact, see below). `check.sh` reports
`QS.PrimitiveRanks.proof  frozen  sorry: QS.PrimitiveRank.even_profile` and PASS.

| clause of 06 | lemma | module | state |
|---|---|---|---|
| quotient area (`HasHamiltonianProjection`) | `hamiltonianProjection` | `PrimitiveRankProjection` | proved |
| uniform estimates (`HasCoreEstimates`) | `coreEstimates` | `PrimitiveRankEstimates` | proved |
| rank and signature | `exists_signature` | `PrimitiveRankSignature`, `PrimitiveRankHessian` | proved |
| rank zero: cubic | `cubic_of` | `PrimitiveRankCubic` | proved |
| rank zero: six cubic estimates | `zeroEstimates_of` | `PrimitiveRankZero` | proved |
| rank zero: identity linear return | `linearReturn_of` | `PrimitiveRankReturn` | proved |
| ranks one and two (`HasSignedLabel`) | `signedLabel` | `PrimitiveRankLabel` | proved modulo `even_profile` |

All helper modules are `QS/Proofs/PrimitiveRank*.lean`; all lemmas are in namespace `QS.PrimitiveRank`.

## The open lemma

`QS.PrimitiveRank.even_profile` (`QS/Proofs/PrimitiveRankOpen.lean`), the even-function step of X162 §3 in one
variable:

    ∀ (f φ φ' : ℝ → ℝ) (r₀ c : ℝ), 0 < r₀ → 0 < c →
      ContDiffOn ℝ ∞ f (Ioo (-r₀) r₀) → ContDiffOn ℝ ∞ φ (Ioo (-r₀) r₀) → φ 0 = 0 →
      (∀ r ∈ Ioo (-r₀) r₀, HasDerivAt φ (φ' r) r) → φ' 0 = 0 → HasDerivAt φ' c 0 →
      (∀ r ∈ Ioo (-r₀) r₀, ∀ r' ∈ Ioo (-r₀) r₀, φ r = φ r' → f r = f r') →
        ∃ (G : ℝ → ℝ) (δ r₁ : ℝ), 0 < δ ∧ 0 < r₁ ∧ r₁ < r₀ ∧ ContDiffOn ℝ ∞ G (Ico 0 δ) ∧
          ∀ r ∈ Icc 0 r₁, φ r < δ ∧ f r = G (φ r)

- *Why it is true.* Morse in one variable: `φ = ρ²` with `ρ` smooth, `ρ(0) = 0 < ρ'(0)` (Hadamard division twice).
  The matching hypothesis makes `f ∘ ρ⁻¹` even, and a smooth even function is a smooth function of the square on
  `[0, δ)` (Whitney; in one variable by induction with `G' = (f'/r)/(φ'/r) ∘ r₊`, each quotient smooth by Hadamard).
- *What it needs.* Only one-variable calculus: the Hadamard division lemma (`ContDiffOn.parametric_intervalIntegral`
  gives `∫₀¹ g'(tr) dt` smooth), a smooth local inverse of `φ` on `[0, r₁]`, and an induction over
  `contDiffOn_succ_iff_derivWithin` on `Ico 0 δ`. Not attempted to the end within the time limit (see NOTES).
- *How it is used.* Twice in `signedLabel_of` (`PrimitiveRankLabel.lean`), on the diameter `r ↦ x + r b` through a
  core point `x` with `σ D²Ψ(x)(b,b) = c > 0`: `φ(r) = σ(Ψ(x + r b) − Ψ₀)`, `φ' = σ dΨ(x + r b) b`, and `f` the
  pairing `A` resp. the pressure `p` along the diameter. The matching hypothesis is supplied by the leaves: equal
  values of `φ` on the diameter lie on one leaf (where `A` and `p` are constant) or both on `Γ`. The resulting `G`
  are the profiles `AP`, `P` of `HasSignedLabel`.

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
  `σ ∂_rΨ > 0`; `σa > 0` from `g → 0` at the core end (`pos_of_limit`); profiles by `even_profile`.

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
  `fderiv_action_generator` (`DΦ_v K = K ∘ Φ_v`), `axis_eq_orbit`, `norm_cross_le`, `field_combination`.
