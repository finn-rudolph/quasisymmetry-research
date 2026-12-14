module

public import QS.Defs.AngularAction

@[expose] public section

namespace QS

/-- [5a3f3149], X162/geometry §1 and S6 lines 47–83, with X164/audit §1.
The primitive angular translations give a smooth free action on the whole
regular interval, with smooth profiles and primitive, in either orientation. -/
def RegularAngularAction : Prop :=
  ∀ (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsRegularBand V B p s I → HasAngularLeaves V B s I →
      ∃ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ),
        IsRegularAngularAction V B s I Φ K Ψ A a ∧
        ∀ C : ℝ, IsRegularAngularAction V B s I (fun v => Φ (-v)) (-K)
          (fun x => C - Ψ x) (-A) (-a)

end QS
