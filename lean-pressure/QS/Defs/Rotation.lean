module

public import QS.Defs.Filling

/-! Circle and spatial rotation in `statements/AngularRigidity.md`.
See X162/geometry §5 and the public contract, item 7, graph [9bf982ee]. -/

@[expose] public section

namespace QS

/-- The entire circle in the plane through `o` with unit normal `e`. -/
def IsAxisCircle (Γ : Set E3) (o e : E3) (r : ℝ) : Prop :=
  ‖e‖ = 1 ∧ 0 < r ∧ Γ = {x | inner ℝ (x - o) e = 0 ∧ ‖x - o‖ = r}

/-- Rodrigues rotation of a vector through angle `v` about the unit direction `e`. -/
noncomputable def rotateVector (e : E3) (v : ℝ) (y : E3) : E3 :=
  Real.cos v • y + Real.sin v • cross e y + ((1 - Real.cos v) * inner ℝ y e) • e

/-- The associated affine rotation around the line through `o`. -/
noncomputable def rotatePoint (o e : E3) (v : ℝ) (x : E3) : E3 :=
  o + rotateVector e v (x - o)

/-- All angles preserve the domain, the vector field and every specified level. -/
def IsRotationSymmetry (U Γ : Set E3) (B : E3 → E3) (s : E3 → ℝ) (I : Set ℝ) (o e : E3) : Prop :=
  ∀ v : ℝ,
    rotatePoint o e v '' U = U ∧
    (∀ x ∈ U, B (rotatePoint o e v x) = rotateVector e v (B x)) ∧
    ∀ t ∈ I, rotatePoint o e v '' leaf (U \ Γ) s t = leaf (U \ Γ) s t

end QS
