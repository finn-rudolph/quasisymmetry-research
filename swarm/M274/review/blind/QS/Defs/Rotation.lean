module

public import QS.Defs.Filling

@[expose] public section

namespace QS

def IsAxisCircle (Γ : Set E3) (o e : E3) (r : ℝ) : Prop :=
  ‖e‖ = 1 ∧ 0 < r ∧ Γ = {x | inner ℝ (x - o) e = 0 ∧ ‖x - o‖ = r}

noncomputable def rotateVector (e : E3) (v : ℝ) (y : E3) : E3 :=
  Real.cos v • y + Real.sin v • cross e y + ((1 - Real.cos v) * inner ℝ y e) • e

noncomputable def rotatePoint (o e : E3) (v : ℝ) (x : E3) : E3 :=
  o + rotateVector e v (x - o)

def IsRotationSymmetry (U Γ : Set E3) (B : E3 → E3) (s : E3 → ℝ) (I : Set ℝ) (o e : E3) : Prop :=
  ∀ v : ℝ,
    rotatePoint o e v '' U = U ∧
    (∀ x ∈ U, B (rotatePoint o e v x) = rotateVector e v (B x)) ∧
    ∀ t ∈ I, rotatePoint o e v '' leaf (U \ Γ) s t = leaf (U \ Γ) s t

end QS
