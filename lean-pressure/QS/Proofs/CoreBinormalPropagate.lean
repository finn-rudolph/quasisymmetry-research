module

public import QS.Proofs.CoreBinormalTop
public import QS.Defs.CoreAction
public import QS.Defs.RotationJets

/-! Propagation and the mean, X154/rank_one (16)–(17) (lane M256, companion 38). **Open.**

With `E_t = inside U Γ s t`, `M` a bound of `j⁵(U, V)` on `E_t`, `e = topCoeff U L N`,
`f = topCoeff V L N` (`L = binormalField B p`, `N = normalField B p`), `top_coefficients_small`
states `e, f = o(M)` uniformly on `E_t` for small `t`. The source's steps:

1. **(16).** `De = f + o(M)` and, for the trace `f_* = L·(∇³ΔV)(N,…,N) = f + o(M)`,
   `D f_* = o(M)`: the slot rule `[D, ∂ⱼ] = -(∂ⱼBᵢ)∂ᵢ`, (2), (4) and (13)
   (`N·ML = 0`, `M_NN = M_LL = 0`), with the limiting form (15) (`hform`); no `o(M)` remainder
   is differentiated. Integrating `De = f_* + o(M)` along magnetic lines for a fixed time `T₀`
   in the compact invariant `E_t` (`B` is tangent to the levels of `s`), then `T₀ → ∞`, gives
   `f_* = o(M)`, hence `f = o(M)`.
2. **A level of total pressure.** `|Le| ≤ C M` by (14) (`hest`, second bound). In the disk
   quotient by the free action use `H` and a coordinate `y₀` with `L y₀ > c_* > 0`; on each
   slice `H = const` in `E_t`, Rolle's theorem for the signed primitive (equal values on the
   boundary leaf; 06's `HasSignedLabel`) gives a point with `∂_{y₀} h = 0`, reached along `±L`
   in length `o(1)`. On its `K` circle `DH = 0`, so `K = (A/F) B + (K·L) L` with
   `K·L = o(1)`, and `Ke = o(M)` there.
3. **(17), the mean.** With `q = (1 - a)/M`: `(K - R)/M = U/M + qK`, `Kq = -div U / M`,
   `⟨qKθ + Uθ/M⟩_K = 0` (one winding, `⟨Kθ⟩_K = 1`), so `j⁵q = O(1)`, `j⁴q = o(1)`. The `K`
   average of `(K - R)·e` vanishes exactly (periodic height, `R·e = 0`); differentiate it five
   times in the initial `N` direction, with `dΦ_t N = N ∘ Φ_t + o(1)` from the first jet of `K`,
   to get `⟨e⟩_K = o(M)` on the selected circle. With `Ke = o(M)` and `|Le| ≤ C M` along the
   short `L` segments, `e = o(M)` everywhere on `E_t`.

**What it needs.** The data of 38 (free action of period `2π`, orbit of the core, signed
primitive, circle and flat agreement), the variation setting, (13), (14), the lower-jet bound
and (15). No sign of the eigenvalue and no mixed cubic; the pressure may be constant.

**How it is used.** `smallTopJet_of_limitingForm` (`CoreBinormalTop`). -/

public section

namespace QS.CoreBinormal

open QS.CoreVariation

/-- **X154/rank_one (16)–(17)**: the top coefficients `e, f` are `o(M)`. Open. -/
theorem top_coefficients_small {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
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
    (hlower : HasSmallLowerJets U Γ s I (varU B K o e) (varV B o e))
    (hform : HasLimitingForm U Γ s I (varU B K o e) (varV B o e) (binormalField B p)
      (normalField B p)) :
    HasSmallTopCoeffs U Γ s I (varU B K o e) (varV B o e) (binormalField B p)
      (normalField B p) := sorry

end QS.CoreBinormal
