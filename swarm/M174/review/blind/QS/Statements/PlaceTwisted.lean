module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

def PlaceTwisted : Prop :=
  ∀ k : Constants ℂ,
    (∀ j : ℕ, coord .c * jetR k j = twistC k j ∧ coord .d * jetS k j = twistD k j) ∧
    2 * coord .eta = jetR k 2 - jetS k 2

end QS
