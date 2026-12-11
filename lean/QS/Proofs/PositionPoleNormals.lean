module

public import QS.Proofs.PositionPoleDynamics
import Mathlib.Tactic

public section
namespace QS.TStar.PositionPole

@[expose] def normal {A : Type*} [CommRing A] (x : ℕ → A) : Fin 5 → A :=
  ![x 1,x 3,(x 2)^2-8*((x 0)^2-1),x 4,x 5]

theorem map_normal {A B : Type*} [CommRing A] [CommRing B] (q : A →+* B) (x : ℕ → A) (i : Fin 5) :
    q (normal x i) = normal (q ∘ x) i := by
  fin_cases i <;> simp [normal,map_ofNat]

@[expose] def extended {A : Type*} [CommRing A] (x : ℕ → A) : ℕ → A
  | 0 => x 0 | 1 => x 2 | 2 => x 1 | 3 => x 3
  | 4 => (x 2)^2-8*((x 0)^2-1) | 5 => x 4 | 6 => x 5 | _ => 0

theorem extended_normal {A : Type*} [CommRing A] (x : ℕ → A) (i : Fin 5) :
    extended x (i.val+2) = normal x i := by fin_cases i <;> rfl

end QS.TStar.PositionPole
