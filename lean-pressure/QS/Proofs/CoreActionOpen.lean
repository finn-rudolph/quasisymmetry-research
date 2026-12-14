module

public import QS.Defs.CoreAction

/-! Lane M208, companion 05. The steps of the extension across the axis that remain open.

Each is stated in full; `QS.CoreActionExtension.proof` is derived from these two, the frozen 04
and the slice theorem `exists_orbitProduct'` (`CoreActionSlice`, proved) in `CoreActionCore` and
`CoreActionExtension`. See `swarm/M208/result.md` for sources and the
exact use of each.

* `exists_core_ratio_primitive` (X162/geometry §2 ¶2, X162/REVIEW 2a second bullet): the closed
  form `(a/A)(s) ds` on the punctured small tube has a primitive `ρ` that is smooth across `Γ`.
* `exists_core_extension` (X162/geometry §2 ¶3, X162/REVIEW 2a third bullet): the given action,
  generator and primitive extend smoothly to the solid, the action freely with period `2π`.
  No orientation is chosen: reversal of a smooth extension is smooth. -/

public section

namespace QS.CoreAction

open scoped ContDiff

/-- **Open (H1a).** The speed ratio `a/A` has a primitive in the label that is smooth across the
core: near `Γ` the pairing profile does not vanish and `dρ = (a/A)(s) ds` off `Γ`. -/
theorem exists_core_ratio_primitive :
    ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
      IsAngularFilling U Γ B p s I →
        ∀ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ),
          IsRegularAngularAction (U \ Γ) B s I Φ K Ψ A a →
            ∃ (N : Set E3) (ρ : E3 → ℝ), IsOpen N ∧ Γ ⊆ N ∧ N ⊆ U ∧ ContDiffOn ℝ ∞ ρ N ∧
              ∀ y ∈ N \ Γ, A (s y) ≠ 0 ∧
                fderiv ℝ ρ y = (a (s y) / A (s y)) • fderiv ℝ s y := sorry

/-- **Open (H1b).** The given action, generator and primitive extend smoothly across the core:
the extension is a free action of period `2π` on all of `U` with generator `K'`, and `Ψ'` is a
primitive of `B × K'` on `U`. -/
theorem exists_core_extension :
    ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
      IsAngularFilling U Γ B p s I →
        ∀ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ),
          IsRegularAngularAction (U \ Γ) B s I Φ K Ψ A a →
            ∃ (Φ' : ℝ → E3 → E3) (K' : E3 → E3) (Ψ' : E3 → ℝ),
              (∀ v : ℝ, Set.EqOn (Φ' v) (Φ v) (U \ Γ)) ∧ Set.EqOn K' K (U \ Γ) ∧
                Set.EqOn Ψ' Ψ (U \ Γ) ∧ IsFreeCircleAction U Φ' K' ∧
                  IsActionPrimitive U B K' Ψ' := sorry

end QS.CoreAction
