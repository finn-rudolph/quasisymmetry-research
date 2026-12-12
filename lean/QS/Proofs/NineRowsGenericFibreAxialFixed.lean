module

public import QS.Proofs.NineRowsGenericFibreLayeredRows

/-! At direction 135 the three moving first derivatives agree exactly
with the first h coefficients of the finite quadratic lift when g=0. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place TStar.Grading
noncomputable section

def tangentFixed {E : Type} (o : TableOps E) (x : ℕ → E) : ℕ → E
  | 0 => x 0
  | 1 => o.rat 3
  | 2 => o.rat 5
  | 8 => x 2
  | 13 => x 7
  | 16 => x 10
  | _ => o.rat 0

def omitG (p : Poly) : Poly := ⟨p.num.filter (fun t => digit t.2 6 == 0),p.den⟩
def firstBase (j : Fin 6) := omitG (withoutH (firstPivot j))

def firstCompare (j : Fin 3) :=
  let o := ordinaryOps
  let F := tangentFactors o (tangentFixed o (fun i => some (varPoly i)))
  let a := o.mul (o.rat (1/600)) (if j=0 then F 1 else if j=1 then F 2 else o.rat 0)
  matchesPoly a (firstBase (![0,2,4] j))

theorem first_compares (j : Fin 3) : firstCompare j=true := by fin_cases j <;> decide +kernel

theorem first_base_value {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (hg : x 6=0) (j : Fin 3) :
    let F := tangentFactors (ringOps A) (tangentFixed (ringOps A) x)
    (withoutH (firstPivot (![0,2,4] j))).qeval x =
      algebraMap ℚ A (1/600)*(if j=0 then F 1 else if j=1 then F 2 else 0) := by
  let j' : Fin 6 := ![0,2,4] j
  have hf : (firstBase j').qeval x=(withoutH (firstPivot j')).qeval x := by
    unfold firstBase omitG Poly.qeval
    rw [eval_at_zero_slot x 6 hg]
  dsimp only
  rw [← show (firstBase j').qeval x=(withoutH (firstPivot (![0,2,4] j))).qeval x from hf]
  symm
  let r := ordinaryRep x
  let X := fun i => some (varPoly i)
  have ht (i : ℕ) : r.rel (tangentFixed ordinaryOps X i) (tangentFixed (ringOps A) x i) := by
    unfold tangentFixed; split <;> first | exact ordinaryRep_var x _ | exact r.rat _
  have hq := tangent_factors_rep r _ _ ht
  apply matchesPoly_sound x _ (first_compares j)
  apply r.mul (r.rat _)
  by_cases h : j=0
  · simpa only [if_pos h] using hq 1
  by_cases h' : j=1
  · simpa only [if_neg h,if_pos h'] using hq 2
  · simpa only [if_neg h,if_neg h',map_zero] using r.rat 0

theorem one_h_layer {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (j : Fin 6) :
    (firstPivot j).qeval x=(withoutH (firstPivot j)).qeval x+x 1*(afterH (firstPivot j)).qeval x := by
  have h := end_qeval x (firstPivot j)
  rw [splitPoly_read,splitEnd_apply] at h
  simpa only [mul_comm] using h.symm

theorem layered_fixed {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (v e : A) (hg : x 6=0)
    (hv : v=(withoutH (firstPivot 0)).qeval x) (he : e=(withoutH (firstPivot 2)).qeval x) :
    layeredPivot x v e=finitePivot .g135 (splitInput x) := by
  have hz : (withoutH (firstPivot 4)).qeval x=0 := by
    simpa only [Matrix.cons_val,show (2:Fin 3)≠0 by decide,show (2:Fin 3)≠1 by decide,Matrix.head_cons,Matrix.tail_cons,Nat.reduceEqDiff,ite_false,mul_zero]
      using first_base_value x hg 2
  have hu : straightU .g135 x=0 := by rw [straightU,hg,mul_zero,zero_mul]
  have f (j : Fin 6) : ((CollisionCase.g135.pivot j).qeval (splitInput x)).re=
      ![(0:A),-1,0,1,0,0] j := by
    rw [splitPoly_read]; simpa only [hu,mul_zero] using straight_base .g135 x j
  have g (j : Fin 6) : ((CollisionCase.g135.pivot j).qeval (splitInput x)).im=(firstPivot j).qeval x := by rw [splitPoly_read]; rfl
  have hm (a : A) (j : Fin 6) (h : a=(withoutH (firstPivot j)).qeval x) : layerTerm x a j=(firstPivot j).qeval x := by
    rw [layerTerm,h,← one_h_layer]
  unfold layeredPivot anchor boundaryPivot finitePivot
  congr 1 <;> apply QuadraticAlgebra.ext
  all_goals first
    | exact (f 0).symm
    | exact (f 1).symm
    | change -_*0=_; rw [mul_zero]; exact (f 2).symm
    | exact (f 3).symm
    | exact (f 4).symm
    | exact (f 5).symm
    | exact (hm v 0 hv).trans (g 0).symm
    | exact (hm e 2 he).trans (g 2).symm
    | exact (hm 0 4 hz.symm).trans (g 4).symm
    | exact (g 1).symm
    | exact (g 3).symm
    | exact (g 5).symm

end
end QS.NineRowsGenericFibreProof
