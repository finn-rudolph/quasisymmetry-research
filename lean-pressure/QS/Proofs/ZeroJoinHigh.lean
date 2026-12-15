module

public import QS.Proofs.ZeroJoinEstimates

public section

namespace QS

open Set Metric

variable {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {o e : E3} {t₀ : ℝ}

/-- **High modes, X155/continuation §4 (11), determinant, geometry, REVIEW §§3–5. OPEN.**
Beyond a fixed `n₀`, the modes are `o(F_ε) |n|^{-2}` uniformly in `n` and on `D_ε`.

Source proof: the angular polynomial `𝒟(D) = Σ_{j ≤ 21} a_j D^j` with `𝒟(D)(y, d, u) = ℰ`
(10), whose top coefficient `a_21` has a nonzero finite-order derivative at every point of the
joining meridian (geometry §4, using magnetic-time analyticity 31 along the join and M191's
first-factor identity); a finite cover gives `J₀`; the displacement `d_* = F^δ`,
`δ = 1/(4(J₀+1))`, and the `j`-th forward difference give `|p_n| ≥ c₁ d_*^{J₀}` at one of
`j + 1` nodes; two angular derivatives give `|f_n| ≤ C|n|^{-2}(F^{2-τ-δJ₀} + F^{1-τ+δ})`.
Both exponents exceed one and `F_ε → 0`, which gives the form below. Needs: (1), (3), (10)
and the finite order of `a_21` on the join (M191 certifies its first factor, M197 the degree and
top coefficient of the determinant (16) at one jet). The finite order uses nonconstant strength
on `S` (geometry §3, "`C₀ ≠ 0` ... contrary to varying strength"), i.e. `h.leaves` at `t₀`. Proved inputs: `exists_node_le_abs` and
`norm_le_of_node` (the node and (11) from its inputs), `abs_iteratedDeriv_le_rpow` (one-variable
(1)), `norm_fourierCoeffOn_le_div_pow` (decay from angular derivatives). Open: (10) in coordinates, the finite
order on the join, and the transfer from meridional coordinates to the modes. -/
theorem zeroJoin_high_modes (h : ZeroJoinSetting V B p s I Φ K Ψ A a o e t₀) {c : ℝ}
    (hc : ∀ x ∈ leaf V s t₀, Ψ x = c) :
    ∃ r₀ > 0, ∀ r ∈ Ioc 0 r₀, ∀ τ : ℝ, (τ = 1 ∨ τ = -1) → ∃ n₀ : ℕ,
      ∀ η > 0, ∃ ε₀ > 0, ∀ ε ∈ Ioc 0 ε₀, ∀ M : ℝ,
        (∀ y ∈ joinSlab (leaf V s t₀) o e Ψ c r τ ε, ∀ i,
          |(K - rotationField o e) y i| ≤ M) →
        ∀ x ∈ joinSlab (leaf V s t₀) o e Ψ c r τ ε, ∀ i, ∀ n : ℤ, n ≠ 0 → (n₀ : ℤ) ≤ |n| →
          ‖azimuthalMode o e (K - rotationField o e) x i n‖ ≤ η * M / (n : ℝ) ^ 2 := sorry

end QS
