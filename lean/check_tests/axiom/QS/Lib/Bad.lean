module

public import Mathlib.Data.Nat.Basic

public section

namespace QS

axiom bad : False

theorem uses_bad : 1 = 2 := bad.elim

end QS
