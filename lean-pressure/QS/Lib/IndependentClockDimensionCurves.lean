module

public import QS.Lib.IndependentClockDimensionShellProject
public import QS.Lib.IndependentClockDimensionLie
public import QS.Lib.IndependentClockDimensionProjective

/-! The outstanding degree bound is stated on the integer jet
polynomials before projective normalization of each family. -/

public section

namespace QS.IndependentClock.Shell

open Slice Pole.Formula

variable {F S : Type*} [Field F] [CommRing S]

/-- X153, directions §Which projective directions occur. Pull back
the weight-two slot to a square. The homogeneous equations cut by
2X+u+3v+5a+13b+7q have eventual Hilbert function at most sixteen.
The three indicated cones exhaust that degree on the double cover.
The remaining projective points are algebraic over the rationals. -/
theorem ten_jets [CharZero F] (y : ℕ → F) (h₁ : ∃ i ∈ weights, y i = 1)
    (hj : ∀ n : ℕ, n < 10 → value y (Lie.jet n) = 0) :
    (∀ i ∈ coords, IsAlgebraic ℚ (y i)) ∨
      VerticalCone y ∨ AngularCone y ∨ IsotropicCone y := sorry

theorem quartic_curves (B : Type*) [Field B] [Algebra B F] [CharZero F]
    {δ : Derivation ℤ S S} {m : S} {y : ℕ → S} (h : System δ y m) (f : S →+* F)
    (h₁ : ∃ i ∈ weights, f (y i) = 1)
    (hv : ¬∀ i ∈ coords, IsAlgebraic B (f (y i))) :
    Curves B (f ∘ y) := by
  have ht : Free B (f ∘ y) := hv
  have hj (n : ℕ) (_ : n < 10) : value (f ∘ y) (Lie.jet n) = 0 := by
    rw [← Lie.map,Lie.zero h,map_zero]
  rcases ten_jets (f ∘ y) h₁ hj with h₀|hV|hA|hI
  · let _ : CharZero B := ⟨fun m n he => by
      have hz := congrArg (algebraMap B F) he
      rw [map_natCast,map_natCast] at hz
      exact CharZero.cast_injective hz⟩
    exact (hv (fun i hi => (h₀ i hi).tower_top B)).elim
  · exact Or.inl (ht.vertical h₁ hV)
  · exact Or.inr (Or.inl (ht.angular h₁ hA))
  exact Or.inr (Or.inr (ht.isotropic h₁ hI))

end QS.IndependentClock.Shell
