module

public import Mathlib.Data.Nat.Basic

/-! Toy definitions for the self-test of check.sh. A comment with sorry, axiom and #exit in it. -/

@[expose] public section

namespace QS

/-- A toy predicate. Source: check_tests. Plain reading: n is at least 2. -/
def Toy (n : ℕ) : Prop := 2 ≤ n

end QS
