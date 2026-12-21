module

public import QS.Defs.LeafAngles

@[expose] public section

namespace QS

def HasWinding (h : ℝ → ℝ × ℝ) (k : ℤ) : Prop :=
  ContinuousOn h (Set.Icc 0 (2 * Real.pi)) ∧ h (2 * Real.pi) = h 0 ∧
    ∃ a : ℝ → ℝ, ContinuousOn a (Set.Icc 0 (2 * Real.pi)) ∧
      a (2 * Real.pi) - a 0 = (k : ℝ) * (2 * Real.pi) ∧
      ∀ u ∈ Set.Icc 0 (2 * Real.pi), ∃ ρ : ℝ, 0 < ρ ∧
        h u = (ρ * Real.cos (a u), ρ * Real.sin (a u))

def HasWindingPair (w : E3 → ℝ × ℝ) (X : ℝ × ℝ → E3) (m n : ℤ) : Prop :=
  HasWinding (fun u => w (X (u, 0))) m ∧ HasWinding (fun u => w (X (0, u))) n

noncomputable def coreProjection (o f : E3) (r : ℝ) (x : E3) : ℝ × ℝ :=
  let y := x - o
  (‖y - inner ℝ y f • f‖ - r, inner ℝ y f)

noncomputable def azimuthProjection (o f d x : E3) : ℝ × ℝ :=
  (inner ℝ (x - o) d, inner ℝ (x - o) (cross f d))

def IsPreferredMarking (B : E3 → E3) (o e : E3) (r : ℝ) (X : ℝ × ℝ → E3) : Prop :=
  ∃ f d : E3, (f = e ∨ f = -e) ∧ ‖d‖ = 1 ∧ inner ℝ d f = 0 ∧
    0 < inner ℝ (B (o + r • d)) (cross f d) ∧
    HasWindingPair (coreProjection o f r) X (-1) 0 ∧
    HasWindingPair (azimuthProjection o f d) X 0 1

def HasPreferredHelicity (S : Set E3) (B : E3 → E3) (s : E3 → ℝ) (o e : E3) (r : ℝ) : Prop :=
  (∃ (X : ℝ × ℝ → E3) (M N : ℤ) (b : ℝ → ℝ),
    IsPrimitiveRepresentation S B s X M N b ∧ IsPreferredMarking B o e r X) ∧
  ∀ (X : ℝ × ℝ → E3) (M N : ℤ) (b : ℝ → ℝ), IsPrimitiveRepresentation S B s X M N b →
    (HasWindingPair (coreProjection o e r) X M (-N) ∨
      HasWindingPair (coreProjection o e r) X (-M) N) ∧
    (IsPreferredMarking B o e r X → (M = 1 ∨ M = -1) ∧ N = 0)

end QS
