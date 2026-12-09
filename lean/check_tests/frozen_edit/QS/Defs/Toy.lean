module

public import Mathlib.Data.Nat.Basic

/-! Toy definitions for the self-test of check.sh. A comment with sorry, axiom and #exit in it. -/

@[expose] public section

namespace QS

/-- A toy predicate, edited after its freeze. -/
def Toy (n : ℕ) : Prop := 2 ≤ n + 0

end QS
