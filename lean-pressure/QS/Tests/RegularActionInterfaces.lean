module

import QS.Proofs.RegularAngularAction
import QS.Statements.AngularDefect
import QS.Statements.CoreActionExtension

/-! Lane M202. The proved companion 02 against the inputs of 03 and 04.

On an angular filling (41) the punctured solid is a regular band with angular leaves, so
`QS.RegularAngularAction.proof` applies. Its action, and the reversed action it supplies for every
constant, are inputs of the regular part of 03; the action is an input of 04. The paper results 03
and 04 are explicit arguments. -/

namespace QS

private theorem fillingBand {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    (h : IsAngularFilling U Γ B p s I) : IsRegularBand (U \ Γ) B p s I :=
  ⟨⟨h.label.isOpen, h.equilibrium.field_smooth.mono Set.sdiff_subset,
    h.equilibrium.pressure_smooth.mono Set.sdiff_subset, fun x hx => h.equilibrium.nonzero x hx.1,
    fun x hx => h.equilibrium.solenoidal x hx.1, fun x hx => h.equilibrium.balance x hx.1⟩,
    h.label⟩

-- 02 on the punctured filling feeds the regular part of 03, in both orientations.
example (defect : AngularDefect) (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (h : IsAngularFilling U Γ B p s I) :
    ∃ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ),
      IsRegularAngularAction (U \ Γ) B s I Φ K Ψ A a ∧
      HasRegularDefect (U \ Γ) B p s Φ K Ψ a ∧
      HasRegularDefect (U \ Γ) B p s (fun v => Φ (-v)) (-K) (fun x => 0 - Ψ x) (-a) := by
  obtain ⟨Φ, K, Ψ, A, a, act, rev⟩ :=
    RegularAngularAction.proof _ _ _ _ _ (fillingBand h) h.angular
  exact ⟨Φ, K, Ψ, A, a, act, defect.1 _ _ _ _ _ (fillingBand h) h.angular Φ K Ψ A a act,
    defect.1 _ _ _ _ _ (fillingBand h) h.angular _ _ _ _ _ (rev 0)⟩

-- 02 on the punctured filling is the input of 04.
example (core : CoreActionExtension) (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (h : IsAngularFilling U Γ B p s I) :
    ∃ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (ε : ℝ)
      (Φ' : ℝ → E3 → E3) (K' : E3 → E3) (Ψ' : E3 → ℝ) (F₀ A₀ Ψ₀ : ℝ),
      IsRegularAngularAction (U \ Γ) B s I Φ K Ψ A a ∧ (ε = 1 ∨ ε = -1) ∧
      HasCoreData U Γ B p s I Φ' K' Ψ' (ε • A) (ε • a) F₀ A₀ Ψ₀ := by
  obtain ⟨Φ, K, Ψ, A, a, act, -⟩ :=
    RegularAngularAction.proof _ _ _ _ _ (fillingBand h) h.angular
  obtain ⟨ε, Φ', K', Ψ', F₀, A₀, Ψ₀, hε, -, -, -, hcore, -⟩ := core U Γ B p s I h Φ K Ψ A a act
  exact ⟨Φ, K, Ψ, A, a, ε, Φ', K', Ψ', F₀, A₀, Ψ₀, act, hε, hcore⟩

end QS
