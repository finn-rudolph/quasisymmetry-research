module

public import QS.Proofs.NineRowsGenericFibrePacked
public import QS.Proofs.NineRowsGenericFibreC2
import QS.Lib.CertElimUniversal
import Mathlib.Tactic.FinCases

/-! The velocity boundary of the packed C1 rows over moving position
coordinates (1,C,D). The universal alphabet here is (a,u,v,eta,g,C,D,z),
where omega_F = 4 + 16 C D g. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open TStar.Grading Cert Cert.Place
noncomputable section

def topSlice (i : Fin 9) := (storedRow i).filter fun t => packedVelocity t.2 == velocityTarget i

def packDigits (l : List ℕ) := l.foldr (fun a n => a+256*n) 0

def topExps (i : Fin 9) (m : ℕ) : Fin 8 → ℕ := ![digit m 3,digit m 4,digit m 5,digit m 6,
  0,digit m 1,digit m 2,stateTarget i-packedState m]

def boundaryExps (i : Fin 9) (m : ℕ) : Fin 8 → ℕ := ![digit m 0,digit m 1,digit m 2,digit m 3,
  digit m 4,positionBias i+1,positionBias i+1,3*digit m 4]

def topWord (s : Fin 8 → ℕ) := packDigits (List.ofFn s)
def wordFits (s : Fin 8 → ℕ) := decide (topWord s < 256^8) &&
  (List.finRange 8).all (fun j => digit (topWord s) j == s j)

def topFits (i : Fin 9) (m : ℕ) := decide (m < 256^13) &&
  (List.range 5).all (fun j => digit m (7+j) == 0) && wordFits (topExps i m)

def topOmega : Option Place.Poly := some ⟨[(4,0),(16,256^4+256^5+256^6)],1⟩

def topTermProgram (i : Fin 9) (t : ℤ × ℕ) :=
  ordinaryOps.mul (some ⟨[(t.1,topWord (topExps i t.2))],1⟩)
    (ordinaryOps.product (List.replicate (digit t.2 12) topOmega))

def topProgram (i : Fin 9) := ordinaryOps.sum ((topSlice i).map (topTermProgram i))

def boundaryArray (i : Fin 9) : CPoly :=
  (packedBoundary i).map fun t => (t.1,topWord (boundaryExps i t.2))

def packedTopScale (i : Fin 9) := comparisonScale (topProgram i) (boundaryArray i)
def topCheck (i : Fin 9) := proportional (topProgram i) (boundaryArray i)

-- All source terms are checked before the computation projects any position or profile digit.
set_option maxRecDepth 16000 in
set_option maxHeartbeats 1000000 in
theorem top_fits (i : Fin 9) : (topSlice i).all (fun t => topFits i t.2) = true := by
  fin_cases i <;> decide +kernel

theorem boundary_fits (i : Fin 9) : (packedBoundary i).all
    (fun t => decide (t.2 < 256^5) && wordFits (boundaryExps i t.2)) = true := by
  fin_cases i <;> decide +kernel

theorem top_checks (i : Fin 9) : topCheck i = true := by fin_cases i <;> decide +kernel

theorem mono_word {A : Type*} [CommMonoid A] (x : ℕ → A) (s : Fin 8 → ℕ) (h : wordFits s = true) :
    mono x (topWord s) = ∏ j : Fin 8, x j ^ s j := by
  obtain ⟨hb,hd⟩ := Bool.and_eq_true_iff.mp h
  rw [mono_fin _ (of_decide_eq_true hb : topWord s < 256^8)]
  exact Finset.prod_congr rfl (fun j _ => congrArg (x j ^ ·) (beq_iff_eq.mp (List.all_eq_true.mp hd j (List.mem_finRange _))))

