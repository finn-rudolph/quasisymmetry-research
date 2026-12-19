module

public import QS.Defs.FillingExamples
public import QS.Defs.QuasisymmetricFilling

@[expose] public section

namespace QS

open FillingExample

def Rigidity_witness : Prop :=
  (∀ p₀ : ℝ, IsQuasisymmetricFilling U Γ resonant (fun _ => p₀) s) ∧
  s '' (U \ Γ) = I ∧
  IsAxisCircle Γ 0 north 1 ∧
  IsRotationSymmetry U Γ resonant s (s '' (U \ Γ)) 0 north ∧
  ∀ t ∈ s '' (U \ Γ), ¬ HasConstantStrength (leaf (U \ Γ) s t) resonant ∧
    HasPreferredPhase (leaf (U \ Γ) s t) resonant s 0 north 1

end QS
