module

public import QS.Statements.ToyStmt

public section

namespace QS

/-- A named lemma left open: allowed in QS/Proofs/. -/
theorem toy_open : ∀ n : ℕ, n + 0 = n := sorry

theorem ToyStmt.proof : ToyStmt := by
  intro n h
  have _h0 := toy_open n
  exact h.1

end QS
