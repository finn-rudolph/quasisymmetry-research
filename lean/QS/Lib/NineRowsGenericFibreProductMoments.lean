module

public import QS.Lib.NineRowsGenericFibreMoments
import QS.Lib.CertElimUniversal
import Mathlib.Tactic.FinCases

/-! Degree-ten representatives for products of a padded local monomial and
a coordinate. The weight-two eta coordinate uses two units of padding. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.BranchRank
noncomputable section

def Centre.index : Centre → Fin 5 | .u => 1 | .v => 2 | .q => 0

def coordWeight (j : Fin 5) : ℕ := if j=3 then 2 else 1

def shortPad (b : Centre) (m : ℕ) (j : Fin 5) : Fin 5 → ℕ :=
  b.lift (10-localDegree m-coordWeight j) 0 (digit m 0) (digit m 1) (digit m 2)

def multipliedExp (b : Centre) (m : ℕ) (j k : Fin 5) := shortPad b m j k + if k=j then 1 else 0

def multipliedPad (b : Centre) (m : ℕ) (j : Fin 5) :=
  let e := multipliedExp b m j
  e 0 + 256*(e 1 + 256*(e 2 + 256*(e 3 + 256*e 4)))

def multipliedTest (b : Centre) (m : ℕ) (j : Fin 5) :=
  multipliedPad b m j < 256^5 && (Macaulay.columns [1,1,1,2,1] 10).contains (multipliedPad b m j) &&
  (List.finRange 5).all fun k => digit (multipliedPad b m j) k == multipliedExp b m j k

-- In each of three charts check five degree-ten representatives per local monomial.
set_option maxHeartbeats 600000 in
private theorem multiplied_tests (b : Centre) :
    (columns b.order).all (fun m => (List.finRange 5).all (multipliedTest b m)) = true := by cases b <;> decide +kernel

theorem multiplied_spec {b : Centre} {m : ℕ} (hm : m ∈ columns b.order) (j : Fin 5) :
    multipliedPad b m j ∈ Macaulay.columns [1,1,1,2,1] 10 ∧
    ∀ {A : Type} [CommMonoid A] (x : ℕ → A), mono x (multipliedPad b m j) =
      x j * ∏ k : Fin 5, x k ^ shortPad b m j k := by
  have h := List.all_eq_true.mp (List.all_eq_true.mp (multiplied_tests b) m hm) j (List.mem_finRange _)
  obtain ⟨⟨hb,hc⟩,hd⟩ := (show (_ ∧ _) ∧ _ from by simpa only [multipliedTest,Bool.and_eq_true] using h)
  refine ⟨List.contains_iff_mem.mp hc,?_⟩
  intro A _ x
  rw [mono_fin x (of_decide_eq_true hb : multipliedPad b m j < 256^5)]
  have hd' (k : Fin 5) : digit (multipliedPad b m j) k = multipliedExp b m j k :=
    beq_iff_eq.mp (List.all_eq_true.mp hd k (List.mem_finRange _))
  simp only [hd',multipliedExp,pow_add,Finset.prod_mul_distrib]
  rw [mul_comm (x j)]
  congr 1
  simp [ite_pow,apply_ite]

theorem multiply_in_chart {A : Type} [CommMonoid A] (x : ℕ → A) (b : Centre) (hx : x b.index = 1)
    {m : ℕ} (hm : m ∈ columns b.order) (j : Fin 5) :
    mono x (multipliedPad b m j) = x j * mono x (pad b m) := by
  rw [(multiplied_spec hm j).2,mono_pad x hm,Fin.prod_univ_five,Fin.prod_univ_five]
  cases b
  · change x 1 = 1 at hx
    simp [shortPad,padExp,Centre.lift,Matrix.cons_val,hx]
  · change x 2 = 1 at hx
    simp [shortPad,padExp,Centre.lift,Matrix.cons_val,hx]
  · change x 0 = 1 at hx
    simp [shortPad,padExp,Centre.lift,Matrix.cons_val,hx]

end
end QS.NineRowsGenericFibreProof