private theorem oneTerm_rep {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (k : ℤ) (m : ℕ) :
    polyRep x (some ⟨[(k,m)],1⟩) ((k : A)*mono x m) := by
  intro r hr
  cases Option.some.inj hr
  exact ⟨Nat.zero_lt_one,by simp [Place.Poly.qeval,eval_cons,eval_nil]⟩

private theorem omega_rep {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A) :
    polyRep x topOmega (4+16*x 5*x 6*x 4) := by
  intro r hr
  cases Option.some.inj hr
  refine ⟨Nat.zero_lt_one,?_⟩
  rw [Place.Poly.qeval,eval_cons,eval_cons,eval_nil,mono_zero,
    mono_fin _ (by decide : 256^4+256^5+256^6 < 256^7)]
  simp only [Fin.prod_univ_succ,Fin.prod_univ_zero,Fin.val_zero,Fin.val_succ,Nat.reduceAdd,digit,Nat.reducePow,
    Nat.reduceDiv,Nat.reduceMod,pow_zero,pow_one,Int.cast_ofNat,Nat.cast_one,div_one,map_one]
  ring

private theorem rep_pow {A E : Type*} [CommRing A] [Algebra ℚ A] {o : TableOps E} (r : o.Represents A)
    {p : E} {v : A} (h : r.rel p v) (n : ℕ) : r.rel (o.product (List.replicate n p)) (v^n) := by
  induction n with
  | zero => simpa only [List.replicate_zero,TableOps.product,List.foldr_nil,pow_zero,map_one] using r.rat 1
  | succ n ih => rw [List.replicate_succ,pow_succ']; exact r.mul h ih

theorem familyTop_slice {A : Type*} [CommRing A] (i : Fin 9) (x : ℕ → A) (z : A) :
    familyTop i x z = ((topSlice i).map fun t => (t.1 : A)*mono x t.2*z^(stateTarget i-packedState t.2)).sum := by
  let f (t : ℤ × ℕ) := (t.1 : A)*mono x t.2*z^(stateTarget i-packedState t.2)
  have H (l : CPoly) (hl : ∀ t ∈ l, t ∈ storedRow i) :
      (l.map (fun t => f t*(0:A)^(velocityTarget i-packedVelocity t.2))).sum =
      ((l.filter fun t => packedVelocity t.2 == velocityTarget i).map f).sum := by
    induction l with
    | nil => rfl
    | cons t l ih =>
      rw [List.filter_cons]; split
      next h => simp [beq_iff_eq.mp h,ih (fun s hs => hl s (.tail _ hs))]
      next h =>
        have hn := (packed_bounds i t (hl t List.mem_cons_self)).2.1
        have hd : velocityTarget i-packedVelocity t.2 ≠ 0 := by simp only [beq_iff_eq] at h; omega
        simp [zero_pow hd,ih (fun s hs => hl s (.tail _ hs))]
  exact H _ (fun _ h => h)

def topSlot {A : Type*} [CommRing A] (y : ℕ → A) : Fin 7 → A := ![1,y 5,y 6,y 0,y 1,y 2,y 3]

private theorem topTerm_rep {A : Type*} [CommRing A] [Algebra ℚ A] (i : Fin 9) (x y : ℕ → A)
    (hs : ∀ j : Fin 7, x j = topSlot y j) (ho : x 12 = 4+16*y 5*y 6*y 4)
    (t : ℤ × ℕ) (ht : t ∈ topSlice i) :
    polyRep y (topTermProgram i t) ((t.1 : A)*mono x t.2*y 7^(stateTarget i-packedState t.2)) := by
  obtain ⟨⟨hb,hz⟩,hw⟩ := (show (_ ∧ _) ∧ _ from by
    simpa only [topFits,Bool.and_eq_true] using List.all_eq_true.mp (top_fits i) t ht)
  have hz' (j : Fin 5) : digit t.2 (7+j.val) = 0 :=
    beq_iff_eq.mp (List.all_eq_true.mp hz j.val (List.mem_range.mpr j.isLt))
  have hm := (ordinaryRep y).mul (oneTerm_rep y t.1 (topWord (topExps i t.2)))
    (rep_pow (ordinaryRep y) (omega_rep y) (digit t.2 12))
  suffices heq : (t.1 : A)*mono x t.2*y 7^(stateTarget i-packedState t.2) =
      (t.1 : A)*mono y (topWord (topExps i t.2))*(4+16*y 5*y 6*y 4)^digit t.2 12 by
    rw [heq]; exact hm
  rw [mono_word _ _ hw,mono_fin _ (of_decide_eq_true hb : t.2 < 256^13)]
  have hx0 : x 0 = 1 := hs 0
  have hx1 : x 1 = y 5 := hs 1
  have hx2 : x 2 = y 6 := hs 2
  have hx3 : x 3 = y 0 := hs 3
  have hx4 : x 4 = y 1 := hs 4
  have hx5 : x 5 = y 2 := hs 5
  have hx6 : x 6 = y 3 := hs 6
  have he7 : digit t.2 7 = 0 := hz' 0
  have he8 : digit t.2 8 = 0 := hz' 1
  have he9 : digit t.2 9 = 0 := hz' 2
  have he10 : digit t.2 10 = 0 := hz' 3
  have he11 : digit t.2 11 = 0 := hz' 4
  simp only [Fin.prod_univ_succ,Fin.prod_univ_zero,Fin.val_zero,Fin.val_succ,Nat.reduceAdd,topExps,Matrix.cons_val_zero,Matrix.cons_val_succ,
    hx0,hx1,hx2,hx3,hx4,hx5,hx6,ho,he7,he8,he9,he10,he11,pow_zero,one_pow,mul_one,one_mul]
  ring

theorem boundary_array_value {A : Type*} [CommRing A] [Algebra ℚ A] (i : Fin 9) (y : ℕ → A) :
    Cert.eval y (boundaryArray i) =
      (y 5*y 6)^(positionBias i+1)*Cert.eval (fun j => if j=4 then y 4*y 7^3 else y j) (packedBoundary i) := by
  unfold boundaryArray Cert.eval
  rw [List.map_map,← List.sum_map_mul_left]
  congr 1
  apply List.map_congr_left
  intro t ht
  obtain ⟨hb,hw⟩ := Bool.and_eq_true_iff.mp (List.all_eq_true.mp (boundary_fits i) t ht)
  dsimp only [Function.comp_apply]
  rw [mono_word _ _ hw,mono_fin _ (of_decide_eq_true hb : t.2 < 256^5)]
  simp only [Fin.prod_univ_succ,Fin.prod_univ_zero,Fin.val_zero,Fin.val_succ,Nat.reduceAdd,boundaryExps,
    Matrix.cons_val_zero,Matrix.cons_val_succ,Nat.reduceEqDiff,ite_true,ite_false,mul_pow,← pow_mul,mul_one]
  ring

theorem packed_top_formula {A : Type} [CommRing A] [Algebra ℚ A] (i : Fin 9) (x y : ℕ → A)
    (hs : ∀ j : Fin 7, x j = topSlot y j) (ho : x 12 = 4+16*y 5*y 6*y 4) :
    packedTopScale i ≠ 0 ∧ familyTop i x (y 7) =
      (algebraMap ℚ A (packedTopScale i)*(y 5*y 6)^(positionBias i+1))*
        Cert.eval (fun j => if j=4 then y 4*y 7^3 else y j) (packedBoundary i) := by
  rw [familyTop_slice]
  have H := proportional_value y ((ordinaryRep y).sum _ _ _ (topTerm_rep i x y hs ho)) (top_checks i)
  rw [boundary_array_value,← mul_assoc] at H
  exact H

end
end QS.NineRowsGenericFibreProof
