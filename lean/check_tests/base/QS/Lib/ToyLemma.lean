module

public import Mathlib.Data.Nat.Basic

public section

namespace QS

theorem toy_lemma (n : ℕ) : n ≤ n + 1 := Nat.le_succ n

end QS
