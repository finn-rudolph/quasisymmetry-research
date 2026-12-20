module

public import QS.Defs.CircularVacuum
public import QS.Defs.FamilyTranslation

/-! Lane M313 (part (ii) of the circular vacuum collar): the band, charts, family and action
built from a given solution `IsCircularVacuumSolution` of the Cauchy problem.
The conclusion is the statement of the private `circularVacuumCollar` of
`QS.Proofs.FiniteOrderFrontier_witness`. -/

namespace QS

/-- **The circular vacuum collar from the analytic solution.** -/
public theorem circularVacuumCollar_of_solution {δ : ℝ} {Y : ℝ × ℝ → ℝ × ℝ}
    (h : IsCircularVacuumSolution δ Y) :
    ∃ (V : Set E3) (B : E3 → E3) (s : E3 → ℝ) (I : Set ℝ)
      (X : ℝ → ℝ × ℝ → E3) (M N : ℤ) (Φ : ℝ → E3 → E3) (Z : E3 → E3) (o e : E3),
      FrontierSetting V B (fun _ => 0) s I X M N Φ Z o e 0 ∧
      MatchesRotationOn V s (I ∩ Set.Iio 0) Z o e ∧
      (∀ x ∈ V, angularPairing B Z x = 0) ∧ (∀ x ∈ leaf V s 0, strengthSq B x = 1) ∧
      ∃ r : E3 → ℝ, (∀ x ∈ leaf V s 0, fderiv ℝ (strengthSq B) x = r x • fderiv ℝ s x) ∧
        ∃ x ∈ leaf V s 0, ∃ y ∈ leaf V s 0, r x ≠ r y := sorry

end QS
