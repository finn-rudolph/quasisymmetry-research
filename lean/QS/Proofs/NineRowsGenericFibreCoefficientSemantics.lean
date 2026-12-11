module

public import QS.Proofs.NineRowsGenericFibreCoefficientInput
import QS.Lib.CertChart
import QS.Lib.CertElimUniversal
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! The coefficient comparison in the original C1 alphabet. The change of
profile letters is triangular and only three entries need substitution. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place TStar.Grading
noncomputable section

theorem mono_packDigits {A : Type} [CommMonoid A] (x : ℕ → A) {n : ℕ} (e : Fin n → ℕ) (h : ∀ j, e j<256) :
    mono x (packDigits (List.ofFn e))=∏ j : Fin n,x j^e j := by
  induction n generalizing x with
  | zero => simp [packDigits,mono_zero]
  | succ n ih =>
    rw [List.ofFn_succ,Fin.prod_univ_succ]
    change mono x (e 0+256*packDigits (List.ofFn (fun j => e j.succ)))=_
    rw [ChartCalc.Expr.mono_uncons,Nat.add_mul_mod_self_left,Nat.mod_eq_of_lt (h 0),
      Nat.add_mul_div_left _ _ (by decide : 0<256),Nat.div_eq_of_lt (h 0),Nat.zero_add,
      ih (fun j => x (j+1)) (fun j => e j.succ) (fun j => h j.succ)]
    rfl

