module

public import QS.Defs.CoreAction

/-! Lane M208, companion 05. The step of the extension across the axis that remains open.

It is stated in full. `QS.CoreActionExtension.proof` is derived from it and the frozen 04; the
ratio primitive across the core (`CoreActionRatio`), the slice theorem `exists_orbitProduct'`
(`CoreActionSlice`), the construction of the extended generator and action (`CoreActionExtend`)
and the extension of the primitive across the core (`CoreActionPrimitive`) are proved. See
`swarm/M208/result.md` for sources and the exact use.

* `exists_core_pairing_extension` (X162/geometry §2, paragraph at L76; X162/REVIEW 2a third bullet): the pairing
  `A(s)` extends smoothly across `Γ` (smooth one-turn time of `K/A` divided by `2π`), and one
  turn on the axis takes `K/A`-time `2π|A₀|`, which is `|M| = 1`. -/

public section

namespace QS.CoreAction

open scoped ContDiff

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

end QS.CoreAction
