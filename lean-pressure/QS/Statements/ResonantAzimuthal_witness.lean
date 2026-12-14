module

public import QS.Defs.AngularAction
public import QS.Defs.FillingExamples
public import QS.Defs.Rotation

@[expose] public section

namespace QS

open FillingExample

/-- The resonant filling of 41 with the action reversed, statements/ResonantAzimuthal.md.
The whole regular interval has speed zero and pairing −1. -/
def ResonantAzimuthal_witness : Prop :=
  ∀ p₀ : ℝ,
    IsRegularBand (U \ Γ) resonant (fun _ => p₀) s I ∧
    HasAngularLeaves (U \ Γ) resonant s I ∧
    IsRegularAngularAction (U \ Γ) resonant s I
      (fun v => rotatePoint 0 north (-v)) (-(cross north))
      (fun _ => 0) (fun _ => -1) (fun _ => 0) ∧
    IsBandInterval I I

end QS
