module

public import QS.Defs.CoreAction
public import QS.Defs.NormalJets
public import Mathlib.Analysis.Calculus.Deriv.Basic

/-! Short paths to the core in the inner sublevels (lane M256, companion 38). **Open.**

X154/rank_one, "Statement and setup", second paragraph: with `h = ±(Ψ - Ψ₀)` (the sign of the
nonzero eigenvalue), smooth disk coordinates `v, w` with `h = v² + g(w)` in a product chart of
the free action, and the filled sublevels `E_ε = {h ≤ ε}`, "every point joins the core by a
path of length `o(1)` in `E_ε`, uniformly as `ε ↓ 0`. Use first `v → 0` then `w → 0` at fixed
longitude in a smooth product chart."

Here the sublevels are the filling's own `inside U Γ s t`: by 06 (`HasSignedLabel`) the signed
primitive is a strictly increasing function of the label on an inner tube, so these are the
`E_ε` of the source, and they are compact, invariant and shrink to `Γ` by `IsAngularFilling`.
A path of length at most `η` is a map `[0, 1] → inside U Γ s t` with derivative (within
`[0, 1]`) of norm at most `η`; the source's two legs are joined by a reparametrization with
zero speed at the junction.

**What it needs.** The filling, the core data and rank one on the core (for the completed
square `v² + g(w)`; a flat `g` is allowed). Neither the kernel direction, the circle nor the
flat agreement is needed.

**How it is used.** `small_lower_jets` (`CoreBinormalLower`, proved): the lower jets
`j^4(U, V)`, which vanish on the core, are `o(C_t)` on `inside U Γ s t`, where `C_t` bounds
`j^5(U, V)` there (mean value inequality along these paths). That is the input of
`varU_eq_zero_of_estimates` (`CoreBinormalLimit`). -/

public section

namespace QS.CoreBinormal

/-- Every point of each inner sublevel joins the core inside that sublevel by a path of
length at most `η`, once the sublevel is small enough. -/
@[expose] def HasShortCorePaths (U Γ : Set E3) (s : E3 → ℝ) (I : Set ℝ) : Prop :=
  ∀ η : ℝ, 0 < η → ∃ t₀ ∈ I, ∀ t ∈ I, t ≤ t₀ → ∀ y ∈ inside U Γ s t,
    ∃ γ γ' : ℝ → E3, γ 0 ∈ Γ ∧ γ 1 = y ∧ ∀ τ ∈ Set.Icc (0 : ℝ) 1,
      γ τ ∈ inside U Γ s t ∧ HasDerivWithinAt γ (γ' τ) (Set.Icc 0 1) τ ∧ ‖γ' τ‖ ≤ η

/-- **X154/rank_one, setup:** short paths to the core in the sublevels. Open. -/
theorem short_core_paths {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    {Φ : ℝ → E3 → E3} {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {F₀ A₀ Ψ₀ : ℝ}
    (hF : IsAngularFilling U Γ B p s I) (hC : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀)
    (hrank : ∀ x ∈ Γ, primitiveRank Ψ x = 1) : HasShortCorePaths U Γ s I := sorry

end QS.CoreBinormal
