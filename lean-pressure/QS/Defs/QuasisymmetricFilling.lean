module

public import QS.Defs.Marking
public import QS.Defs.Rotation

/-! The quasisymmetric filling of `statements/Rigidity.md`: a smooth equilibrium in a solid
torus with nested flux surfaces and one notion of quasisymmetry on every flux surface.
The field is nowhere zero, the pressure is not tied to the label, and the strength profile of
a surface may be constant. -/

@[expose] public section

namespace QS

open scoped ContDiff

/-- The field strength takes a single value on `S`. -/
def HasConstantStrength (S : Set E3) (B : E3 → E3) : Prop :=
  ∀ x ∈ S, ∀ y ∈ S, ‖B x‖ = ‖B y‖

/-- A smooth solenoidal field with a smooth scalar pressure in force balance.
This structure does not ask that the field be nonzero. -/
structure IsMagnetohydrostatic (U : Set E3) (B : E3 → E3) (p : E3 → ℝ) : Prop where
  isOpen : IsOpen U
  field_smooth : ContDiffOn ℝ ∞ B U
  pressure_smooth : ContDiffOn ℝ ∞ p U
  solenoidal : ∀ x ∈ U, divergence B x = 0
  balance : ∀ x ∈ U, cross (curl B x) (B x) = gradient p x

/-- A regular flux label off the axis `Γ`: smooth, positive, bounded, regular and constant
along `B`. Each level is compact and connected, and the axis with all levels up to it is a
compact neighbourhood of the axis. The label takes arbitrarily small values, and the levels
shrink to the axis as the label tends to zero. -/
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

/-- Quasisymmetry on one flux surface `S`: Boozer angles on `S`, a coprime pair of integers
and a smooth periodic profile, which may be constant. -/
def IsQuasisymmetricOn (S : Set E3) (B : E3 → E3) (s : E3 → ℝ) : Prop :=
  ∃ (X : ℝ × ℝ → E3) (M N : ℤ) (b : ℝ → ℝ), IsJointChart S B s X ∧
    Nat.Coprime M.natAbs N.natAbs ∧ ContDiff ℝ ∞ b ∧ Function.Periodic b (2 * Real.pi) ∧
    ∀ u : ℝ × ℝ, ‖B (X u)‖ = b ((M : ℝ) * u.1 - (N : ℝ) * u.2)

/-- A smooth equilibrium with nowhere-zero field in a solid torus with a magnetic axis, nested
flux surfaces and quasisymmetry on every flux surface. Each surface has its own angles, pair
and profile. -/
structure IsQuasisymmetricFilling (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) : Prop where
  solid : IsOpenSolidTorus U
  equilibrium : IsMagnetohydrostatic U B p
  nonzero : ∀ x ∈ U, B x ≠ 0
  axis : IsMagneticAxis U Γ B
  label : IsFluxLabel U Γ B s
  quasisymmetric : ∀ t ∈ s '' (U \ Γ), IsQuasisymmetricOn (leaf (U \ Γ) s t) B s

/-- Boozer angles on `S` in the preferred marking in which the strength is a periodic
function of the first angle alone. -/
def HasPreferredPhase (S : Set E3) (B : E3 → E3) (s : E3 → ℝ) (o e : E3) (r : ℝ) : Prop :=
  ∃ (X : ℝ × ℝ → E3) (b : ℝ → ℝ), IsJointChart S B s X ∧ IsPreferredMarking B o e r X ∧
    Function.Periodic b (2 * Real.pi) ∧ ∀ u : ℝ × ℝ, ‖B (X u)‖ = b u.1

end QS
