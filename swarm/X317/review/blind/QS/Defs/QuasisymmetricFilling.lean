module

public import QS.Defs.Marking
public import QS.Defs.Rotation

@[expose] public section

namespace QS

open scoped ContDiff

def HasConstantStrength (S : Set E3) (B : E3 → E3) : Prop :=
  ∀ x ∈ S, ∀ y ∈ S, ‖B x‖ = ‖B y‖

structure IsMagnetohydrostatic (U : Set E3) (B : E3 → E3) (p : E3 → ℝ) : Prop where
  isOpen : IsOpen U
  field_smooth : ContDiffOn ℝ ∞ B U
  pressure_smooth : ContDiffOn ℝ ∞ p U
  solenoidal : ∀ x ∈ U, divergence B x = 0
  balance : ∀ x ∈ U, cross (curl B x) (B x) = gradient p x

structure IsFluxLabel (U Γ : Set E3) (B : E3 → E3) (s : E3 → ℝ) : Prop where
  smooth : ContDiffOn ℝ ∞ s (U \ Γ)
  pos : ∀ x ∈ U \ Γ, 0 < s x
  bounded : ∃ c : ℝ, ∀ x ∈ U \ Γ, s x ≤ c
  regular : ∀ x ∈ U \ Γ, gradient s x ≠ 0
  tangent : ∀ x ∈ U \ Γ, inner ℝ (B x) (gradient s x) = 0
  compact : ∀ t ∈ s '' (U \ Γ), IsCompact (leaf (U \ Γ) s t)
  connected : ∀ t ∈ s '' (U \ Γ), IsConnected (leaf (U \ Γ) s t)
  enclosed : ∀ t ∈ s '' (U \ Γ), IsCompact (inside U Γ s t) ∧ Γ ⊆ interior (inside U Γ s t)
  small : ∀ ε : ℝ, 0 < ε → ∃ x ∈ U \ Γ, s x < ε
  shrinking : ∀ W : Set E3, IsOpen W → Γ ⊆ W →
    ∃ ε : ℝ, 0 < ε ∧ ∀ x ∈ U \ Γ, s x < ε → x ∈ W

def IsQuasisymmetricOn (S : Set E3) (B : E3 → E3) (s : E3 → ℝ) : Prop :=
  ∃ (X : ℝ × ℝ → E3) (M N : ℤ) (b : ℝ → ℝ), IsJointChart S B s X ∧
    Nat.Coprime M.natAbs N.natAbs ∧ ContDiff ℝ ∞ b ∧ Function.Periodic b (2 * Real.pi) ∧
    ∀ u : ℝ × ℝ, ‖B (X u)‖ = b ((M : ℝ) * u.1 - (N : ℝ) * u.2)

structure IsQuasisymmetricFilling (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) : Prop where
  solid : IsOpenSolidTorus U
  equilibrium : IsMagnetohydrostatic U B p
  nonzero : ∀ x ∈ U, B x ≠ 0
  axis : IsMagneticAxis U Γ B
  label : IsFluxLabel U Γ B s
  quasisymmetric : ∀ t ∈ s '' (U \ Γ), IsQuasisymmetricOn (leaf (U \ Γ) s t) B s

def HasPreferredPhase (S : Set E3) (B : E3 → E3) (s : E3 → ℝ) (o e : E3) (r : ℝ) : Prop :=
  ∃ (X : ℝ × ℝ → E3) (b : ℝ → ℝ), IsJointChart S B s X ∧ IsPreferredMarking B o e r X ∧
    Function.Periodic b (2 * Real.pi) ∧ ∀ u : ℝ × ℝ, ‖B (X u)‖ = b u.1

end QS
