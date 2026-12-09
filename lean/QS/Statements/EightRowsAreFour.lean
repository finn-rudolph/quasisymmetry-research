module

public import QS.Defs.TStarRows8

@[expose] public section

namespace QS

open TStar

/-- M163, `swarm/M163/lane/result.md` §1, Theorem A, consequence 1, and consequence 2 for every D-stable ideal
(with the frozen `J_le_iff_rows`).
The eight rows generate the same ordinary ideal as R₀,…,R₃, DR₁, DR₂.
Every one of the eight belongs to the four-row differential ideal J.
Graph: [9229f3d5] (M149 Theorem 1, the same identities; `swarm/M163/REVIEW.md` verdict 1). -/
def EightRowsAreFour : Prop :=
  ∀ k : Constants ℂ,
    Ideal.span (Set.range (row8 k)) = Ideal.span (Set.range (theoremAGenerators k)) ∧
      ∀ j : Fin 8, row8 k j ∈ J k

end QS
