module

public import QS.Proofs.PositionPoleNormalCheck
public import QS.Proofs.PositionPoleReduction
import Mathlib.Tactic

/-! Transfer of the certified normal linearization to a quotient in which all
products of two normal variables vanish. -/

public section
namespace QS.TStar.PositionPole.Tangent
open ChartCalc PositionPoleNormalData

variable {A : Type*} [CommRing A] [Algebra ℚ A]

@[expose] def termValue (x : ℕ → A) (t : Terms) : A :=
  (t.map fun (c,w) => algebraMap ℚ A c * (w.map (fun (i,n) => (x i)^n)).prod).sum

theorem termExpr_value (x : ℕ → A) (y : ℕ → Expr) (t : Terms) :
    (termExpr y t).ringValue x = termValue (fun i => (y i).ringValue x) t := by
  simp only [termExpr,termValue,Expr.sum_ringValue,List.map_map,Function.comp_def]
  apply congrArg List.sum
  apply List.map_congr_left
  rintro ⟨c,w⟩ hw
  clear hw
  apply congrArg (algebraMap ℚ A c * ·)
  induction w with
  | nil => simp [Expr.ringValue]
  | cons a w ih => simp [Expr.ringValue,ih]

theorem termValue_map {B : Type*} [CommRing B] [Algebra ℚ B] (f : A →+* B) (x : ℕ → A)
    (t : Terms) : f (termValue x t) = termValue (f ∘ x) t := by
  simp [termValue,map_list_sum,map_list_prod,List.map_map,Function.comp_def,RingHom.map_rat_algebraMap]

private theorem rawSeed_value (x : ℕ → A) (j : Fin 6) :
    (rawSeed j).ringValue (extended x) = formValue x (seed j) := by
  rw [rawSeed,formExpr_apply]
  apply form_congr _ _ _ 6 (seed_bounded _)
  intro i hi
  interval_cases i <;> rfl

private theorem rawField_value (D : Derivation ℚ A A) (x : ℕ → A) (h : Dynamics D x) (i : Fin 7) :
    (rawField i).ringValue (extended x) = D (extended x i) := by
  have d0 := h.deriv 0; have d1 := h.deriv 1; have d2 := h.deriv 2
  have d3 := h.deriv 3; have d4 := h.deriv 4; have d5 := h.deriv 5
  have steps := rawSeed_value x
  fin_cases i <;> simp only [rawField,dmExpr,drExpr,speedExpr,rawLetter,
    Lines.minus,Lines.halfOf,Expr.ringValue,extended,steps,map_ofNat,map_one]
  all_goals first
    | (simpa [components,fieldSeeds,speed,half,sub_eq_add_neg] using d0.symm)
    | (simpa [components,fieldSeeds,speed,half,sub_eq_add_neg] using d1.symm)
    | (simpa [components,fieldSeeds,speed,half,sub_eq_add_neg] using d2.symm)
    | (simpa [components,fieldSeeds,speed,half,sub_eq_add_neg] using d3.symm)
    | (simpa [components,fieldSeeds,speed,half,sub_eq_add_neg] using d4.symm)
    | (simpa [components,fieldSeeds,speed,half,sub_eq_add_neg] using d5.symm)
    | (rw [map_sub,D.leibniz,D.leibniz_pow,map_sub,D.leibniz_pow,D.map_one_eq_zero,
          show D (8:A)=0 from D.map_natCast 8]
       change D (x 0)=_ at d0; change D (x 2)=_ at d2
       rw [d0,d2]
       simp [components,fieldSeeds,speed,half,smul_eq_mul,nsmul_eq_mul]
       ring)

private theorem correction_zero (x : ℕ → A) (hs : ∀ i j, normal x i*normal x j=0) (i : Fin 13) :
    (correction i).ringValue (extended x)=0 := by
  have h (tag : Option (Fin 5 × Fin 5)) : (factor tag).ringValue (extended x)=0 := by
    rcases tag with _|⟨a,b⟩
    · simp [factor,Lines.minus,Expr.ringValue,extended,sub_eq_add_neg,map_ofNat]
    · simpa only [factor,Expr.ringValue,extended_normal] using hs a b
  simp [correction,Expr.sum_ringValue,List.map_map,Function.comp_def,Expr.ringValue,h]

theorem linear_zero (D : Derivation ℚ A A) (x : ℕ → A) (h : Dynamics D x)
    (hs : ∀ i j, normal x i*normal x j=0) (i : Fin 6) : (linRow i).ringValue (extended x) = 0 := by
  let y := extended x
  have check (j : Fin 13) : (input j).ringValue y = (output j).ringValue y := by
    have eq := Expr.ringValue_eq_of_check y _ _ (jet_check j)
    simpa only [Expr.ringValue,y,correction_zero x hs,add_zero] using eq
  have V (k : ℕ) : (jet k).ringValue y = D (y k) := by
    by_cases hk : k<7
    · have ck := check (⟨k,by omega⟩ : Fin 13)
      simp only [input,output,hk,ite_true] at ck
      exact ck.symm.trans (rawField_value D x h ⟨k,hk⟩)
    · have len : fields.length=7 := by decide +kernel
      have ze : fields[k]?=none := List.getElem?_eq_none (by omega)
      simp only [jet,ze,Option.getD_none,termExpr,List.map_nil,Expr.sum_ringValue,List.sum_nil]
      obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le (show 7≤k by omega)
      rw [show 7+k=k+7 by omega]
      change 0=D 0
      exact (map_zero D).symm
  have df (v : Expr) := Expr.diff_ringValue D y jet V v
  have h0 : (linRow 0).ringValue y=0 := by
    have ck := check 7
    rw [show input 7=rawSeed 3 from rfl,show output 7=linRow 0 from rfl] at ck
    exact ck.symm.trans ((rawSeed_value x 3).trans (h.rows 0))
  have h5 : (linRow 5).ringValue y=0 := by
    have ck := check 12
    rw [show input 12=rawSeed 4 from by simp [input],show output 12=linRow 5 from by simp [output]] at ck
    exact ck.symm.trans ((rawSeed_value x 4).trans (h.rows 1))
  have step (k : Fin 4) : (linRow k).ringValue y=0 → (linRow (k.val+1)).ringValue y=0 := by
    intro hv
    have e := (check (⟨k.val+8,by omega⟩ : Fin 13)).symm
    have ee : (linRow (k.val+1)).ringValue y=((linRow k.val).diff jet).ringValue y := by
      simpa [input,output,show ¬k.val+8<7 by omega,show k.val+8≠7 by omega,
        show k.val+8≠12 by omega] using e
    rw [ee,df,hv,map_zero]
  have h1 := step 0 h0
  have h2 := step 1 h1
  have h3 := step 2 h2
  have h4 := step 3 h3
  fin_cases i <;> first | exact h0 | exact h1 | exact h2 | exact h3 | exact h4 | exact h5

end QS.TStar.PositionPole.Tangent
