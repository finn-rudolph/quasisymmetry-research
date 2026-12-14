module

public import QS.Defs.Rotation

/-! Oriented rotations on prescribed regular tori, companions 32–33.
See X162/geometry §5 and statements/ResonantAzimuthal.md. -/

@[expose] public section

namespace QS

/-- For unit e, the generator of rotatePoint o e, with positive time in radians. -/
noncomputable def rotationField (o e x : E3) : E3 := cross e (x - o)

/-- Agreement with one fixed field on every full level over D.
The unit-length condition on e is imposed separately. -/
def MatchesRotationOn (V : Set E3) (s : E3 → ℝ) (D : Set ℝ) (K : E3 → E3) (o e : E3) : Prop :=
  ∀ t ∈ D, Set.EqOn K (rotationField o e) (leaf V s t)

end QS
