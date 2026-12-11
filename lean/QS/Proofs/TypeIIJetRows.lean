module

public import QS.Proofs.TypeIIJetAlgebra
import QS.Proofs.TypeIIJetChecks
import Mathlib.Tactic

public section
namespace QS.TStar.TypeIIJets
open ChartWords ChartCalc ChartCalc.QuadraticJet

/-- Only the six displayed field components and the vanishing first speed coefficient
enter the combination. The checker reads the component indices from the cofactor table. -/
theorem initial_coefficients {K : Type*} [Field K] [CharZero K] (x : ℕ → K)
    (hf : ∀ (i : Fin 6) (n : ℕ), (component i n).value x = 0) :
    (rowJet 5 row).c1.value x = -60 * x 12 ∧
    (x 12 = 0 → -(rowJet 5 row).c2.value x / 12 = 2*(x 4)^2-x 15) := by
  have L := Expr.value_zero_of_check x (B := 0) (by simp [Cert.mono_zero]) _ linear_check
  have Q := Expr.value_zero_of_check x (B := 0) (by simp [Cert.mono_zero]) _ quadratic_check
  constructor
  · simp only [linearIdentity,plus_value,times_value,Expr.value,
      show (component 1 1).value x = 0 from hf 1 1,show (component 2 1).value x = 0 from hf 2 1] at L
    push_cast at L
    linear_combination L
  intro hw
  have scope : TypeIIData.cofactors.all (fun t => decide (t.1 < 6 ∨ t.1 = 7)) := by decide +kernel
  have hz (t : ℕ × ℕ × List (ℤ × Option ℕ)) (ht : t ∈ TypeIIData.cofactors) :
      (times (multiplier t.2.2) (residual t.1 t.2.1)).value x = 0 := by
    have h := of_decide_eq_true (List.all_eq_true.mp scope _ ht)
    rw [times_value]
    apply mul_eq_zero_of_right
    rcases h with h | h
    · simpa [residual,show t.1 ≠ 7 by omega] using hf ⟨t.1,h⟩ t.2.1
    · simpa [residual,h,Expr.value] using hw
  simp only [quadraticIdentity,plus_value,times_value,Expr.value,Expr.sum_value,List.map_map,
    Function.comp_def] at Q
  have hz' := List.sum_eq_zero (l := TypeIIData.cofactors.map fun t =>
    (times (multiplier t.2.2) (residual t.1 t.2.1)).value x) (by
      intro y hy
      obtain ⟨t,ht,rfl⟩ := List.mem_map.mp hy
      exact hz t ht)
  simp only [times_value] at hz'
  simp only [hz',neg_zero,add_zero,target,plus_value,times_value,Expr.value] at Q
  rw [compact_eq x pieces_check] at Q
  push_cast at Q
  linear_combination -Q/12

end QS.TStar.TypeIIJets
