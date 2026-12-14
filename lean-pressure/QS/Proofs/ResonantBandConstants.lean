module

public import QS.Proofs.ResonantBandScalars
public import QS.Proofs.ResonantBandFrenet
import QS.Proofs.ResonantBandClosure

/-! The two constants of the moment argument (S6 lines 700–705, Q5 §3b), for companion 32
(lane M252). -/

public section

namespace QS.ResonantBand

open scoped ContDiff

noncomputable section

variable {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ}

/-- **Open (named) lemma.** S6 700–702: `E = x² + y² + k²/4` is constant along the field lines on
the band over `D` (`Vλ = 4E'` with `[T, V] = 0`, `V = kL`, and periodicity). -/
theorem energy_const : ∀ (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsRegularBand V B p s I → HasAngularLeaves V B s I →
      ∀ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ),
        IsRegularAngularAction V B s I Φ K Ψ A a →
          ∀ D : Set ℝ, IsBandInterval I D → (∀ t ∈ D, a t = 0) →
            ∀ z ∈ V, s z ∈ D →
              fderiv ℝ (energyF (unitField B) (logStrength B)) z (unitField B z) = 0 := sorry

/-- **Open (named) lemma.** S6 702–705: S6's first moment `S = 2(yx' - xy') - (4E - k²/2)y` is
constant along the field lines on the band over `D` (`DE = S'` with `D = V + λT`, `[T, D] = 0`,
and periodicity). -/
theorem moment_const : ∀ (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsRegularBand V B p s I → HasAngularLeaves V B s I →
      ∀ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ),
        IsRegularAngularAction V B s I Φ K Ψ A a →
          ∀ D : Set ℝ, IsBandInterval I D → (∀ t ∈ D, a t = 0) →
            ∀ z ∈ V, s z ∈ D →
              fderiv ℝ (momentF (unitField B) (logStrength B)) z (unitField B z) = 0 := sorry

end

end QS.ResonantBand
