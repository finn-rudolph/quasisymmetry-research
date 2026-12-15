module

public import QS.Proofs.ZeroJoinEstimates
import QS.Proofs.ZeroJoinMeridianInputs

public section

namespace QS

open Set Metric

variable {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {o e : E3} {t₀ : ℝ}

/-- **Each fixed nonzero mode, X155/continuation §3, REVIEW §2. OPEN.**
For each fixed `n ≠ 0` the `n`-th mode is `o(F_ε)` uniformly on `D_ε`.

Source proof: the reference `B_*` built from `ψ` and `A(ψ)` (§1), the strain and transport
identities (3) with quadratic errors `O(F^{2-τ})` (inputs: 03's `𝓛_K B♭ = -h dΨ`, `Bh = 0`,
`commute`, `solenoidal`, `pairing`, `primitive`), the meridional system (5)–(8) for the six
modes `(y, d, u, e, h, A s₀)`, integration along `X` from the join, a normalized limit on a
maximizing meridian, the period conditions (9) and `hU = 0`, and a point with `k ≠ 0` on the
closed meridian. Needs: (1) for every fixed order, (3), the meridional frame of the joining
torus of revolution (§1: `K = R` on `S`, `S` avoids the axis), `a(t₀) ≠ 0`.
Proved inputs: `ZeroJoinSetting.strain_eq`, `divergence_departure`, `defect_transport` and
`abs_defect_mul_le` (exact (3) with `B` in place of `B_*`, from 03), `abs_iteratedDeriv_le_rpow`
(one-variable (1)), `norm_exp_mul_I_sub_one_mul_le` (the phase-shift bound
`|A| sup|h| ≤ C_n F^{2-τ}` and the integral of (8) over a meridian), `exists_curvature_ne_zero`
(the point with `k ≠ 0`). Open: the frame, the replacement `B → B_*` in (3), (5)–(8) and the
normalized limit. -/
theorem zeroJoin_fixed_mode (h : ZeroJoinSetting V B p s I Φ K Ψ A a o e t₀) {c : ℝ}
    (hc : ∀ x ∈ leaf V s t₀, Ψ x = c) :
    ∃ r₀ > 0, ∀ r ∈ Ioc 0 r₀, ∀ τ : ℝ, (τ = 1 ∨ τ = -1) → ∀ n : ℤ, n ≠ 0 →
      ∀ η > 0, ∃ ε₀ > 0, ∀ ε ∈ Ioc 0 ε₀, ∀ M : ℝ,
        (∀ y ∈ joinSlab (leaf V s t₀) o e Ψ c r τ ε, ∀ i,
          |(K - rotationField o e) y i| ≤ M) →
        ∀ x ∈ joinSlab (leaf V s t₀) o e Ψ c r τ ε, ∀ i,
          ‖azimuthalMode o e (K - rotationField o e) x i n‖ ≤ η * M := sorry

end QS
