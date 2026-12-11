module

public import QS.Proofs.NineRowsGenericFibreC4Input
public import QS.Lib.NineRowsGenericFibreJetOps
public import QS.Defs.CertMacaulay
import QS.Lib.CertElimUniversal
import Mathlib.Tactic.Ring

/-! Degree-ten interpolation on the three local quotients.
Every free local variable has projective weight one since the pivot is η
in each chart. Padding a local monomial by the centre coordinate to degree
ten kills it in the other two truncated neighbourhoods. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.BranchRank

noncomputable section

def padExp (b : Centre) (m : ℕ) : Fin 5 → ℕ :=
  b.lift (10-localDegree m) 0 (digit m 0) (digit m 1) (digit m 2)

def pad (b : Centre) (m : ℕ) : ℕ :=
  let ex := padExp b m
  ex 0 + 256*(ex 1 + 256*(ex 2 + 256*(ex 3 + 256*ex 4)))

private def padTest (b : Centre) (m : ℕ) : Bool :=
  (pad b m < 256^5) && (Macaulay.columns [1,1,1,2,1] 10).contains (pad b m) &&
    (List.finRange 5).all fun j => digit (pad b m) j == padExp b m j

private theorem pad_all (b : Centre) : (columns b.order).all (padTest b) = true := by
  cases b <;> decide +kernel

theorem pad_mem {b : Centre} {m : ℕ} (hm : m ∈ columns b.order) :
    pad b m ∈ Macaulay.columns [1,1,1,2,1] 10 := by
  have h := List.all_eq_true.mp (pad_all b) m hm
  exact List.contains_iff_mem.mp (Bool.and_eq_true_iff.mp (Bool.and_eq_true_iff.mp h).1).2

theorem mono_pad {A : Type*} [CommMonoid A] (y : ℕ → A) {b : Centre} {m : ℕ}
    (hm : m ∈ columns b.order) :
    mono y (pad b m) = ∏ j : Fin 5, y j ^ padExp b m j := by
  obtain ⟨⟨hb,_⟩,hx⟩ := (show (_ ∧ _) ∧ _ from by
    simpa only [padTest,Bool.and_eq_true] using List.all_eq_true.mp (pad_all b) m hm)
  rw [mono_fin y (of_decide_eq_true hb : pad b m < 256^5)]
  exact Finset.prod_congr rfl (fun j _ => congrArg (y j ^ ·)
    (beq_iff_eq.mp (List.all_eq_true.mp hx j (List.mem_finRange j))))

theorem jetX_pow (K : Type) [Field K] (n : ℕ) (j : Fin 3) (s : ℕ) (hs : n < s) :
    (jetX K n j)^s = 0 := by
  change (Ideal.Quotient.mk (jetModulus K n) (localVar K j))^s = 0
  rw [← map_pow,Ideal.Quotient.eq_zero_iff_mem]
  apply Ideal.pow_le_pow_right hs
  exact Ideal.pow_mem_pow (by
    change localVar K j ∈ MvPolynomial.idealOfVars (Fin 3) K
    simp only [localVar,j.isLt,dite_true,MvPolynomial.idealOfVars]
    exact Ideal.subset_span ⟨_,rfl⟩) _

end
end QS.NineRowsGenericFibreProof
