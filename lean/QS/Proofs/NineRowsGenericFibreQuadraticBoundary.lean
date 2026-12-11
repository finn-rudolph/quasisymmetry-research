module

public import QS.Proofs.NineRowsGenericFibreQuadraticRows
import QS.Lib.VelocityFaceIdeals
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! Exact h=0 lift on the moving position base. The equality is over
the full ring, allowing h to have arbitrarily high valuation. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert TStar.Grading MvPolynomial
noncomputable section

def boundaryPivot {A : Type} [CommRing A] [Algebra ℚ A] (U : A) : QuadPivot A :=
  ⟨U,-1,-(algebraMap ℚ A (1/2))*U,1,0,U⟩

-- The two nested quadratic coordinates and the eight boundary letters are specialized together.
set_option maxHeartbeats 700000 in
theorem boundary_quad_zero {A : Type} [CommRing A] [Algebra ℚ A] (y : ℕ → A) (g U z : A)
    (h0 : y 0=1) (h3 : y 3=1) (h12 : y 12=4+16*y 1*y 2*g) (hU : 3*U=4*(g*z^3)) (i : Fin 9) :
    quadRow (boundaryPivot U) y z 0 i=(0,0) := by
  let p := boundaryPivot U
  let Q := QuadraticAlgebra A 0 U
  let C := algebraMap A Q
  let x : ℕ → Q := baseQuad p ∘ quadSlots p y
  let G := g*z^3
  let v (j : ℕ) : Q := if hj : j<8 then ![1,x 4,x 5,x 6,C g,C (y 1),C (y 2),C z] ⟨j,hj⟩ else 0
  have htop (j : Fin 7) : x j=topSlot v j := by
    fin_cases j <;> first | rfl | exact (congrArg C h0).trans (map_one C) | exact (congrArg C h3).trans (map_one C)
  have hω : x 12=4+16*v 5*v 6*v 4 := by
    change C (y 12)=4+16*C (y 1)*C (y 2)*C g
    rw [h12]; simp only [map_add,map_mul,map_ofNat]
  let w (j : ℕ) : Q := if j=4 then v 4*v 7^3 else v j
  have hhalf : 2*algebraMap ℚ A (1/2)=1 := by
    simpa only [map_mul,map_ofNat,map_one] using congrArg (algebraMap ℚ A) (by norm_num : (2:ℚ)*(1/2)=1)
  let f : ℕ → Q := fun j => match j with | 0 => x 4 | 1 => x 5 | 2 => x 6 | _ => C G
  have h₁ : 3*(f 0+f 1)-4*f 3=0 := by
    apply QuadraticAlgebra.ext
    · change 3*(0+U)+0*0*(1+(-1))-(4*G+0*0*0)=0
      linear_combination hU
    · change 3*(1+(-1))+0*(0+U)+U*0*(1+(-1))-(4*0+0*G+U*0*0)=0
      ring
  have h₂ : 2*f 2-(f 0-f 1)=0 := by
    apply QuadraticAlgebra.ext
    · change 2*(-(algebraMap ℚ A (1/2))*U)+0*0*1-(0-U)=0
      linear_combination -U*hhalf
    · change 2*1+0*(-(algebraMap ℚ A (1/2))*U)+U*0*1-(1-(-1))=0
      ring
  have h₃ : f 0*f 1=0 := by
    apply QuadraticAlgebra.ext
    · change 0*U+0*1*(-1)=(0:A); ring
    · change 0*(-1)+1*U+U*1*(-1)=0; ring
  have hs := faceOne_span f
  rw [h₁,h₂,h₃] at hs
  have hm := Ideal.subset_span (Set.mem_range_self (f := fun j : Fin 9 => aeval ![1,f 0,f 1,f 2,f 3] (boundaryForm j)) i)
  rw [hs] at hm
  have he : aeval ![1,f 0,f 1,f 2,f 3] (boundaryForm i)=0 := by simpa using hm
  have hw : ![w 0,w 1,w 2,w 3,w 4] = ![1,f 0,f 1,f 2,f 3] := by
    have hw4 : w 4=f 3 := (congrArg (C g*·) (map_pow C z 3).symm).trans (map_mul C g (z^3)).symm
    funext j; fin_cases j <;> first | exact hw4 | rfl
  obtain ⟨hne,hval⟩ := boundary_value w i
  rw [hw,he] at hval
  have hun := (isUnit_iff_ne_zero.mpr hne).map (algebraMap ℚ Q)
  have hB := hun.mul_right_eq_zero.mp hval.symm
  have H := (packed_top_formula i x v htop hω).2
  rw [show Cert.eval (fun j => if j=4 then v 4*v 7^3 else v j) (packedBoundary i)=0 from hB,mul_zero] at H
  have hh := quadRow_value p y z 0 i
  rw [map_zero] at hh
  have hq : baseQuad p (quadRow p y z 0 i)=0 := hh.trans H
  exact Prod.ext (congrArg QuadraticAlgebra.re hq) (congrArg QuadraticAlgebra.im hq)

end
end QS.NineRowsGenericFibreProof
