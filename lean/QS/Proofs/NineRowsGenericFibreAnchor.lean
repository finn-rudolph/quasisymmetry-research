module

public import QS.Proofs.NineRowsGenericFibreQuadraticBoundary
public import QS.Proofs.NineRowsGenericFibrePivotDivision
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! Restore the exact moving h=0 boundary to the finite quadratic lift.
Its divided h coefficients only need the finite precision of the scan. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place TStar.Grading
noncomputable section

def straightU {A : Type} [CommRing A] [Algebra ℚ A] (c : CollisionCase) (x : ℕ → A) :=
  algebraMap ℚ A (1/(12*directionProd c.direction))*x 6*x 0^3

def basePivotProgram (c : CollisionCase) (j : Fin 6) :=
  let o := ordinaryOps
  let U := o.mul (o.rat (1/(12*directionProd c.direction))) (o.mul (some (varPoly 6)) (tablePower o (some (varPoly 0)) 3))
  ![U,o.rat (-1),o.mul (o.rat (-1/2)) U,o.rat 1,o.rat 0,U] j

theorem straight_base_checks (c : CollisionCase) (j : Fin 6) :
    matchesPoly (basePivotProgram c j) (withoutH (c.pivot j))=true := by cases c <;> fin_cases j <;> decide +kernel

theorem straight_base {A : Type} [CommRing A] [Algebra ℚ A] (c : CollisionCase) (x : ℕ → A) (j : Fin 6) :
    (withoutH (c.pivot j)).qeval x =
      ![straightU c x,-1,-(algebraMap ℚ A (1/2))*straightU c x,1,0,straightU c x] j := by
  let o := ordinaryOps
  let r := ordinaryRep x
  let U := o.mul (o.rat (1/(12*directionProd c.direction))) (o.mul (some (varPoly 6)) (tablePower o (some (varPoly 0)) 3))
  have hu : r.rel U (straightU c x) := by
    unfold straightU; rw [mul_assoc]
    exact r.mul (r.rat _) (r.mul (ordinaryRep_var x 6) (tablePower_rep r (ordinaryRep_var x 0) 3))
  symm
  apply matchesPoly_sound x _ (straight_base_checks c j)
  have hn : algebraMap ℚ A (-1/2) = -(algebraMap ℚ A (1/2)) := by
    rw [show (-1/2:ℚ)=-(1/2) by norm_num,map_neg]
  fin_cases j
  · exact hu
  · change r.rel (o.rat (-1)) (-1); simpa only [map_neg,map_one] using r.rat (-1)
  · exact hn ▸ r.mul (r.rat (-1/2)) hu
  · change r.rel (o.rat 1) 1; simpa only [map_one] using r.rat 1
  · change r.rel (o.rat 0) 0; simpa only [map_zero] using r.rat 0
  · exact hu

def anchor {A : Type} [CommRing A] (h : A) (b : QuadPivot A) (f : QuadPivot (HSplit A h)) : QuadPivot (HSplit A h) :=
  ⟨⟨b.v0,f.v0.im⟩,⟨b.v1,f.v1.im⟩,⟨b.e0,f.e0.im⟩,⟨b.e1,f.e1.im⟩,⟨b.s0,f.s0.im⟩,⟨b.s1,f.s1.im⟩⟩

def movingLift {A : Type} [CommRing A] [Algebra ℚ A] (c : CollisionCase) (x : ℕ → A) (U : A) :=
  anchor (x 1) (boundaryPivot U) (finitePivot c (splitInput x))

theorem anchor_base {A : Type} [CommRing A] (h : A) (b : QuadPivot A) (f : QuadPivot (HSplit A h)) :
    (anchor h b f).map (splitBase h).toRingHom=b := by
  cases b
  simp only [anchor,QuadPivot.map,AlgHom.toRingHom_eq_coe,AlgHom.coe_toRingHom,splitBase_apply]

theorem movingLift_origin {A B : Type} [CommRing A] [Algebra ℚ A] [CommRing B] (ρ : A →+* B)
    (c : CollisionCase) (x : ℕ → A) (U : A) (hU : ρ U=0) (hh : ρ (x 1)=0) :
    ((movingLift c x U).map (splitEnd (x 1)).toRingHom).map ρ=originPivot B := by
  simp [movingLift,anchor,QuadPivot.map,originPivot,boundaryPivot,splitEnd_apply,hU,hh]

theorem movingLift_map {A B : Type} [CommRing A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B] (f : A →+* B)
    (c : CollisionCase) (x : ℕ → A) (U : A) (hU : f U=straightU c (f ∘ x)) :
    (movingLift c x U).map (scalarSplitMap f (x 1))=finitePivot c (splitInput (f ∘ x)) := by
  have half : f (algebraMap ℚ A (1/2))=algebraMap ℚ B (1/2) :=
    DFunLike.congr_fun (Subsingleton.elim (f.comp (algebraMap ℚ A)) (algebraMap ℚ B)) _
  have him (j : Fin 6) : f (((c.pivot j).qeval (splitInput x)).im) = ((c.pivot j).qeval (splitInput (f ∘ x))).im := by
    rw [splitPoly_read,splitPoly_read]
    exact face_qeval_map f x _
  have hre (j : Fin 6) : ((c.pivot j).qeval (splitInput (f ∘ x))).re =
      ![f U,-1,-(algebraMap ℚ B (1/2))*f U,1,0,f U] j := by
    rw [hU,splitPoly_read]; exact straight_base c _ j
  have h (j : Fin 6) :
      (⟨![f U,-1,-(algebraMap ℚ B (1/2))*f U,1,0,f U] j,
        f (((c.pivot j).qeval (splitInput x)).im)⟩ : HSplit B (f (x 1))) =
        (c.pivot j).qeval (splitInput (f ∘ x)) := QuadraticAlgebra.ext (hre j).symm (him j)
  unfold movingLift anchor boundaryPivot finitePivot QuadPivot.map
  congr 1 <;> simp only [scalarSplitMap,RingHom.coe_mk,MonoidHom.coe_mk,OneHom.coe_mk,map_mul,map_neg,map_zero,map_one,half] <;>
    first | exact h 0 | exact h 1 | exact h 2 | exact h 3 | exact h 4 | exact h 5

end
end QS.NineRowsGenericFibreProof
