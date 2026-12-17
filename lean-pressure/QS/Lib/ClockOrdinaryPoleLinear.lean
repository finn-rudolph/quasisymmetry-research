module

public import QS.Lib.ClockOrdinaryPoleLinearCode
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Read the two profile equations at the actual residues. The
first cosine can enter the shift in C₀ only through the product
of its residue with y r. -/

@[expose] public section

namespace QS.ClockCurve.Curve.OrdinaryPole

open TaylorField LaurentSeries ActiveClock IntermediateField Ramification Cert RowLift

noncomputable section

namespace Linear
open Slice.Lift (asPacked embed)

variable {u : Curve} {v : Place} {r y : ℂ}

def env (u : Curve) (v : Place) (r y : ℂ) (Z : ℕ → ℂ) (i : ℕ) :=
  if i = 47 then u.d₀ else (mid (slope u v) (slope u v) r y).env u Z i

theorem slot_eq (Z : ℕ → ℂ) {i : ℕ} (hi : i < 39) :
    (slot i).val (env u v r y Z) =
      (Code.slot i).val ((mid (slope u v) (slope u v) r y).env u Z) := by
  unfold slot Code.slot
  split_ifs <;> simp only [Form.val,Code.jump_val,Int.cast_one,Code.b,Code.a,Code.P,
    Code.Y,Code.X,env,ite_eq_right (by omega : i ≠ 47)] <;> rfl

variable (h : LinearTilt u v r y) (Z : ℕ → ℂ)
  (hz : ∀ i, 25 ≤ i → Z i = (PressureRowModel.vars u.d i u.s : ℂ))
  (ht : ∀ i, 19 ≤ i → i < 39 → Near v (jetVars u.d u.s i) (Z i))

include h ht in
theorem fits (p q : ℤ) :
    (test p q).Fits v (Chart.frame h) (jetVars u.d u.s) (env u v r y Z) := by
  have g : Chart u v u.P u.k (mid (slope u v) (slope u v) r y) := h
  refine ⟨fun _ => rfl,v.small_inv g.pole,g.fast,g.K,g.R,g.E,?_⟩
  intro i hi
  change Near v _ ((slot i).val (env u v r y Z))
  rw [slot_eq Z hi]
  exact g.slots Z ht i hi

include h hz in
theorem holds : ∀ a ∈ rules, Packed.Rule.Holds a (env u v r y Z) := by
  let z := env u v r y Z
  intro a ha
  have hd : a = replacePP ∨ a = replaceD ∨ a = replaceR := by
    simpa [rules,List.mem_replicate] using ha
  rcases hd with rfl | rfl | rfl
  · change Packed.Gives z (asPacked _) (((1:ℤ):ℂ)*(Z 37*1))
    have he : (Code.d.val ((mid (slope u v) (slope u v) r y).env u Z)) = u.d₀ :=
      Values.d_val Z hz
    unfold Packed.Gives
    intro ho
    rw [embed _ _ ho]
    simp only [Code.d,Form.sum,Form.prod,Form.val] at he ⊢
    change ((2:ℤ):ℂ)+((-4:ℤ)*(Z 25)+((2:ℤ)*Z 27+(-1:ℤ)*u.d₀)) = _
    change ((2:ℤ):ℂ)+((-4:ℤ)*(Z 25)+((2:ℤ)*Z 27+(-1:ℤ)*Z 37)) = u.d₀ at he
    push_cast at he ⊢
    linear_combination he
  · unfold Packed.Rule.Holds
    unfold Packed.Gives
    intro ho
    rw [embed _ _ ho]
    change (Form.sum _).val z = ((1:ℤ):ℂ)*((slope u v:ℂ)*(u.d₀*1))
    simp only [Form.sum,Form.prod,Form.val,Form.sq]
    change ((4:ℤ):ℂ)*(slope u v:ℂ)+((4:ℤ)+((4:ℤ)*(((slope u v:ℂ)+(4:ℤ))*(y*y))+
      (80:ℤ)*(r*r))) = _
    push_cast
    linear_combination -h.q
  · change Packed.Gives z (asPacked Code.R) (((1:ℤ):ℂ)*((slope u v:ℂ)*(r*1)))
    rw [Int.cast_one,one_mul,mul_one,h.relation]
    exact embed z Code.R

def profile (u : Curve) (b r y a : ℂ) :=
  -6*u.B^2*b^2 - 6*u.C₀*b^2 + 12*u.Δ^2*b^2 - 12*u.Δ*y^2*b^2 - 48*u.Δ*y^2*b -
    6*u.Δ*b^2 - 12*u.Δ*b - 2*y^4*b^2 + 28*y^4*b + 96*y^4 + 28*y^2*b^2 +
    84*y^2*b + 66*y^2 + 3*b^2 + 8*b + 6 - 240*u.Δ*r^2 + 1274*y^2*r^2 +
    3*y*a*r*u.n⁻¹ + 3144*r^4 + 476*r^2

def obstruction (b r y : ℂ) :=
  5*y^4*b^3 - 36*y^4*b^2 - 70*y^4*b + 52*y^2*b^3 + 186*y^2*b^2 + 221*y^2*b +
    95*y^2 - b^3 - 6*b^2 - 9*b - 4 + 4843*y^2*r^2 + 20988*r^4 + 2152*r^2

include h ht in
theorem row (p q : ℤ) (l : CPoly) (hg : l.all (test p q).guard = true)
    (he : eval (jetVars u.d u.s) l = 0) : ((test p q).top l).val (env u v r y Z) = 0 := by
  have hh := (fits h Z ht p q).face hg
  rw [he,zero_div] at hh
  exact hh.eq (Near.zero.mpr (Or.inl rfl))

end Linear
end

end QS.ClockCurve.Curve.OrdinaryPole
