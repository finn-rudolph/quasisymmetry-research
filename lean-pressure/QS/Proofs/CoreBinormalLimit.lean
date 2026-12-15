module

public import QS.Proofs.CoreBinormalEstimate
public import QS.Proofs.CoreBinormalLower
public import QS.Defs.CoreAction
public import QS.Defs.RotationJets

/-! The normalized limit X154/rank_one (15)–(17) (lane M256, companion 38). **Open.**

`varU_eq_zero_of_estimates` is the rest of X154/rank_one after (13), (14) and the lower-jet
bound: `U = 0` on an open neighborhood of the core. Write `E_t = inside U Γ s t`, `m = 5` and,
if `(U, V)` does not vanish near the core, `C_t = sup_{E_t} |j^5(U, V)| > 0`; divide
`U, V, u, d` by `C_t`. The source's steps, with what each uses:

1. **Lower jets.** `j^4(U, V) = o(1)` uniformly on `E_t` as `t` decreases. This is the
   hypothesis `hlower`, proved as `small_lower_jets` (`CoreBinormalLower`) from flatness on
   the core and the short paths of `short_core_paths`.
2. **(15) limiting form.** `∇⁵U = e L ⊗ N^{⊗5} + o(1)` and `∇⁵V = f L ⊗ N^{⊗5} + o(1)` with
   `e = L·(∇⁵U)(N,…,N)`, `f` likewise: compactness of normalized jets, the frozen identities
   (2), (5), (6) of M247 on the top homogeneous polynomials, (14) with `m = 4` (`u₅ = 0`), and
   (13) (`hframe`): `G·ΔU₅ - 4 c_n δ ∂ₓ∂_y (V₅)_N = 0`, a multiple of `x³` against a harmonic
   polynomial, so both vanish.
3. **(16) propagation.** `De = f + o(1)` and `D f_* = o(1)` for the trace
   `f_* = L·(∇³ΔV)(N,…,N) = f + o(1)`: the slot rule `[D, ∂ⱼ] = -(∂ⱼBᵢ)∂ᵢ`, (2), (4), (13)
   (`N·ML = 0`, `M_NN = M_LL = 0`), never differentiating an `o(1)` remainder. Integrating along
   magnetic lines for a fixed time `T₀` on the compact invariant `E_t`, then `T₀ → ∞`,
   gives `f_* = o(1)`.
4. **Periodicity and a level of total pressure.** `|Le| ≤ C` by (14) (second bound). On each
   slice `H = const` of the disk, Rolle's theorem (equal boundary values of the signed
   primitive) gives a point with `∂_{y₀} h = 0`, reached along `±L` in length `o(1)`; on its
   `K` circle `DH = 0`, so `K = (A/F) B + (K·L) L` with `K·L = o(1)` and `Ke = o(1)`.
5. **(17) the mean.** With `q = (1 - a)/C_t`: `(K - R)/C_t = U + qK`, `Kq = -div U`, and
   `⟨qKθ + Uθ⟩_K = 0` by winding once; the `K` average of `(K - R)·e` vanishes exactly, and
   differentiating it five times in the initial `N` direction gives `⟨e⟩_K = o(1)`. Uses the
   free action of period `2π`, `HasCoreData`, and `dΦ_t N = N ∘ Φ_t + o(1)` from the first jet.
6. **Contradiction.** Steps 2–5 give `|j^5(U, V)| = o(1)` against the normalization `C_t`;
   hence `U = V = 0` on some `E_t`, which contains an open neighborhood of `Γ`
   (`IsAngularFilling.enclosed`).

**What it needs.** The data of 38 as stated (filling, core data, circle, flat agreement, rank
one with kernel `e` on the whole circle), the variation setting, flatness of `U, V`
(`flat_variations`), (13) (`isKernelFrame`), (14) (`jet_estimate`) and the lower-jet bound
(`small_lower_jets`). No sign of the eigenvalue, no mixed cubic and no pressure gradient are
assumed; the pressure may be constant (`dH = dF/2 ≠ 0` on the core).

**How it is used.** `QS.BinormalKernelRotation.proof` passes its output to
`matchesRotationNearCore_of_varU` (`CoreBinormalPeriod`). -/

public section

namespace QS.CoreBinormal

open QS.CoreVariation

/-- **X154/rank_one (15)–(17) and the final contradiction:** `U = 0` near the core. Open. -/
theorem varU_eq_zero_of_estimates {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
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
    ∃ V : Set E3, IsOpen V ∧ Γ ⊆ V ∧ ∀ y ∈ V, varU B K o e y = 0 := sorry

end QS.CoreBinormal
