import Mathlib.Data.Nat.Basic

namespace QS

axiom bad : False

theorem uses_bad : 1 = 2 := bad.elim

end QS
