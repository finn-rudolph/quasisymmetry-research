module

public import QS.Lib.PressureInputEqv

/-! Split large whole-table equivalences into separate kernel calls.
The split predicates need only cover the keys, including any keys
absent from the proposed answer. -/

@[expose] public section

namespace QS.Quartic.Tables

open QS.PressureInput

noncomputable section

def piece (p : ℕ × ℕ → Bool) : OTab → OTab → Bool
  | some (N,T), some (M,U) =>
    !(Nat.beq N 0) && (T ++ U).all fun e => !p e.1 || eqvKey N M T U e.1
  | _, _ => false

theorem join {p q : ℕ × ℕ → Bool} {t u : OTab}
    (hp : piece p t u = true) (hq : piece q t u = true) :
    piece (fun k => p k || q k) t u = true := by
  rcases t with _ | ⟨N,T⟩ <;> rcases u with _ | ⟨M,U⟩ <;> try contradiction
  simp only [piece, Bool.and_eq_true, List.all_eq_true] at hp hq ⊢
  refine ⟨hp.1, fun e he => ?_⟩
  have := hp.2 e he
  have := hq.2 e he
  grind

theorem cover {p : ℕ × ℕ → Bool} {t u : OTab}
    (hp : piece p t u = true) (hc : ∀ k, p k = true) : eqvO t u = true := by
  rcases t with _ | ⟨N,T⟩ <;> rcases u with _ | ⟨M,U⟩ <;> try contradiction
  simpa only [piece, hc, Bool.not_true, Bool.false_or, eqvO] using hp

end

end QS.Quartic.Tables
