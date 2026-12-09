module

public import QS.Defs.Toy

@[expose] public section

namespace QS

/-- A statement without a register row. -/
def Unregistered : Prop := ∀ n : ℕ, Toy n → 1 ≤ n

end QS
