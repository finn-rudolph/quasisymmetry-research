module

public import QS.Proofs.NineRowsGenericFibreAnchor
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! The moving position letters agree with the chosen direction in all
the finite coefficient rings. Their product inverse also specializes. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert TStar TStar.Grading
noncomputable section

variable {E : Type} [Field E]

theorem collision_direction (k : Constants ℂ) (d : Direction) (ha : d.admissible k) :
    (collisionPairCase k d).direction=d ∧ (collisionPairCase k d=.k135 ∨ profileK k=0) := by
  classical
  by_cases hk : profileK k≠0
  · have hd : d=.d135 := by simpa [Direction.admissible,hk] using ha
    simp [collisionPairCase,hk,hd,CollisionCase.direction]
  · cases d <;> simp [collisionPairCase,hk,CollisionCase.direction,not_ne_iff.mp hk]

theorem contact_power {A : Type} [CommRing A] (r Z z : A) (w n : ℕ) (hw : 0<w) (hn : n<100)
    (hz : z=r^w*Z) : faceQuot r n (z^100)=0 := by
  let π := faceQuot r n
  have hN : n+1≤w*100 := (by omega : n+1≤100).trans (by simpa using Nat.mul_le_mul_right 100 hw)
  obtain ⟨b,hb⟩ := Nat.exists_eq_add_of_le hN
  change π _=0
  rw [hz,mul_pow,← pow_mul,hb,pow_add,map_mul,map_mul,map_pow,faceQuot_nil,zero_mul,zero_mul]

theorem moving_mod_face {k : Constants ℂ} {d : Direction} (m : RadialModel E k d) (r Z : m.V) (w n : ℕ)
    (hw : 0<w) (hn : n<100) (hz : m.base (MvPowerSeries.X 0)=r^w*Z) (j : Fin 3) :
    faceQuot r n (m.base (movingPosition d j))=(dirNat d j : m.V ⧸ faceIdeal r n) := by
  let π := faceQuot r n
  have z0 := contact_power r Z _ w n hw hn hz
  fin_cases j
  · cases d <;> simp [movingPosition,dirNat]
  · change π (m.base (_+_*(MvPowerSeries.X 0)^100))=_
    simp only [map_add,map_mul,map_pow,map_natCast]
    rw [← map_pow,z0,mul_zero,add_zero]
    rfl
  · change π (m.base (_+_*(MvPowerSeries.X 0)^100))=_
    simp only [map_add,map_mul,map_pow,map_natCast]
    rw [← map_pow,z0,mul_zero,add_zero]
    rfl

theorem moving_inverse_mod {A : Type} [CommRing A] [Algebra ℚ A] (d : Direction) (a : A)
    (h : a*((dirNat d 1 : A)*(dirNat d 2 : A))=1) : a=algebraMap ℚ A (directionProd d)⁻¹ := by
  have hh := dir_inv d (A := A)
  calc
    _ = a*(algebraMap ℚ A (directionProd d)⁻¹*((dirNat d 1:A)*(dirNat d 2:A))) := by rw [hh,mul_one]
    _ = algebraMap ℚ A (directionProd d)⁻¹ * (a*((dirNat d 1:A)*(dirNat d 2:A))) := by ring
    _ = _ := by rw [h,mul_one]

def boundaryG {A : Type} [CommRing A] [Algebra ℚ A] (g s : A) := algebraMap ℚ A (1/16)*g*s
def movingU {A : Type} [CommRing A] [Algebra ℚ A] (g s z : A) := algebraMap ℚ A (1/12)*g*s*z^3

theorem movingU_three {A : Type} [CommRing A] [Algebra ℚ A] (g s z : A) :
    3*movingU g s z=4*(boundaryG g s*z^3) := by
  have eq := congrArg (algebraMap ℚ A) (by norm_num : (3:ℚ)*(1/12)=4*(1/16))
  simp only [map_mul,map_ofNat] at eq
  unfold movingU boundaryG
  linear_combination g*s*z^3*eq

theorem movingU_mod {A B : Type} [CommRing A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B]
    (φ : A →+* B) (c : CollisionCase) (x : ℕ → A) (s : A) (hs : φ s=algebraMap ℚ B (directionProd c.direction)⁻¹) :
    φ (movingU (x 6) s (x 0))=straightU c (φ ∘ x) := by
  have hrat (a : ℚ) : φ (algebraMap ℚ A a)=algebraMap ℚ B a :=
    DFunLike.congr_fun (Subsingleton.elim (φ.comp (algebraMap ℚ A)) (algebraMap ℚ B)) a
  rw [movingU,straightU,map_mul,map_mul,map_mul,map_pow,hs,hrat]
  have he (d : Direction) : (1:ℚ)/(12*directionProd d)=(1/12)*(directionProd d)⁻¹ := by cases d <;> decide +kernel
  rw [he,map_mul]
  simp only [Function.comp_apply]; ring

theorem adjusted_omega {A : Type} [CommRing A] [Algebra ℚ A] (f : ℂ →+* A) (k : Constants ℂ) (c d s : A)
    (h : s*(c*d)=1) : f k.omF=4+16*c*d*boundaryG (f (profileG k)) s := by
  have H := congrArg (algebraMap ℚ A) (by norm_num : (16:ℚ)*(1/16)=1)
  simp only [map_mul,map_ofNat,map_one] at H
  rw [profileG,map_sub,map_ofNat,boundaryG]
  calc
    _ = 4+((16:A)*algebraMap ℚ A (1/16))*(s*(c*d))*(f k.omF-4) := by rw [H,h]; ring
    _ = _ := by ring

end
end QS.NineRowsGenericFibreProof
