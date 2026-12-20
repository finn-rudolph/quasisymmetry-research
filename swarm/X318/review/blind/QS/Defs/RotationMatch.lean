module

public import QS.Defs.Rotation

@[expose] public section

namespace QS

noncomputable def rotationField (o e x : E3) : E3 := cross e (x - o)

def MatchesRotationOn (V : Set E3) (s : E3 → ℝ) (D : Set ℝ) (K : E3 → E3) (o e : E3) : Prop :=
  ∀ t ∈ D, Set.EqOn K (rotationField o e) (leaf V s t)

end QS
