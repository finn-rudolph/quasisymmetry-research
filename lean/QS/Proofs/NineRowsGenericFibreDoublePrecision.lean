module

public import QS.Proofs.NineRowsGenericFibreAxialDivision
import Mathlib.Tactic.Ring

/-! Substitute the scaled split variable r³T for H before reading a
second coefficient. Reducing modulo r²² then costs three powers of r,
independently of the valuation of h. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place TStar.Grading
noncomputable section

def scaleSplit {A : Type} [CommRing A] (h a b : A) (hab : h=a*b) : HSplit A h →+* HSplit A b where
  toFun t := ⟨t.re,a*t.im⟩
  map_zero' := QuadraticAlgebra.ext rfl (mul_zero _)
  map_one' := QuadraticAlgebra.ext rfl (mul_zero _)
  map_add' s t := QuadraticAlgebra.ext rfl (mul_add ..)
  map_mul' s t := by
    apply QuadraticAlgebra.ext <;> simp [QuadraticAlgebra.re_mul,QuadraticAlgebra.im_mul,hab] <;> ring

theorem split_scaled_letters {A : Type} [CommRing A] (x : ℕ → A) (a b : A) (hh : x 1=a*b) :
    scaleSplit (x 1) a b hh ∘ splitInput x =
      fun j => if j=1 then (⟨0,a⟩ : HSplit A b) else algebraMap A _ (x j) := by
  funext j; by_cases hj : j=1 <;> simp [hj,Function.comp_apply,splitInput,scaleSplit] <;> rfl

theorem nil_fixed_row {A : Type} [CommRing A] [Algebra ℚ A] (c : CollisionCase) (x : ℕ → A)
    (r Z H : A) (n : ℕ) (hz : x 0=r^c.wz*Z) (hh : x 1=r^c.wh*H) (hr : r^(n+1)=0)
    (hn : n≤c.pOrder) (i : Fin 9) (hc : rowCoefficientCheck c i=true ∧ quadraticCheck c i=true) :
    dividedQuad (finitePivot c (splitInput x)) (fixedSlots x c) (x 0) i=
      (algebraMap ℚ A (rowFactor c i)*(rowResidual c i).1.qeval x,
       algebraMap ℚ A (rowFactor c i)*(rowResidual c i).2.qeval x) := by
  let T (j : ℕ) := if j=0 then Z else if j=1 then H else x j
  have hx : x=weightedInput c.wz c.wh r T := by
    funext j; cases j with | zero => simpa [weightedInput,T] using hz | succ j => cases j with
      | zero => simpa [weightedInput,T] using hh
      | succ j => simp [weightedInput,T]
  apply compare_divided_fixed c i x _ _ hc.1 hc.2
  · intro t _ ht
    have hv : rowPrecision c<c.wz*(stateTarget i-packedState t.2)+c.wh*(velocityTarget i-packedVelocity t.2) := by
      simpa [keepCoeff] using ht
    exact split_cut_at r Z H _ _ _ _ n hr _ _ hz hh (lt_of_le_of_lt (Nat.add_le_add_right hn c.wh) hv)
  · intro a b h; rw [hx]; exact weighted_cut _ _ n _ T hr a b (hn.trans_lt h)

theorem lower_three {A : Type} [CommRing A] [IsDomain A] (r x y : A) (hr : r≠0)
    (h : faceQuot r 21 (r^3*x)=faceQuot r 21 (r^3*y)) : faceQuot r 18 x=faceQuot r 18 y := by
  have h0 : faceQuot r 21 (r^3*(x-y))=0 := by rw [mul_sub,map_sub,h,sub_self]
  obtain ⟨t,ht⟩ := Ideal.mem_span_singleton.mp (Ideal.Quotient.eq_zero_iff_mem.mp h0)
  have he : x-y=r^19*t := mul_left_cancel₀ (pow_ne_zero 3 hr) (by
    change r^3*(x-y)=r^3*(r^19*t)
    calc
      _ = r^22*t := ht
      _ = _ := by ring)
  apply sub_eq_zero.mp
  rw [← map_sub,he,map_mul,map_pow,show (faceQuot r 18 r)^19=0 from faceQuot_nil r 18,zero_mul]

end
end QS.NineRowsGenericFibreProof
