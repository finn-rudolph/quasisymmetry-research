module

public import QS.Defs.TStarSystem

@[expose] public section

namespace QS

open TStar

def TStar4RowsOnly : Prop :=
  ∃ k : Constants ℂ, k.dl * k.hF ≠ 0 ∧ ∃ p : ChartRing →ₐ[ℂ] ℂ,
    (∀ j : Fin 4, p (row k j) = 0) ∧ ∃ i : Coord, p (D k (coord i)) ≠ 0

end QS
