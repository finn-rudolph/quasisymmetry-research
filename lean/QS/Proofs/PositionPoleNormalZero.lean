module

public import QS.Proofs.PositionPoleNormalRank
import Mathlib.Tactic

public section
namespace QS.TStar.PositionPole.Tangent
open ChartCalc PositionPoleNormalData Matrix

variable {A F : Type*} [CommRing A] [Algebra ℚ A] [Field F] [CharZero F]

private theorem coeff_value (x : ℕ → A) (b : Bool) (i j : Fin 5) :
    (coeff (rowIndex b i) j).ringValue (extended x) = matrix b (x 0) (x 2) i j := by
  rw [coeff,termExpr_value]
  change termValue (extended x) (entryTerms b i j) = termValue (pair (x 0) (x 2)) _
  apply congrArg List.sum
  apply List.map_congr_left
  rintro ⟨q,w⟩ hw
  have h := (Bool.and_eq_true_iff.mp (List.all_eq_true.mp (entry_bounds b i j) _ hw)).1
  apply congrArg (algebraMap ℚ A q * ·)
  apply congrArg List.prod
  apply List.map_congr_left
  rintro ⟨v,n⟩ hv
  have hv' : v<2 := of_decide_eq_true (List.all_eq_true.mp h _ hv)
  interval_cases v <;> rfl

theorem normal_zero (q : A →+* F) (hu : ∀ a, q a ≠ 0 → IsUnit a)
    (D : Derivation ℚ A A) (x : ℕ → A) (dyn : Dynamics D x)
    (hsq : ∀ i j, normal x i*normal x j=0)
    (hconic : ∀ i, q (normal x i)=0)
    (hr : Transcendental ℚ (q (x 0)) ∨ q (x 2)= -4*q (x 0) ∧ (q (x 0))^2= -1)
    (hunit : 1-(q (x 0))^2 ≠ 0) : ∀ i, normal x i=0 := by
  have hwall := hconic 2
  change q ((x 2)^2-8*((x 0)^2-1))=0 at hwall
  rw [map_sub,map_mul,map_sub,map_pow,map_pow,map_one,map_ofNat,sub_eq_zero] at hwall
  obtain ⟨b,det⟩ : ∃ b : Bool, (matrix b (q (x 0)) (q (x 2))).det ≠ 0 := by
    rcases hr with tr | ⟨m,r⟩
    · exact ⟨false,generic_det _ _ tr hwall hunit⟩
    · exact ⟨true,fixed_det _ _ m r⟩
  let M := matrix b (x 0) (x 2)
  have unit : IsUnit M.det := hu _ (by rw [q.map_det,map_matrix]; exact det)
  have eq : M *ᵥ normal x=0 := by
    funext i
    have ri : rowIndex b i<6 := by unfold rowIndex; split <;> omega
    have h := linear_zero D x dyn hsq ⟨rowIndex b i,ri⟩
    simp only [linRow,Expr.sum_ringValue,List.map_ofFn,List.sum_ofFn] at h
    change (∑ j, M i j*normal x j)=0
    convert h using 1
    apply Finset.sum_congr rfl
    intro j _
    exact congrArg₂ (·*·) (coeff_value x b i j).symm (extended_normal x j).symm
  obtain ⟨U,hU⟩ := M.isUnit_iff_isUnit_det.mpr unit
  have z := congrArg ((↑U⁻¹ : Matrix (Fin 5) (Fin 5) A) *ᵥ ·) eq
  rw [←hU,mulVec_mulVec,Units.inv_mul,one_mulVec,mulVec_zero] at z
  exact congrFun z

end QS.TStar.PositionPole.Tangent
