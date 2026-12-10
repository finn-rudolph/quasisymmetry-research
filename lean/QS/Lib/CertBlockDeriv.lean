module

public import QS.Lib.CertDeriv
import Mathlib.Tactic.Ring

/-! Additivity lets a derivative certificate be checked in blocks. The input is
the concatenation of the input lists. The output is their balanced polynomial sum. -/

public section

namespace QS.Cert

theorem checkDeriv_blocks_sound {A : Type} [CommRing A] (x : ℕ → A) (δ : Derivation ℤ A A)
    {B k : ℕ} {comps : List (ℕ × CPoly)} {ps qs : List CPoly}
    (checks : List.Forall₂ (fun p q => checkDeriv B k comps p q = true) ps qs)
    (hF : ∀ c ∈ comps, eval x c.2 = mono x (dropVar B c.1) * δ (x c.1))
    (hz : ∀ j, j ∉ comps.map Prod.fst → δ (x j) = 0) :
    eval x (sumAll qs) =
      mono x B * δ (eval x ps.flatten) - (k : A) * eval x ps.flatten * δ (mono x B) := by
  rw [eval_sumAll]
  induction checks with
  | nil => simp [eval_nil]
  | cons h _ ih =>
    rw [sumEval_cons, List.flatten_cons, eval_append, map_add, ih,
      checkDeriv_sound _ _ _ _ _ h x δ hF hz]
    ring

end QS.Cert
