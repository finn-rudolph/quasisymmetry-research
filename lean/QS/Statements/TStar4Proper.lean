module

public import QS.Defs.TStarSystem

@[expose] public section

namespace QS

open TStar

/-- Proper-ideal witness for (T*_4), `swarm/X91/BRIEF.md`.
Some allowed constants give a proper ideal even after all derivatives have been included. -/
def TStar4Proper : Prop :=
  ∃ k : Constants ℂ, k.dl * k.hF ≠ 0 ∧ J k ≠ ⊤

end QS
