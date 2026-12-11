module

public import QS.Proofs.HierarchyCoefficientOrder

/-! A row is checked against the output of the triangular system in the
Laurent ring. Every referenced symbol must already be determined. -/

@[expose] public section
namespace QS.Hierarchy.Coefficients
open Laurent

def checkRow (n : ℕ) (steps : List Step) (w : Bool) (i j : ℕ) (r : Cert.CPoly) (den : ℕ) : Bool :=
  let result := do
    let m ← run n steps []
    let p ← calculate n m (residualStep w i j)
    return (add p (neg (row r den))).isEmpty && r.all (fun t => t.2 < 256^34)
  result == some true

theorem checked_row {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {s : ℝ} (hs : s ∈ I) (steps : List Step) (w : Bool) (i j : ℕ)
    (r : Cert.CPoly) (den : ℕ) (h : checkRow n steps w i j r den = true) :
    val A x s (.residual w i j) = jetValue r den (x s) := by
  obtain ⟨m,hm,h⟩ := Option.bind_eq_some_iff.mp (beq_iff_eq.mp h)
  obtain ⟨p,hp,h⟩ := Option.bind_eq_some_iff.mp h
  have h := Option.some.inj h
  obtain ⟨he,hb⟩ := Bool.and_eq_true_iff.mp h
  have empty : Represents [] A x I := fun _ _ eq => by cases eq
  have eq := calculate_spec d (run_spec d steps empty hm) hp hs
  have hv := congrArg (eval (x s 1) (x s 2) (x s)) (List.isEmpty_iff.mp he)
  rw [eval_add,eval_neg,eval_nil,← sub_eq_add_neg,sub_eq_zero] at hv
  exact eq.trans (hv.trans (eval_row (unitsAt d hs) r den hb))

end QS.Hierarchy.Coefficients
