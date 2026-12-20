module

public import QS.Defs.QuasisymmetricFilling

/-! Lane M285. The solid-torus step of B3 (`statements/InnerFilling.md`). -/

@[expose] public section

namespace QS.InnerSolid

open Set

theorem isOpenSolidTorus_inner {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ}
    (hF : IsQuasisymmetricFilling U Γ B p s) {c : ℝ} (hc : 0 < c)
    (hJ : s '' (U \ Γ) = Ioo 0 c) {t₁ : ℝ} (ht₁ : t₁ ∈ Ioo 0 c) :
    IsOpenSolidTorus (Γ ∪ {x ∈ U \ Γ | s x < t₁}) := sorry

end QS.InnerSolid
