module

public import QS.Proofs.NineRowsGenericFibreAxialContact
import Mathlib.Tactic.Ring

/-! On the axis a first-layer lift gives constant coefficients divisible
by h² and linear coefficients divisible by h. Valuation divisibility
then puts the actual coordinate u/h in the ring. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert TStar.Grading
noncomputable section

variable {A : Type} [CommRing A] [IsDomain A] [Algebra ℚ A]

theorem axial_remainder (p : QuadPivot A) (y : ℕ → A) (z h : A) (i : Fin 9) (a b : A)
    (he : quadRow p y z h i=(h^2*a,h*b)) :
    (traceRow p y z h i).remainder (y 4)=h^2*a+h*b*y 4 := by
  obtain ⟨hr,hi⟩ := Prod.mk.inj ((quadRow_trace p y z h i).trans he)
  rw [PivotTrace.remainder,hr,hi]

theorem axial_coordinate_integral [ValuationRing A] (p : QuadPivot A) (y : ℕ → A) (z h : A)
    (a b : Fin 9 → A) (hr : ∀ i, familyRow i y z h=0)
    (he : ∀ i, quadRow p y z h i=(h^2*a i,h*b i)) (hs : h^2 ∣ p.s0 ∧ h ∣ p.s1)
    (hJ : IsUnit (PivotTrace.jacobian (fun j => traceRow p y z h (pivotRowId j))).det) : h ∣ y 4 := by
  let u := y 4
  rcases ValuationRing.dvd_total h u with good | ⟨t,ht⟩
  · exact good
  by_cases hu : u=0
  · change h ∣ u; rw [hu]; exact dvd_zero h
  let I := Ideal.span ({h*u} : Set A)
  have hp (j : Fin 3) : (traceRow p y z h (pivotRowId j)).remainder u ∈ I := by
    rw [axial_remainder p y z h _ _ _ (he _)]
    apply Ideal.mem_span_singleton.mpr
    refine ⟨t*a (pivotRowId j)+b (pivotRowId j),?_⟩
    change h^2*_+h*_*u=h*u*_
    rw [ht]; ring
  have hh := (pivotRow_transfer p y z h I hr hp hJ).1
  obtain ⟨v,hv⟩ := Ideal.mem_span_singleton.mp hh
  obtain ⟨s₀,hs₀⟩ := hs.1
  obtain ⟨s₁,hs₁⟩ := hs.2
  refine ⟨v+t*s₀+s₁,mul_left_cancel₀ hu ?_⟩
  change u*u=u*(h*(v+t*s₀+s₁))
  change u*u-p.s0-p.s1*u=h*u*v at hv
  rw [hs₀,hs₁,ht] at hv
  rw [ht]; linear_combination hv

theorem axial_root_of_pivot [ValuationRing A] (p : QuadPivot A) (y : ℕ → A) (z h r : A) (n : ℕ)
    (X : ℕ → A ⧸ faceIdeal r n) (a b : Fin 9 → A) (hh : h≠0) (hr : ∀ i, familyRow i y z h=0)
    (he : ∀ i, quadRow p y z h i=(h^2*a i,h*b i)) (hs : h^2 ∣ p.s0 ∧ h ∣ p.s1)
    (hJ : IsUnit (PivotTrace.jacobian (fun j => traceRow p y z h (pivotRowId j))).det)
    (hp : ∀ j, faceQuot r n (a (pivotRowId j))=0 ∧ faceQuot r n (b (pivotRowId j))=0)
    (hR : ∀ j, ∃ s : A ⧸ faceIdeal r n, IsUnit s ∧
      faceQuot r n (a (dividingRowId j))=s*(axialConstant j).qeval X ∧
      faceQuot r n (b (dividingRowId j))=s*(axialLinear j).qeval X) :
    ∃ w, hasAxialRoot X w := by
  obtain ⟨w,hw⟩ := axial_coordinate_integral p y z h a b hr he hs hJ
  let π := faceQuot r n
  let I := pivotIdeal (h^2) r n
  have hline (i : Fin 9) : (traceRow p y z h i).remainder (y 4)=h^2*(a i+b i*w) := by
    rw [axial_remainder p y z h i _ _ (he i),hw]; ring
  have hj (j : Fin 3) : (traceRow p y z h (pivotRowId j)).remainder (y 4) ∈ I := by
    rw [hline,cancel_pivotIdeal _ _ _ _ (pow_ne_zero 2 hh),map_add,map_mul,(hp j).1,(hp j).2,zero_mul,zero_add]
  have hactual := (pivotRow_transfer p y z h I hr hj hJ).2
  refine ⟨π w,fun j => ?_⟩
  obtain ⟨s,hs,ha,hb⟩ := hR j
  have hrow := hactual (dividingRowId j)
  rw [hline,cancel_pivotIdeal _ _ _ _ (pow_ne_zero 2 hh),map_add,map_mul,ha,hb,mul_assoc,← mul_add] at hrow
  exact hs.mul_right_eq_zero.mp hrow

end
end QS.NineRowsGenericFibreProof
