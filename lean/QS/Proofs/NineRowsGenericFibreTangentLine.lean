module

public import QS.Proofs.NineRowsGenericFibreTangentValue
import Mathlib.Tactic.Ring

/-! The C7 computation implies the first-order equation over every
square-zero thickening of the moving position. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place TStar TStar.Grading
noncomputable section

def pointSlots {A : Type} [CommRing A] (x : ℕ → A) (v e h : A) (j : ℕ) :=
  if j=4 then 0 else if j=5 then h*v else if j=6 then h*e else x j

theorem point_mono {A : Type} [CommRing A] (x : ℕ → A) (v e h : A) (m : ℕ) (hu : x 4=1) (hv : x 5=1) (he : x 6=1) :
    mono (pointSlots x v e h) m = if digit m 4=0 then
      mono x m*h^(digit m 5+digit m 6)*v^digit m 5*e^digit m 6 else 0 := by
  rw [mono_split_prefix _ 7,mono_split_prefix x 7]
  have htail (j : ℕ) : pointSlots x v e h (j+7)=x (j+7) := by simp [pointSlots]
  simp only [htail,Fin.prod_univ_succ,Fin.prod_univ_zero,Fin.val_zero,Fin.val_succ,Nat.reduceAdd,pointSlots,
    Nat.reduceEqDiff,ite_true,ite_false,hu,hv,he,one_pow,mul_one,mul_pow,pow_add]
  split
  next hz => rw [hz,pow_zero]; ring
  next hz => rw [zero_pow hz]; ring

theorem tangent_factor_value {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (v e : A)
    (hV : tangentFactors (ringOps A) x 0*v=tangentFactors (ringOps A) x 1)
    (hE : tangentFactors (ringOps A) x 0*e=tangentFactors (ringOps A) x 2)
    (i : Fin 9) (m : ℕ) (hd : axialDegree i m=1) :
    tangentFactors (ringOps A) x (tangentSlot m)=tangentFactors (ringOps A) x 0*(v^digit m 5*e^digit m 6) := by
  unfold axialDegree at hd
  unfold tangentSlot
  split
  next hv => rw [hv,show digit m 6=0 by omega,pow_one,pow_zero,mul_one,hV]
  split
  next he => rw [he,show digit m 5=0 by omega,pow_zero,pow_one,one_mul,hE]
  next hv he => rw [show digit m 5=0 by omega,show digit m 6=0 by omega,pow_zero,pow_zero,mul_one,mul_one]

theorem tangent_derivative_zero {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (v e : A)
    (hunit : IsUnit (tangentFactors (ringOps A) x 0))
    (hV : tangentFactors (ringOps A) x 0*v=tangentFactors (ringOps A) x 1)
    (hE : tangentFactors (ringOps A) x 0*e=tangentFactors (ringOps A) x 2) (i : Fin 9) :
    ((tangentTerms i).map fun t => (t.1:A)*mono (tangentLetters (ringOps A) x) t.2*
      (x 0)^(stateTarget i-packedState t.2)*(v^(digit t.2 5)*e^(digit t.2 6))).sum=0 := by
  apply hunit.mul_right_eq_zero.mp
  rw [← List.sum_map_mul_left]
  have H := tangent_sum_zero x i
  refine Eq.trans ?_ H
  unfold tangentSum
  congr 1
  apply List.map_congr_left
  intro t ht
  obtain ⟨_,hd⟩ := of_decide_eq_true (List.mem_filter.mp ht).2
  rw [eval_cons,eval_nil,add_zero,tangent_factor_value x v e hV hE i t.2 hd]
  ring

theorem tangent_family_line {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (v e h : A)
    (hunit : IsUnit (tangentFactors (ringOps A) x 0))
    (hV : tangentFactors (ringOps A) x 0*v=tangentFactors (ringOps A) x 1)
    (hE : tangentFactors (ringOps A) x 0*e=tangentFactors (ringOps A) x 2)
    (hn : h^2=0) (i : Fin 9) :
    let L := tangentLetters (ringOps A) x
    familyRow i (pointSlots L v e h) (x 0) h=familyRow i (pointSlots L v e 0) (x 0) 0 := by
  let L := tangentLetters (ringOps A) x
  let f (t : ℤ × ℕ) := (t.1:A)*mono L t.2*x 0^(stateTarget i-packedState t.2)*(v^digit t.2 5*e^digit t.2 6)
  let s (b : A) (t : ℤ × ℕ) := (t.1:A)*mono (pointSlots L v e b) t.2*x 0^(stateTarget i-packedState t.2)*b^(velocityTarget i-packedVelocity t.2)
  have hL (j : Fin 3) : L (4+j.val)=1 := by fin_cases j <;> simp [L,tangentLetters,ringOps]
  have hs (b : A) (t : ℤ × ℕ) :
      s b t=if digit t.2 4=0 then f t*b^axialDegree i t.2 else 0 := by
    unfold s; rw [point_mono L v e b t.2 (hL 0) (hL 1) (hL 2)]
    split <;> simp [*,f,axialDegree,pow_add] <;> ring
  have hd (m : ℕ) (hm : 2≤m) : h^m=0 := by
    obtain ⟨a,ha⟩ := Nat.exists_eq_add_of_le hm
    rw [ha,pow_add,hn,zero_mul]
  have heq (l : CPoly) : (l.map (s h)).sum = (l.map (s 0)).sum+
      h*((l.filter (fun t => decide (digit t.2 4=0 ∧ axialDegree i t.2=1))).map f).sum := by
    induction l with
    | nil => simp
    | cons t l ih =>
      simp only [List.map_cons,List.sum_cons,List.filter_cons,hs]
      by_cases hu : digit t.2 4=0
      · rcases Nat.lt_trichotomy (axialDegree i t.2) 1 with h₀|h₁|h₂
        · have hz : axialDegree i t.2=0 := by omega
          simp [hu,hz,ih,add_assoc]
        · simp [hu,h₁,ih]; ring
        · simp [hu,hd _ h₂,Nat.ne_of_gt h₂,show axialDegree i t.2≠0 by omega,ih]
      · simp [hu,ih]
  have H := heq (storedRow i)
  have hz : ((tangentTerms i).map f).sum=0 := tangent_derivative_zero x v e hunit hV hE i
  change _ = _+h*((tangentTerms i).map f).sum at H
  rw [hz,mul_zero,add_zero] at H
  exact H

end
end QS.NineRowsGenericFibreProof
