module

public import QS.Defs.TStarSystem

@[expose] public section

namespace QS

open TStar

def TStar4 : Prop :=
  ∀ k : Constants ℂ, k.dl * k.hF ≠ 0 → ∀ i : Coord, D k (coord i) ∈ (J k).radical

end QS
