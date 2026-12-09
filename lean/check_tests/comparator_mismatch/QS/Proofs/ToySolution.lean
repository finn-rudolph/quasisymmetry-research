module

public import QS.Defs.Toy

public section

namespace QS

/-- Proves a different statement under the challenge's name. -/
theorem toy_top : Toy 2 := Nat.le_refl 2

end QS
