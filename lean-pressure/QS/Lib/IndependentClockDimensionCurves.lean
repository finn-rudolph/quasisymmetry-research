module

public import QS.Lib.IndependentClockDimensionShellProject

/-! Projective curve calculation of X153, directions §Which
projective directions occur. The remaining input is an algebraic
rank bound, independent of the pressure data and both clocks. -/

@[expose] public section

namespace QS.IndependentClock.Shell

open Slice

variable {F S : Type*} [Field F] [CommRing S] (B : Type*) [Field B] [Algebra B F]

def V (y : ℕ → F) :=
  y 4 = 0 ∧ y 5 = 0 ∧ y 12 = 0 ∧ y 42^2+4 = 0 ∧ Transcendental B (y 41)

def A (y : ℕ → F) :=
  y 4 = 0 ∧ y 40 = 0 ∧ y 42+2*y 41 = 0 ∧
  (y 41+2*y 12)^2 = 2*(1+y 12^2) ∧ 1+y 12^2 ≠ 0 ∧ Transcendental B (y 41)

def I (y : ℕ → F) :=
  Transcendental B (y 5) ∧ ∃ j : F, j^2+1 = 0 ∧ y 12+j*y 5 = 0 ∧
    y 41-j*(y 40+2*y 5) = 0 ∧ (1+4*y 5)*y 40+y 5 = 0 ∧
    2*y 42-j*(y 5+y 40+4*y 5*y 40-4*y 40^2-8*y 5^2) = 0

def Curves (y : ℕ → F) :=
  (y 40 ≠ 0 ∧ V B (Slice.chart y 40)) ∨
  (y 5 ≠ 0 ∧ A B (Slice.chart y 5)) ∨
  (y 4 ≠ 0 ∧ I B (Slice.chart y 4))

/-- X153, directions §Which projective directions occur. On the
double cover of the weight-two coordinate the ten homogeneous
equations have total curve degree at most sixteen. V, A and I
account for all of it. A moving projective point avoids the finite
exceptional set. The arbitrary Euler coefficient does not affect
successive vanishing of homogeneous derivatives. -/
theorem quartic_curves [CharZero F] {δ : Derivation ℤ S S} {m : S} {y : ℕ → S}
    (h : System δ y m) (f : S →+* F)
    (h₁ : ∃ i ∈ weights, f (y i) = 1)
    (hv : ¬∀ i ∈ coords, IsAlgebraic B (f (y i))) :
    Curves B (f ∘ y) := sorry

end QS.IndependentClock.Shell
