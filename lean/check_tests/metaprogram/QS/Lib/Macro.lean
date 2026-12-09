import Mathlib.Data.Nat.Basic

namespace QS

macro "toy_one" : term => `(1)

theorem one_eq : (toy_one : ℕ) = 1 := rfl

end QS
