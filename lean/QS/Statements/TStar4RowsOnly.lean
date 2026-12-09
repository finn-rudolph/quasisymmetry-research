module

public import QS.Defs.TStarSystem

@[expose] public section

namespace QS

open TStar

/-- Four-row witness for (T*_4), `swarm/X91/BRIEF.md`. At some allowed constants a
complex point of the chart annihilates all four rows and has a nonzero field component. -/
def TStar4RowsOnly : Prop :=
  ∃ k : Constants ℂ, k.dl * k.hF ≠ 0 ∧ ∃ p : ChartRing →ₐ[ℂ] ℂ,
    (∀ j : Fin 4, p (row k j) = 0) ∧ ∃ i : Coord, p (D k (coord i)) ≠ 0

end QS
