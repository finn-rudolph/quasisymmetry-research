module

public import QS.Defs.IsodynamicReference

@[expose] public section

namespace QS

def IsodynamicJoinInputs_witness : Prop :=
  ∀ m : ℝ, m = 0 ∨ m = 1 → ∃ d : IsoJoin, d.Vacuum m ∧ d.Center 0

end QS
