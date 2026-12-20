module

public import QS.Defs.Curves
public import QS.Defs.Equilibrium
public import QS.Defs.LeafAngles
public import Mathlib.Order.Interval.Set.Defs
public import Mathlib.Topology.Connected.Basic

@[expose] public section

namespace QS

open scoped ContDiff

def solidCover : Set (ℝ × ℝ × ℝ) :=
  {u | u.2.1 ^ 2 + u.2.2 ^ 2 < 1}

def IsOpenSolidTorus (U : Set E3) : Prop :=
  ∃ F : ℝ × ℝ × ℝ → E3, ContDiffOn ℝ ∞ F solidCover ∧ F '' solidCover = U ∧
    (∀ u ∈ solidCover, Function.Bijective (fderiv ℝ F u)) ∧
    ∀ u ∈ solidCover, ∀ v ∈ solidCover, F u = F v ↔ u.2 = v.2 ∧ SameAngle u.1 v.1

def leaf (V : Set E3) (s : E3 → ℝ) (t : ℝ) : Set E3 :=
  {x | x ∈ V ∧ s x = t}

def inside (U Γ : Set E3) (s : E3 → ℝ) (t : ℝ) : Set E3 :=
  Γ ∪ {x | x ∈ U \ Γ ∧ s x ≤ t}

structure IsRegularLabel (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ) : Prop where
  isOpen : IsOpen V
  interval_open : IsOpen I
  interval_connected : Set.OrdConnected I
  interval_nonempty : I.Nonempty
  image_eq : s '' V = I
  smooth : ContDiffOn ℝ ∞ s V
  regular : ∀ x ∈ V, gradient s x ≠ 0
  tangent : ∀ x ∈ V, inner ℝ (B x) (gradient s x) = 0
  compact : ∀ t ∈ I, IsCompact (leaf V s t)
  connected : ∀ t ∈ I, IsConnected (leaf V s t)
  pressure : ∀ t ∈ I, ∀ x ∈ leaf V s t, ∀ y ∈ leaf V s t, p x = p y

structure IsAngularFilling (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ) : Prop where
  solid : IsOpenSolidTorus U
  equilibrium : IsEquilibrium U B p
  axis : IsMagneticAxis U Γ B
  label : IsRegularLabel (U \ Γ) B p s I
  enclosed : ∀ t ∈ I, IsCompact (inside U Γ s t) ∧ Γ ⊆ interior (inside U Γ s t)
  shrinking : ∀ W : Set E3, IsOpen W → Γ ⊆ W → ∃ t ∈ I, inside U Γ s t ⊆ W
  angular : ∀ t ∈ I, ∃ (X : ℝ × ℝ → E3) (M N : ℤ) (b : ℝ → ℝ),
    IsPrimitiveRepresentation (leaf (U \ Γ) s t) B s X M N b

end QS
