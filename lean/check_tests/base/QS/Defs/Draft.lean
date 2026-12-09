import QS.Defs.Toy

namespace QS

/-- A second toy predicate (state draft in the register). -/
def Toy2 (n : ℕ) : Prop := Toy n ∧ n ≠ 5   -- a line comment

end QS
