module

public import QS.Proofs.NineRowsGenericFibreProfileSlots
import Mathlib.Tactic.FinCases

/-! Transfer the fixed-direction finite certificates to the actual
moving quadratic presentation before the final specialization. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert TStar TStar.Grading
noncomputable section

theorem end_qeval {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (f : Cert.Place.Poly) :
    splitEnd (x 1) (f.qeval (splitInput x))=f.qeval x := by
  have he : (splitEnd (x 1)).toRingHom ∘ splitInput x=x := by
    funext j; by_cases h : j=1
    · subst j; simp [Function.comp_apply,splitInput,splitEnd_apply]
    · exact (show splitEnd (x 1) (splitInput x j)=_ by rw [splitInput,if_neg h]; exact (splitEnd _).commutes _)
  exact (face_qeval_map (splitEnd (x 1)).toRingHom (splitInput x) f).trans (congrArg f.qeval he)

theorem end_movingLift_mod {A B : Type} [CommRing A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B] (φ : A →+* B)
    (c : CollisionCase) (x : ℕ → A) (U : A) (hU : φ U=straightU c (φ ∘ x)) :
    ((movingLift c x U).map (splitEnd (x 1)).toRingHom).map φ=finitePivot c (φ ∘ x) := by
  let p := movingLift c x U
  let F := scalarSplitMap φ (x 1)
  have hp := movingLift_map φ c x U hU
  have he (a : HSplit A (x 1)) : φ (splitEnd (x 1) a)=splitEnd (φ (x 1)) (F a) := by
    simp only [splitEnd_apply,map_add,map_mul]; rfl
  have h : (p.map (splitEnd (x 1)).toRingHom).map φ=(p.map F).map (splitEnd (φ (x 1))).toRingHom := by
    cases p; simp only [QuadPivot.map,AlgHom.toRingHom_eq_coe,AlgHom.coe_toRingHom,he]
  rw [h,show p.map F=finitePivot c (splitInput (φ ∘ x)) from hp]
  unfold finitePivot QuadPivot.map
  congr 1 <;> apply end_qeval

theorem split_cut_at {A : Type} [CommRing A] (r Z H z h : A) (w v n : ℕ) (hr : r^(n+1)=0) (a b : ℕ)
    (hz : z=r^w*Z) (hh : h=r^v*H) (ho : n+v<w*a+v*b) :
    (algebraMap A (HSplit A h) z)^a*(⟨0,1⟩ : HSplit A h)^b=0 := by
  subst z h; exact split_cut r Z H w v n hr a b ho

def collisionRowsChecked (c : CollisionCase) : Prop :=
  (∀ j, rowCoefficientCheck c (pivotRowId j)=true ∧ quadraticCheck c (pivotRowId j)=true) ∧
  ∀ j, neededResidual c j → rowCoefficientCheck c (dividingRowId j)=true ∧ quadraticCheck c (dividingRowId j)=true

theorem fixed_row_mod_power {A : Type} [CommRing A] [Algebra ℚ A] (c : CollisionCase) (x : ℕ → A) (r : A) (n : ℕ)
    (hn : n≤c.pOrder) (Z H : A) (hz : x 0=r^c.wz*Z) (hh : x 1=r^c.wh*H) (i : Fin 9)
    (hc : rowCoefficientCheck c i=true ∧ quadraticCheck c i=true) :
    let X := faceQuot r n ∘ x
    dividedQuad (finitePivot c (splitInput X)) (fixedSlots X c) (X 0) i =
      (algebraMap ℚ _ (rowFactor c i)*(rowResidual c i).1.qeval X,
       algebraMap ℚ _ (rowFactor c i)*(rowResidual c i).2.qeval X) := by
  let π := faceQuot r n
  let X := π ∘ x
  let T (j : ℕ) := if j=0 then Z else if j=1 then H else x j
  have he : x=weightedInput c.wz c.wh r T := by
    funext j; cases j with | zero => simpa [weightedInput,T] using hz | succ j => cases j with
      | zero => simpa [weightedInput,T] using hh
      | succ j => simp [weightedInput,T]
  have hw (a b : ℕ) (h : c.pOrder<faceWeight c.wz c.wh a+faceWeight c.wz c.wh b) : mono X a*mono X b=0 := by
    change mono (π ∘ x) a*mono (π ∘ x) b=0
    rw [he]; exact faceQuot_cut r _ _ n T a b (hn.trans_lt h)
  apply compare_divided_fixed c i X _ hw hc.1 hc.2
  intro t _ ht
  have ht' : rowPrecision c<c.wz*(stateTarget i-packedState t.2)+c.wh*(velocityTarget i-packedVelocity t.2) := by
    simpa [keepCoeff] using ht
  have hz' : X 0=(π r)^c.wz*π Z := by change π (x 0)=_; rw [hz,map_mul,map_pow]
  have hh' : X 1=(π r)^c.wh*π H := by change π (x 1)=_; rw [hh,map_mul,map_pow]
  exact split_cut_at (π r) (π Z) (π H) (X 0) (X 1) _ _ n (faceQuot_nil r n) _ _ hz' hh'
    (lt_of_le_of_lt (Nat.add_le_add_right hn c.wh) ht')

theorem row_factor_unit {A : Type} [CommRing A] [Algebra ℚ A] (c : CollisionCase) (i : Fin 9) :
    IsUnit (algebraMap ℚ A (rowFactor c i)) := by
  have h : rowFactor c i≠0 := by cases c <;> fin_cases i <;> decide +kernel
  exact (isUnit_iff_ne_zero.mpr h).map _

end
end QS.NineRowsGenericFibreProof
