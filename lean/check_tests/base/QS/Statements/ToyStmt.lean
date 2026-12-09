module

public import QS.Defs.Draft

@[expose] public section

namespace QS

/-- Toy statement. Source: check_tests. Plain reading: Toy2 n implies 2 ≤ n. -/
def ToyStmt : Prop := ∀ n : ℕ, Toy2 n → 2 ≤ n

end QS
