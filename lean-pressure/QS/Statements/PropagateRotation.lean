module

public import QS.Defs.AngularAction
public import QS.Defs.RotationMatch

@[expose] public section

namespace QS

/-- [22ddbfcd], X155/continuation §5 and REVIEW §6, X162/geometry §5, X164/audit §4.
The same oriented rotation agreeing with K on an open shell gives K on the
whole regular band and preserves the field and every prescribed torus. -/
def PropagateRotation : Prop :=
  ∀ (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsRegularBand V B p s I → HasAngularLeaves V B s I →
      ∀ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ),
        IsRegularAngularAction V B s I Φ K Ψ A a →
          ∀ o e : E3, ‖e‖ = 1 →
            ∀ D : Set ℝ, IsBandInterval I D → MatchesRotationOn V s D K o e →
              MatchesRotationOn V s I K o e ∧ IsRotationSymmetry V ∅ B s I o e

end QS
