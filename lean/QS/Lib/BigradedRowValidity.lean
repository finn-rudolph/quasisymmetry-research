module

public import QS.Lib.BigradedWordUnits
import Mathlib.Tactic.FinCases

public section
namespace QS.TStar.Grading.RowProgram

@[expose] def Valid : RowProgram → Prop
  | .zero _ _ => True
  | .table T V S => fits T V S
  | .add a b => a.Valid ∧ b.Valid ∧ a.degree 0 = b.degree 0 ∧ a.degree 1 = b.degree 1
  | .mul a b => a.Valid ∧ b.Valid
  | .diff _ a => a.Valid

private theorem basis_degree (j : Fin 6) (m : Fin 3) (hm : m=0 ∨ m=1) :
    (basis j).degree m = basisBound m j := by rcases hm with rfl | rfl <;> fin_cases j <;> rfl

private theorem basis_valid (j : Fin 6) : (basis j).Valid := by
  fin_cases j
  · exact fits_lower 0
  · exact fits_lower 1
  · exact fits_lower 2
  · exact fits_lower 3
  · exact fits_lower 1
  · exact fits_lower 2


private theorem upper_valid (b : Fin 4) (j : Fin 6) : (upperTerm b j).Valid :=
  ⟨fits_upper b j,basis_valid j⟩

private theorem upper_degree (b : Fin 4) (j : Fin 6) (m : Fin 3) (hm : m=0 ∨ m=1) :
    (upperTerm b j).degree m = seedBound m (Fin.natAdd 4 b) := by
  rcases hm with rfl | rfl <;> simp [upperTerm,degree,basis_degree]

private theorem fold_valid (b : Fin 4) (l : List (Fin 6)) :
    let e := (l.map (upperTerm b)).foldr RowProgram.add
      (.zero (seedBound 0 (Fin.natAdd 4 b)) (seedBound 1 (Fin.natAdd 4 b)))
    e.Valid ∧ e.degree 0 = seedBound 0 (Fin.natAdd 4 b) ∧ e.degree 1 = seedBound 1 (Fin.natAdd 4 b) := by
  induction l with
  | nil => exact ⟨trivial,rfl,rfl⟩
  | cons j l ih =>
    have h₀ := upper_degree b j 0 (Or.inl rfl)
    have h₁ := upper_degree b j 1 (Or.inr rfl)
    exact ⟨⟨upper_valid b j,ih.1,h₀.trans ih.2.1.symm,h₁.trans ih.2.2.symm⟩,h₀,h₁⟩

private theorem seed_valid_degree (b : Fin 8) :
    (seed b).Valid ∧ (seed b).degree 0 = seedBound 0 b ∧ (seed b).degree 1 = seedBound 1 b := by
  fin_cases b
  · exact ⟨fits_lower 0,rfl,rfl⟩
  · exact ⟨fits_lower 1,rfl,rfl⟩
  · exact ⟨fits_lower 2,rfl,rfl⟩
  · exact ⟨fits_lower 3,rfl,rfl⟩
  · exact fold_valid 0 (List.finRange 6)
  · exact fold_valid 1 (List.finRange 6)
  · exact fold_valid 2 (List.finRange 6)
  · exact fold_valid 3 (List.finRange 6)

theorem row_valid (i : Fin 24) : (row i).Valid := by
  unfold row
  generalize i.val%3 = n
  induction n with
  | zero => exact (seed_valid_degree _).1
  | succ n ih => rwa [Function.iterate_succ_apply']

theorem row_degree (i : Fin 24) :
    (row i).degree 0 = (nominalVelocity i : ℤ) ∧ (row i).degree 1 = (nominalVelocity i : ℤ)+unitExponent i+2 := by
  have iter (p : RowProgram) (m : ℤ) (d : Fin 3) (n : ℕ) :
      ((RowProgram.diff m)^[n] p).degree d = p.degree d + n := by
    induction n with
    | zero => simp
    | succ n ih => rw [Function.iterate_succ_apply']; simp [degree,ih]; omega
  rw [row,iter,iter,(seed_valid_degree _).2.1,(seed_valid_degree _).2.2]
  fin_cases i <;> decide

end QS.TStar.Grading.RowProgram
