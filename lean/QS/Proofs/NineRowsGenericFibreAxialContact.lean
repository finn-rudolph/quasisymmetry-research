module

public import QS.Proofs.NineRowsGenericFibreFiniteLift
import Mathlib.Tactic.Ring

/-! When h divides r^6, the ordinary precision 24 already controls the
weight-18 axial minor after one more division by h. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place TStar.Grading
noncomputable section

def axialAtG (j : Fin 4) : Poly :=
  let p := (CollisionCase.g135.residual j).1
  ⟨p.num.filter (fun t => digit t.2 6 == 0),p.den⟩

-- Exact comparison after filtering the four finite coefficient lists.
set_option maxRecDepth 10000 in
theorem axial_h_coefficients (j : Fin 4) :
    (withoutH (axialAtG j)).num=[] ∧ afterH (axialAtG j)=axialConstant j := by
  constructor
  · fin_cases j <;> decide +kernel
  · unfold afterH axialConstant axialAtG
    congr 1
    fin_cases j <;> decide +kernel

theorem axial_components {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (hx : x 6=0) (j : Fin 4) :
    (CollisionCase.g135.residual j).1.qeval x=x 1*(axialConstant j).qeval x ∧
    (CollisionCase.g135.residual j).2.qeval x=(axialLinear j).qeval x := by
  have hg : (axialAtG j).qeval x=(CollisionCase.g135.residual j).1.qeval x := by
    unfold Poly.qeval axialAtG; rw [eval_at_zero_slot x 6 hx]
  have hs := end_qeval x (axialAtG j)
  rw [splitPoly_read,splitEnd_apply] at hs
  obtain ⟨h₀,h₁⟩ := axial_h_coefficients j
  have hzero : (withoutH (axialAtG j)).qeval x=0 := by unfold Poly.qeval; rw [h₀,eval_nil,mul_zero]
  constructor
  · rw [← hg,← hs]; simpa only [hzero,h₁,zero_add,mul_comm]
  · unfold Poly.qeval axialLinear; rw [eval_at_zero_slot x 6 hx]

def axialMinorValue {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) :=
  scalarValue .g135 false 0 0 (fun j => (axialConstant j).qeval x) (fun j => (axialLinear j).qeval x)

theorem axialMinor_map {A B : Type} [CommRing A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B] (f : A →+* B) (x : ℕ → A) :
    f (axialMinorValue x)=axialMinorValue (f ∘ x) := by
  simp only [axialMinorValue,scalarValue,Bool.false_eq_true,ite_false,if_neg (by decide : CollisionCase.g135≠.k135),
    map_add,map_mul,map_sub,map_intCast,map_ofNat,map_neg,face_qeval_map]

theorem axial_minor_factor {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (hx : x 6=0) :
    residualScalar x .g135 false=x 1*axialMinorValue x := by
  simp only [residualScalar,axialMinorValue,scalarValue,Bool.false_eq_true,ite_false,if_neg (by decide : CollisionCase.g135≠.k135),
    (axial_components x hx _).1,(axial_components x hx _).2]
  ring

theorem axial_face_of_contact {A B : Type} [CommRing A] [IsDomain A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B]
    (ρ : A →+* B) (r : A) (hr : r≠0) (hr₀ : ρ r=0) (x : ℕ → A) (hg : x 6=0)
    (hh : r^3*x 1≠0) (hc : r^3*x 1 ∣ r^6)
    (hu : ∃ u, hasResidualRoot (faceQuot r 24 ∘ weightedInput 2 3 r x) .g135 u) :
    edgeMinorAxial.qeval (ρ ∘ x)=0 := by
  let y := weightedInput 2 3 r x
  let h := r^3*x 1
  let π := faceQuot r 24
  let φ := faceQuot r 18
  obtain ⟨u,hq,hv⟩ := hu
  have hy : (π ∘ y) 6=0 := (congrArg π hg).trans (map_zero π)
  have he : residualScalar (π ∘ y) .g135 false=0 := scalar_zero_of_root .g135 false _ _ u _ _ hq hv
  rw [axial_minor_factor _ hy,← axialMinor_map] at he
  have hmul : π (h*axialMinorValue y)=0 := (map_mul π _ _).trans he
  obtain ⟨s,hs⟩ := Ideal.mem_span_singleton.mp (Ideal.Quotient.eq_zero_iff_mem.mp hmul)
  obtain ⟨v,hv'⟩ := hc
  have ha : axialMinorValue y=r^19*(v*s) := by
    apply mul_left_cancel₀ (a := h) hh
    calc
      _ = r^25*s := hs
      _ = r^19*(r^6*s) := by ring
      _ = _ := by rw [hv']; ring
  have hminor : axialMinorValue (φ ∘ y)=0 := by
    rw [← axialMinor_map,ha,map_mul,map_pow,show (φ r)^19=0 from faceQuot_nil r 18,zero_mul]
  have H := matchesPoly_sound (φ ∘ y) (axialProgram_read _ (faceQuot_cut r 2 3 18 x)) axial_scalar_check
  have hw : (axialEdge.num.all fun t => faceWeight 2 3 t.2 == 18)=true := by decide +kernel
  rw [← axial_edge_read _ (show (ρ ∘ x) 6=0 from (congrArg ρ hg).trans (map_zero ρ))]
  apply homogeneous_face_zero ρ r hr hr₀ 2 3 18 x _ (fun t ht => beq_iff_eq.mp (List.all_eq_true.mp hw t ht))
  exact H.symm.trans hminor

end
end QS.NineRowsGenericFibreProof
