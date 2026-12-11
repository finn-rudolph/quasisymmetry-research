module

public import QS.Proofs.NineRowsGenericFibreBranchExpansion
import QS.Lib.CertElimUniversal
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! Soundness of the finite fourth-order comparison. The nine C1 rows
belong to the ideal of the eight frozen branch jets at all parameter values. -/

public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.BranchRank Cert.Place TStar.Grading
noncomputable section

private theorem rep_power {D A : Type} [CommRing A] [Algebra ℚ A] {o : TableOps D} (r : o.Represents A)
    {f : D} {e : A} (he : r.rel f e) (n : ℕ) : r.rel (o.product (List.replicate n f)) (e^n) := by
  induction n with
  | zero => simpa only [List.replicate_zero,TableOps.product,List.foldr_nil,pow_zero,map_one] using r.rat 1
  | succ n ih => rw [List.replicate_succ,pow_succ']; exact r.mul he ih

private theorem sums_exchange {A α β : Type} [AddCommMonoid A] (l : List α) (w : List β) (f : α → β → A) :
    (w.map (fun j => (l.map (fun t => f t j)).sum)).sum = (l.map (fun t => (w.map (f t)).sum)).sum := by
  induction l with
  | nil => simp
  | cons t l ih => simp only [List.map_cons,List.sum_cons,List.sum_map_add,ih]

private theorem summands_slice {A : Type} [CommRing A] (x : ℕ → A) (e : A) (b : SlopeCentre) (i : Fin 9)
    (l : CPoly) (j : Fin 5) :
    Cert.eval x ((l.filter fun t => decide (branchOrd b i t.2 ≤ 4) && digit t.2 6 == j.val).map
      fun t => (t.1,branchCode b i t.2))*e^j.val =
    (l.map fun t => if branchOrd b i t.2 ≤ 4 ∧ digit t.2 6=j.val then
      (t.1:A)*mono x (branchCode b i t.2)*e^j.val else 0).sum := by
  induction l with
  | nil => simp [eval_nil]
  | cons t l ih =>
    rw [List.filter_cons]
    split
    next h =>
      have h' : branchOrd b i t.2 ≤ 4 ∧ digit t.2 6=j.val := by simpa using h
      simp only [List.map_cons,eval_cons,add_mul,List.sum_cons,if_pos h',ih]
    next h =>
      have h' : ¬(branchOrd b i t.2 ≤ 4 ∧ digit t.2 6=j.val) := by simpa using h
      simp only [List.map_cons,List.sum_cons,if_neg h',zero_add,ih]

private theorem select_five {A : Type} [AddMonoid A] (e : ℕ) (he : e<5) (g : Fin 5 → A) :
    ((List.finRange 5).map fun j => if e=j.val then g j else 0).sum = g ⟨e,he⟩ := by
  have H : ∀ j : Fin 5, ((List.finRange 5).map fun k => if j.val=k.val then g k else 0).sum = g j := by
    intro j
    fin_cases j <;> simp [show List.finRange 5 = [0,1,2,3,4] from rfl]
  exact H ⟨e,he⟩

theorem branch_slice_sum {K : Type} [Field K] [CharZero K] (p : ℕ → K) (b : SlopeCentre) (i : Fin 9) :
    let x := mixedPoint p 4
    let e := jetElement p 4 (branchPivot b)
    ((List.finRange 5).map (fun j => Cert.eval x (branchSlice b i j) * e^j.val)).sum =
      familyRow i (branchLetters b x e) 1 (branchHom x) := by
  dsimp only
  let A := JetRing K 4
  let x := mixedPoint p 4
  let e := jetElement p 4 (branchPivot b)
  let L := storedRow i
  let f (t : ℤ × ℕ) (j : Fin 5) : A := if branchOrd b i t.2 ≤ 4 ∧ digit t.2 6=j.val then
    (t.1:A)*mono x (branchCode b i t.2)*e^j.val else 0
  have he : e ∈ mixedIdeal K 4 := mixedJet_in_ideal p 4 _ (branch_pivot_valid b).2
  have hp (j : Fin 5) : Cert.eval x (branchSlice b i j)*e^j.val = (L.map (fun t => f t j)).sum :=
    summands_slice x e b i L j
  change ((List.finRange 5).map (fun j => Cert.eval x (branchSlice b i j)*e^j.val)).sum = _
  simp_rw [hp]
  rw [sums_exchange]
  unfold familyRow
  congr 1
  apply List.map_congr_left
  intro t ht
  simp only [one_pow,mul_one]
  by_cases ho : branchOrd b i t.2 ≤ 4
  · have hx : digit t.2 6 < 5 := by unfold branchOrd at ho; omega
    simp only [f,ho,true_and,select_five _ hx]
    have h := branch_term_small b i x e t ht ho
    rw [mul_assoc,mul_assoc]
    exact congrArg ((t.1:A)*·) h.symm
  · have h := branch_term_large b i x e (mixedIdeal K 4) (mixedIdeal_power K 4) (mixed_mem p 4) he t.2 (Nat.lt_of_not_ge ho)
    simp only [f,ho,false_and,if_false,List.map_const',List.sum_replicate,nsmul_zero]
    change 0 = (t.1 : A)*mono (branchLetters b x e) t.2*branchHom x ^localH i t.2
    rw [mul_assoc,h,mul_zero]

theorem branch_primitive_valid (b : SlopeCentre) (i : Fin 9) :
    0 < (branchPrimitive b i).den ∧ ∀ t ∈ (branchPrimitive b i).terms, t.1 < 256^3 := by
  have H : 0 < (branchPrimitive b i).den ∧ ((branchPrimitive b i).terms.all fun t => decide (t.1<256^3)) = true := by
    cases b <;> fin_cases i <;> decide +kernel
  exact ⟨H.1,fun t ht => of_decide_eq_true (List.all_eq_true.mp H.2 t ht)⟩

private theorem primitive_in_branch {K : Type} [Field K] (p : ℕ → K) (b : SlopeCentre) (i : Fin 9) :
    jetElement p 4 (branchPrimitive b i) ∈ jetIdeal p 4 (branchJets b) := by
  by_cases h : i.val=0
  · simp [branchPrimitive,h,jetElement,numerator]
  · have hi : i.val-1 < (branchJets b).length := by
      have hl : (branchJets b).length=8 := by cases b <;> rfl
      rw [hl]; have := i.isLt; omega
    apply Ideal.subset_span
    refine ⟨branchPrimitive b i,?_,rfl⟩
    change branchPrimitive b i ∈ branchJets b
    simpa only [branchPrimitive,if_neg h,List.getD,List.getElem?_eq_getElem hi,Option.getD_some] using List.getElem_mem hi

theorem branch_rows_mem {K : Type} [Field K] [CharZero K] (p : ℕ → K) (b : SlopeCentre) (i : Fin 9)
    (hc : branchSourceCheck b i = true) :
    familyRow i (branchLetters b (mixedPoint p 4) (jetElement p 4 (branchPivot b))) 1 (branchHom (mixedPoint p 4))
      ∈ jetIdeal p 4 (branchJets b) := by
  let x := mixedPoint p 4
  let e := jetElement p 4 (branchPivot b)
  let r := mixed_rep p 4
  have hcand : r.rel (some (mixedJet (branchPivot b))) e := by
    intro a h; cases Option.some.inj h
    exact ⟨(branch_pivot_valid b).1,mixedJet_value p 4 _ (fun t ht => ((branch_pivot_valid b).2 _ ht).1)⟩
  have hs (j : Fin 5) : r.rel (some (sortedPoly (branchSlice b i j))) (Cert.eval x (branchSlice b i j)) := by
    intro a h; cases Option.some.inj h; exact ⟨Nat.zero_lt_one,sortedPoly_value x _⟩
  have hr : polyRep x (branchProgram b i) (familyRow i (branchLetters b x e) 1 (branchHom x)) := by
    rw [← branch_slice_sum p b i]
    apply r.sum
    intro j _
    exact r.mul (hs j) (rep_power r hcand j.val)
  let c : Place.Poly := ⟨[(storedDen i,unitFactorCode i)],1⟩
  have hscalar : polyRep x (some c) (c.qeval x) := by intro a h; cases Option.some.inj h; exact ⟨Nat.zero_lt_one,rfl⟩
  have hprim : polyRep x (some (mixedJet (branchPrimitive b i))) (jetElement p 4 (branchPrimitive b i)) := by
    intro a h; cases Option.some.inj h
    exact ⟨(branch_primitive_valid b i).1,mixedJet_value p 4 _ (branch_primitive_valid b i).2⟩
  rw [samePoly_sound x hr ((ordinaryRep x).mul hscalar hprim) hc]
  exact Ideal.mul_mem_left _ _ (primitive_in_branch p b i)

end
end QS.NineRowsGenericFibreProof