def rawThree {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (c : CollisionCase) : Fin 3 → A :=
  let f := 4+x 6
  ![f,algebraMap ℚ A (1/2)*((if c=.k135 then x 9 else 0)-f*x 7),x 13-f*x 10]

theorem rawProfile_read {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (c : CollisionCase) (i : Fin 3) :
    polyRep x (rawProfile ordinaryOps (fun j => some (varPoly j)) c i) (rawThree x c i) := by
  let r := ordinaryRep x
  let F := ordinaryOps.add (ordinaryOps.rat 4) (some (varPoly 6))
  let K := if c=.k135 then some (varPoly 9) else ordinaryOps.rat 0
  have hf : r.rel F (4+x 6) := by simpa only [map_ofNat] using r.add (r.rat 4) (ordinaryRep_var x 6)
  have hk : r.rel K (if c=.k135 then x 9 else 0) := by
    unfold K; split <;> first | exact ordinaryRep_var x 9 | simpa only [map_zero] using r.rat 0
  have diff {a b v w} (h : r.rel a v) (k : r.rel b w) : r.rel (tableDiff ordinaryOps a b) (v-w) := by
    simpa only [tableDiff,map_neg,map_one,neg_one_mul,sub_eq_add_neg] using r.add h (r.mul (r.rat (-1)) k)
  fin_cases i
  · exact hf
  · exact r.mul (r.rat _) (diff hk (r.mul hf (ordinaryRep_var x 7)))
  · exact diff (ordinaryRep_var x 13) (r.mul hf (ordinaryRep_var x 10))

def fixedSlots {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (c : CollisionCase) (j : ℕ) : A :=
  if hj : j<21 then
    ![1,(dirNat c.direction 1:A),(dirNat c.direction 2:A),1,x 15,x 16,x 17,1,
      x 2,x 3,x 4,x 5,rawThree x c 0,x 7,x 8,rawThree x c 1,x 10,x 11,x 12,rawThree x c 2,x 14] ⟨j,hj⟩ else 0

theorem liftCode_value {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (c : CollisionCase) (i : Fin 9)
    (t : ℤ × ℕ) (ht : t ∈ storedRow i) :
    (t.1*stateCoeff c.direction t.2 : ℤ)*mono x (liftCode i t.2)*
      (rawThree x c 0)^digit t.2 12*(rawThree x c 1)^digit t.2 15*(rawThree x c 2)^digit t.2 19 =
      (t.1 : A)*mono (fixedSlots x c) t.2*x 0^(stateTarget i-packedState t.2)*x 1^(velocityTarget i-packedVelocity t.2) := by
  have hs : stateTarget i<256 ∧ velocityTarget i<256 := by fin_cases i <;> decide
  have hx (j : Fin 18) : liftExps i t.2 j<256 := by
    fin_cases j <;> first | exact lt_of_le_of_lt (Nat.sub_le ..) hs.1 | exact lt_of_le_of_lt (Nat.sub_le ..) hs.2 |
      exact Nat.mod_lt _ (by decide : 0<256) | exact (by decide : 0<256)
  rw [liftCode,mono_packDigits _ _ hx,mono_fin _ (packed_bounds i t ht).1]
  have h0 : dirNat c.direction 0=1 := by cases c <;> rfl
  simp [Fin.prod_univ_succ,liftExps,fixedSlots,stateCoeff,h0]
  <;> ring

theorem rawTerm_read {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (c : CollisionCase)
    (i : Fin 9) (t : ℤ × ℕ) (ht : t ∈ storedRow i) :
    polyRep x (rawTerm c i t) ((t.1:A)*mono (fixedSlots x c) t.2*x 0^(stateTarget i-packedState t.2)*
      x 1^(velocityTarget i-packedVelocity t.2)) := by
  let r := ordinaryRep x
  let coeff : ℤ := t.1*stateCoeff c.direction t.2
  have hf : r.rel (some (⟨[(coeff,liftCode i t.2)],1⟩ : Poly)) ((coeff:A)*mono x (liftCode i t.2)) := by
    intro p hp; cases Option.some.inj hp
    exact ⟨Nat.zero_lt_one,by simp [Poly.qeval,eval_cons,eval_nil]⟩
  have pow {p q v w} (hp : r.rel p v) (hq : r.rel q w) (e : ℕ) :
      r.rel (if e=0 then q else ordinaryOps.mul q (tablePower ordinaryOps p e)) (w*v^e) := by
    split
    next h => simp [h]; exact hq
    next => exact r.mul hq (tablePower_rep r hp _)
  rw [← liftCode_value x c i t ht]
  exact pow (rawProfile_read x c 2) (pow (rawProfile_read x c 1) (pow (rawProfile_read x c 0) hf _) _) _

theorem fixed_row_coefficients {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (c : CollisionCase) (i : Fin 9)
    (hz : ∀ t ∈ storedRow i, keepCoeff c i t.2=false →
      x 0^(stateTarget i-packedState t.2)*x 1^(velocityTarget i-packedVelocity t.2)=0)
    (hp : ∀ t ∈ coefficientTable c i, 0<t.2.den) (hcheck : rowCoefficientCheck c i=true) :
    familyRow i (fixedSlots x c) (x 0) (x 1)=algebraMap ℚ A (rowFactor c i)*coeffAt x c i := by
  apply samePoly_sound x (p := sourceCoefficients c i) (q := tableCoefficients c i) _ (tableCoefficients_read x c i hp) hcheck
  let f (t : ℤ × ℕ) := (t.1:A)*mono (fixedSlots x c) t.2*x 0^(stateTarget i-packedState t.2)*x 1^(velocityTarget i-packedVelocity t.2)
  have he (l : CPoly) (hl : ∀ t ∈ l, t ∈ storedRow i) : ((l.filter (fun t => keepCoeff c i t.2)).map f).sum = (l.map f).sum := by
    induction l with
    | nil => rfl
    | cons t l ih =>
      rw [List.filter_cons]; split
      · simp only [List.map_cons,List.sum_cons,ih (fun a ha => hl a (.tail _ ha))]
      next h =>
        have h0 := hz t (hl _ List.mem_cons_self) (Bool.eq_false_iff.mpr h)
        have hh : f t=0 := by unfold f; rw [mul_assoc,h0,mul_zero]
        simp only [List.map_cons,List.sum_cons,hh,zero_add,ih (fun a ha => hl a (.tail _ ha))]
  change polyRep x _ (((storedRow i).map f).sum)
  rw [← he _ (fun _ h => h)]
  apply balanced_read (ordinaryRep x)
  intro t ht
  exact rawTerm_read x c i t (List.mem_filter.mp ht).1

end
end QS.NineRowsGenericFibreProof
