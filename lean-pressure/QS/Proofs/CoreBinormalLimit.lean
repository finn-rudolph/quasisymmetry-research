module

public import QS.Proofs.CoreBinormalTop
public import QS.Defs.CoreAction
public import QS.Defs.RotationJets

/-! The limiting form X154/rank_one (15) (lane M256, companion 38). **Open.**

Write `E_t = inside U Γ s t` and let `M` bound `j⁵(U, V)` on `E_t` (the source divides by
`C_ε = sup_{E_ε} |j⁵(U, V)|`). `limiting_form` states, uniformly on `E_t` for small `t`,
$$
 ∇⁵U = e L ⊗ N^{⊗5} + o(M),\qquad ∇⁵V = f L ⊗ N^{⊗5} + o(M),
$$
with `e = L·(∇⁵U)(N,…,N)`, `f = L·(∇⁵V)(N,…,N)` (`topCoeff`), `L = binormalField B p`,
`N = normalField B p`.

**Route of the source.** Take converging subsequences of points of `E_t` and of normalized
fifth jets as `t` decreases; the limit point is on the core. Lower jets vanish in the limit
(`hlower`), so the frozen identities hold exactly on the top homogeneous polynomials:
* (14) with `m = 4` (`hest`) gives `u₅ = 0`;
* (2) gives `B·∇U₅ = B·∇V₅ = 0`, both transverse divergences zero, `U₅ ∥ L`, `(V₅)_T = 0`,
  so `U₅ = e x⁵ L`;
* `d₅ = c_n (V₅)_N` (using `L(DH) = 0` on the core) and `Δd₅ = 0` by (5);
* in (6), `T_{V₅} = δ ∂_y (V₅)_N`, `P` is tangent to the core and `S d₅ = c_n δ ∂ₓ∂_y (V₅)_N`, so
  `G·ΔU₅ - 4 c_n δ ∂ₓ∂_y (V₅)_N = 0`; the first term is a multiple of `x³`, the second harmonic,
  so both vanish, `(V₅)_N = 0` and `V₅ = f x⁵ L`.
Here (13) is `hframe` (`M e = 0`, `⟨n, Mn⟩ = 0`, `δ = ⟨e, Mn⟩/r ≠ 0`); `P = 2Dc` tangent and
`L(DH) = 0` on the core follow from `c = c₀²(o - x)` along the circle and `M e = 0`.

**What it needs.** The variation setting (identities (2), (5), (6) of M247), (13), (14) with
`m = 4`, the lower-jet bound and the shrinking of `E_t` to `Γ` (`IsAngularFilling.shrinking`).

**How it is used.** `top_coefficients_small` (`CoreBinormalPropagate`) and
`smallTopJet_of_limitingForm` (`CoreBinormalTop`). -/

public section

namespace QS.CoreBinormal

open QS.CoreVariation

/-- **X154/rank_one (15)**, the limiting form of the normalized fifth jets. Open. -/
theorem limiting_form {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    {Φ : ℝ → E3 → E3} {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {F₀ A₀ Ψ₀ : ℝ} {o e : E3}
    {r : ℝ} (hF : IsAngularFilling U Γ B p s I)
    (hC : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀) (hΓ : IsAxisCircle Γ o e r)
    (hM : MatchesRotationToAllOrders Γ K o e)
    (hker : ∀ x ∈ Γ, primitiveRank Ψ x = 1 ∧ primitiveHessian Ψ x e = 0)
    {W₀ W₁ : Set E3} (hS : Setting W₀ B K p) (hΓW₀ : Γ ⊆ W₀) (hW₀U : W₀ ⊆ U)
    (hflat : ∀ x ∈ Γ, ∀ n : ℕ,
      iteratedFDeriv ℝ n (varU B K o e) x = 0 ∧ iteratedFDeriv ℝ n (varV B o e) x = 0)
    (hframe : ∀ x ∈ Γ, IsKernelFrame B K p Ψ o e r (F₀ / A₀) x)
    (hW₁ : IsOpen W₁) (hΓW₁ : Γ ⊆ W₁) (hW₁W₀ : W₁ ⊆ W₀) (hest : HasJetEstimate W₁ B K p o e)
    (hlower : HasSmallLowerJets U Γ s I (varU B K o e) (varV B o e)) :
    HasLimitingForm U Γ s I (varU B K o e) (varV B o e) (binormalField B p)
      (normalField B p) := sorry

end QS.CoreBinormal
