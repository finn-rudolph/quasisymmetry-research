module

public import QS.Defs.CoreAction

/-! Lane M208, companion 05. The steps of the extension across the axis that remain open.

Each is stated in full. `QS.CoreActionExtension.proof` is derived from these three and the frozen
04; the slice theorem `exists_orbitProduct'` (`CoreActionSlice`) and the construction of the
extended generator and action (`CoreActionExtend`) are proved. See `swarm/M208/result.md` for
sources and the exact use of each.

* `exists_core_ratio_primitive` (X162/geometry §2 ¶2, X162/REVIEW 2a second bullet): near the core
  `A ≠ 0`, and `ρ = R(s)` with `R' = a/A` extends smoothly across `Γ`.
* `exists_core_pairing_extension` (X162/geometry §2 ¶3, X162/REVIEW 2a third bullet): the pairing
  `A(s)` extends smoothly across `Γ` (smooth one-turn time of `K/A` divided by `2π`), and one
  turn on the axis takes `K/A`-time `2π|A₀|`, which is `|M| = 1`.
* `exists_label_function_extension` (X162/geometry §2 ¶3, last sentences; elementary): a function
  of the label off `Γ` whose differential extends smoothly across `Γ` extends smoothly. -/

public section

namespace QS.CoreAction

open scoped ContDiff

/-- **Open (H1a).** Near the core the pairing profile does not vanish, and the primitive
`ρ = R(s)` of `(a/A)(s) ds` is smooth across the core. -/
theorem exists_core_ratio_primitive :
    ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
      IsAngularFilling U Γ B p s I →
        ∀ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ),
          IsRegularAngularAction (U \ Γ) B s I Φ K Ψ A a →
            ∃ (N : Set E3) (ρ : E3 → ℝ) (R : ℝ → ℝ), IsOpen N ∧ Γ ⊆ N ∧ N ⊆ U ∧
              ContDiffOn ℝ ∞ ρ N ∧
              ∀ y ∈ N \ Γ, A (s y) ≠ 0 ∧ ρ y = R (s y) ∧
                HasDerivAt R (a (s y) / A (s y)) (s y) := sorry

/-- **Open (H1b, core).** The pairing profile extends smoothly across the core, and on the axis,
parametrized in magnetic time with least period `L`, one turn of `K/A = (A₀/F₀)⁻¹ K` takes time
`L F₀ = 2π |A₀|`: the action winds once along the core. -/
theorem exists_core_pairing_extension :
    ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
      IsAngularFilling U Γ B p s I →
        ∀ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ),
          IsRegularAngularAction (U \ Γ) B s I Φ K Ψ A a →
            ∃ (N : Set E3) (Ã : E3 → ℝ), IsOpen N ∧ Γ ⊆ N ∧ N ⊆ U ∧ ContDiffOn ℝ ∞ Ã N ∧
              (∀ y ∈ N \ Γ, Ã y = A (s y)) ∧
              ∃ (γ : ℝ → E3) (L : ℝ), IsClosedCurve γ L ∧ Set.range γ = Γ ∧
                (∀ t : ℝ, deriv γ t = B (γ t)) ∧
                ∀ x ∈ Γ, 2 * Real.pi * |Ã x| = L * strengthSq B x := sorry

/-- **Open (H1b, primitive), elementary.** A smooth function of the label off the core whose
differential extends smoothly to a neighbourhood of the core extends smoothly to the solid. -/
theorem exists_label_function_extension :
    ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
      IsAngularFilling U Γ B p s I →
        ∀ (f : E3 → ℝ) (g : ℝ → ℝ) (N : Set E3) (df : E3 → E3 →L[ℝ] ℝ),
          ContDiffOn ℝ ∞ f (U \ Γ) → (∀ y ∈ U \ Γ, f y = g (s y)) →
          IsOpen N → Γ ⊆ N → N ⊆ U → ContDiffOn ℝ ∞ df N →
          (∀ y ∈ N \ Γ, fderiv ℝ f y = df y) →
            ∃ f' : E3 → ℝ, ContDiffOn ℝ ∞ f' U ∧ Set.EqOn f' f (U \ Γ) := sorry

end QS.CoreAction
