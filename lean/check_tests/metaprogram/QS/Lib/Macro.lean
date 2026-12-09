module

public import Mathlib.Data.Nat.Basic

public section

namespace QS

macro "toy_one" : term => `(1)

theorem one_eq : (toy_one : ℕ) = 1 := rfl

end QS
