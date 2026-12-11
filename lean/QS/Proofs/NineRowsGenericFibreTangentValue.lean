module

public import QS.Proofs.NineRowsGenericFibreAxialTangent

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place TStar TStar.Grading
noncomputable section

theorem tangent_letters_rep {A E : Type} [CommRing A] [Algebra ℚ A] {o : TableOps E} (r : o.Represents A)
    (X : ℕ → E) (x : ℕ → A) (hx : ∀ j, r.rel (X j) (x j)) (j : ℕ) :
    r.rel (tangentLetters o X j) (tangentLetters (ringOps A) x j) := by
  unfold tangentLetters
  split
  · exact r.rat 1
  split
  · exact r.rat 4
  split
  · exact r.mul (r.rat _) (hx _)
  · exact hx _

theorem tangent_factors_rep {A E : Type} [CommRing A] [Algebra ℚ A] {o : TableOps E} (r : o.Represents A)
    (X : ℕ → E) (x : ℕ → A) (hx : ∀ j, r.rel (X j) (x j)) (j : Fin 3) :
    r.rel (tangentFactors o X j) (tangentFactors (ringOps A) x j) := by
  have hp (i n : ℕ) : r.rel (tablePower o (X i) n) (tablePower (ringOps A) (x i) n) := by
    have h := tablePower_rep r (hx i) n
    let e : (ringOps A).Represents A := ⟨(·=·),fun _ => rfl,fun a b => congrArg₂ (·+·) a b,fun a b => congrArg₂ (·*·) a b⟩
    have hn : tablePower (ringOps A) (x i) n=x i^n := tablePower_rep e (show e.rel (x i) (x i) from rfl) n
    rwa [hn]
  fin_cases j <;>
    simp only [tangentFactors,Matrix.cons_val,Matrix.head_cons,Matrix.tail_cons,tableDiff,TableOps.sum,List.foldr_cons,List.foldr_nil] <;>
    repeat first | apply r.add | apply r.mul | apply r.rat | apply hp | apply hx

def tangentSum {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (i : Fin 9) :=
  ((tangentTerms i).map fun t => Cert.eval (tangentLetters (ringOps A) x) [t] *
    x 0^(stateTarget i-packedState t.2) * tangentFactors (ringOps A) x (tangentSlot t.2)).sum

theorem tangent_sum_zero {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (i : Fin 9) : tangentSum x i=0 := by
  let r := ordinaryRep x
  let X (j : ℕ) := some (varPoly j)
  have hx (j : ℕ) : r.rel (X j) (x j) := ordinaryRep_var x j
  have ht : r.rel (tangentProgram ordinaryOps X i) (tangentSum x i) := by
    apply balanced_read r
    intro t ht
    apply r.mul _ (tangent_factors_rep r X x hx _)
    apply r.mul _ (tablePower_rep r (hx 0) _)
    apply packedValue_rep r (tangent_letters_rep r X x hx) 21 [t]
    intro a ha; have h : a=t := by simpa using ha
    exact h ▸ (packed_bounds i t (List.mem_filter.mp ht).1).1
  exact (matchesPoly_sound x ht (tangent_checks i)).trans (Cert.Place.qeval_zero x)

end
end QS.NineRowsGenericFibreProof
