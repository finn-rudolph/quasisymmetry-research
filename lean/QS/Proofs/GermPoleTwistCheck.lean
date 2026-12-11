module

public import QS.Proofs.GermPoleEuler
import Mathlib.Tactic.FinCases

@[expose] public section
namespace QS.GermPole
open ChartCalc GermCell
noncomputable section

def twistError (ch : Chart) (b : Bool) (j : ℕ) :=
  sub (nextTwist ch b (twist ch b j)) (twist ch b (j+1))

set_option maxRecDepth 16384 in
-- Differentiate the sparse fourth jets and compare all thirty recurrence identities.
set_option maxHeartbeats 12000000 in
theorem twist_check (ch : Chart) (b : Bool) (j : Fin 5) :
    (twistError ch b j).zeroCheck 0 = true := by
  cases ch <;> cases b <;> fin_cases j <;> decide +kernel

theorem nextTwist_value {F : Type*} [Field F] [CharZero F] (s : State F) (hs : s.Solves)
    (ch : Chart) (b : Bool) (j : Fin 5) :
    (twist ch b (j+1)).value (s.jets ch) =
      s.δ ((twist ch b j).value (s.jets ch)) +
      (if b then s.sig else -s.sig) * (twist ch b j).value (s.jets ch) := by
  have he := Expr.value_zero_of_check (s.jets ch) (by simp [Cert.mono_zero]) _ (twist_check ch b j)
  have hsig := (s.base_values hs ch).2.2.2
  cases b <;>
    simp only [twistError, sub, nextTwist, Bool.false_eq_true, ite_true, ite_false, Expr.value, hsig,
      Expr.diff_value s.δ _ _ (rate_value s hs ch), add_neg_eq_zero] at he ⊢ <;>
    linear_combination -he

end
end QS.GermPole
