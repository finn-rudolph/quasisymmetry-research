module

public import QS.Proofs.NineRowsGenericFibrePacked
public import QS.Lib.NineRowsGenericFibreDirections
public import QS.Lib.NineRowsGenericFibreCompare
import QS.Lib.CertElimUniversal
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination

/-! The degree-zero radial slice of the C1 arrays. Its coefficient
projection groups the potentially repeated velocity monomials after the
three position digits are evaluated at an integer direction. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open TStar.Grading Cert Cert.Place
noncomputable section

def dirNat : Direction → Fin 3 → ℕ
  | .d135 => ![1,3,5]
  | .d123 => ![1,2,3]

def stateCode (i : Fin 9) (m : ℕ) := m/256^3 + 256^4*(velocityTarget i-packedVelocity m)

def stateDigit (i : Fin 9) (m : ℕ) (j : Fin 5) : ℕ := if j.val < 4 then digit m (j.val+3) else velocityTarget i-packedVelocity m

def stateFit (i : Fin 9) (m : ℕ) : Bool :=
  m < 256^7 && stateCode i m < 256^5 && (List.finRange 5).all (fun j => digit (stateCode i m) j == stateDigit i m j)

def inState (i : Fin 9) (m : ℕ) : Bool := packedState m == stateTarget i

def stateSlice (i : Fin 9) : CPoly := (storedRow i).filter fun t => inState i t.2

def stateCoeff (d : Direction) (m : ℕ) : ℕ := (dirNat d 0)^digit m 0 * (dirNat d 1)^digit m 1 * (dirNat d 2)^digit m 2

def stateArray (d : Direction) (i : Fin 9) : CPoly := (stateSlice i).map fun t => (t.1*stateCoeff d t.2,stateCode i t.2)

set_option maxRecDepth 15000 in
-- Degree and digit checks on the actual depth-zero terms of each C1 row.
set_option maxHeartbeats 1200000 in
theorem state_fits (i : Fin 9) : (stateSlice i).all (fun t => stateFit i t.2) = true := by fin_cases i <;> decide +kernel

private theorem state_term {A : Type} [CommRing A] (d : Direction) (i : Fin 9) (x y : ℕ → A)
    (hp : ∀ j : Fin 3, x j = (dirNat d j : A)) (hv : ∀ j : Fin 4, x (j.val+3) = y j)
    (m : ℕ) (hm : stateFit i m = true) :
    mono x m * y 4 ^ (velocityTarget i-packedVelocity m) = (stateCoeff d m : A)*mono y (stateCode i m) := by
  obtain ⟨⟨h7,h5⟩,hd⟩ := (show (_ ∧ _) ∧ _ from by simpa only [stateFit,Bool.and_eq_true] using hm)
  have he (j : Fin 5) : digit (stateCode i m) j = stateDigit i m j :=
    beq_iff_eq.mp (List.all_eq_true.mp hd j (List.mem_finRange _))
  have hp0 : x 0 = (dirNat d 0 : A) := hp 0
  have hp1 : x 1 = (dirNat d 1 : A) := hp 1
  have hp2 : x 2 = (dirNat d 2 : A) := hp 2
  have hv0 := hv 0; have hv1 := hv 1; have hv2 := hv 2; have hv3 := hv 3
  change x 3 = y 0 at hv0
  change x 4 = y 1 at hv1
  change x 5 = y 2 at hv2
  change x 6 = y 3 at hv3
  rw [mono_fin x (of_decide_eq_true h7 : m < 256^7),mono_fin y (of_decide_eq_true h5 : stateCode i m < 256^5)]
  simp only [Fin.prod_univ_succ,Fin.prod_univ_zero,Fin.val_zero,Fin.val_succ,he,stateDigit,Fin.isValue,
    Nat.reduceAdd,Nat.reduceLT,ite_true,ite_false,mul_one, hp0,hp1,hp2,hv0,hv1,hv2,hv3,stateCoeff,Nat.cast_mul,Nat.cast_pow]
  ring

theorem family_at_state {A : Type} [CommRing A] (d : Direction) (i : Fin 9) (x y : ℕ → A)
    (hp : ∀ j : Fin 3, x j = (dirNat d j : A)) (hv : ∀ j : Fin 4, x (j.val+3) = y j) :
    familyRow i x 0 (y 4) = Cert.eval y (stateArray d i) := by
  unfold familyRow Cert.eval stateArray
  rw [List.map_map]
  let f (t : ℤ × ℕ) := (t.1 : A)*mono x t.2*(0:A)^(stateTarget i-packedState t.2)*y 4^(velocityTarget i-packedVelocity t.2)
  have hf (l : CPoly) (hl : ∀ t ∈ l, t ∈ storedRow i) : (l.map f).sum = ((l.filter (fun t => inState i t.2)).map f).sum := by
    induction l with
    | nil => rfl
    | cons t l ih =>
      rw [List.filter_cons]; split
      · simp only [List.map_cons,List.sum_cons,ih (fun s hs => hl s (.tail _ hs))]
      next h =>
        have hs := (packed_bounds i t (hl _ List.mem_cons_self)).2.2
        have hn : stateTarget i-packedState t.2 ≠ 0 := by simp only [inState,beq_iff_eq] at h; omega
        simp [f,zero_pow hn,ih (fun s hs => hl s (.tail _ hs)),f] at *
  rw [show ((storedRow i).map f).sum = ((stateSlice i).map f).sum from hf _ (fun _ ht => ht)]
  congr 1
  apply List.map_congr_left
  intro t ht
  have hi := (List.mem_filter.mp ht).2
  have he : packedState t.2 = stateTarget i := beq_iff_eq.mp hi
  have hm := state_term d i x y hp hv t.2 (List.all_eq_true.mp (state_fits i) _ ht)
  simp only [f,Function.comp_apply,he,Nat.sub_self,pow_zero,mul_one,Int.cast_mul,Int.cast_natCast]
  linear_combination (t.1 : A)*hm

def stateRatio (d : Direction) (i : Fin 9) := comparisonScale (some (sortedPoly (stateArray d i))) (d.fullAt i)

def stateArrayCheck (d : Direction) (i : Fin 9) := proportional (some (sortedPoly (stateArray d i))) (d.fullAt i)

theorem stateArray_value {A : Type} [CommRing A] [Algebra ℚ A] (d : Direction) (i : Fin 9) (x y : ℕ → A)
    (hp : ∀ j : Fin 3, x j = (dirNat d j : A)) (hv : ∀ j : Fin 4, x (j.val+3) = y j)
    (chk : stateArrayCheck d i = true) :
    stateRatio d i ≠ 0 ∧ familyRow i x 0 (y 4) = algebraMap ℚ A (stateRatio d i) * Cert.eval y (d.fullAt i) := by
  rw [family_at_state d i x y hp hv]
  apply proportional_value y _ chk
  intro r hr
  cases Option.some.inj hr
  exact ⟨Nat.zero_lt_one,sortedPoly_value y _⟩

end
end QS.NineRowsGenericFibreProof
