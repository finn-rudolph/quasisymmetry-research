module

public import QS.Defs.Marking
public import QS.Defs.Rotation

/-! The filling of `statements/Rigidity.md`: the angular filling of `QS/Defs/Filling.lean`
with constant strength allowed on any of the regular levels. See X186/result and proof §1,
X186/REVIEW (filling scope), graph [fc0f10e6]. -/

@[expose] public section

namespace QS

/-- The field strength takes a single value on `S`. -/
def HasConstantStrength (S : Set E3) (B : E3 → E3) : Prop :=
  ∀ x ∈ S, ∀ y ∈ S, ‖B x‖ = ‖B y‖

/-- A smooth filling as in `IsAngularFilling`, except that each level either has constant
strength or has its own chart, primitive pair and nonconstant waveform. -/
structure IsQuasisymmetricFilling (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ) :
    Prop where
  solid : IsOpenSolidTorus U
  equilibrium : IsEquilibrium U B p
  axis : IsMagneticAxis U Γ B
  label : IsRegularLabel (U \ Γ) B p s I
  enclosed : ∀ t ∈ I, IsCompact (inside U Γ s t) ∧ Γ ⊆ interior (inside U Γ s t)
  shrinking : ∀ W : Set E3, IsOpen W → Γ ⊆ W → ∃ t ∈ I, inside U Γ s t ⊆ W
  strength : ∀ t ∈ I, HasConstantStrength (leaf (U \ Γ) s t) B ∨
    ∃ (X : ℝ × ℝ → E3) (M N : ℤ) (b : ℝ → ℝ),
      IsPrimitiveRepresentation (leaf (U \ Γ) s t) B s X M N b

/-- A joint chart with the preferred marking in which the strength is a periodic function,
possibly constant, of the first angle: the phase `M θ - N φ` with `(M, N) = (1, 0)`. -/
def HasPreferredPhase (S : Set E3) (B : E3 → E3) (s : E3 → ℝ) (o e : E3) (r : ℝ) : Prop :=
  ∃ (X : ℝ × ℝ → E3) (b : ℝ → ℝ), IsJointChart S B s X ∧ IsPreferredMarking B o e r X ∧
    Function.Periodic b (2 * Real.pi) ∧ ∀ u : ℝ × ℝ, ‖B (X u)‖ = b u.1

end QS
