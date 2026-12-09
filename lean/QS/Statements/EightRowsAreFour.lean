module

public import QS.Defs.TStarRows8

@[expose] public section

namespace QS

open TStar

/-- M163, `swarm/M163/lane/result.md` §1, Theorem A, consequences 1–2 in the frozen chart.
The eight rows generate the same ordinary ideal as R₀,…,R₃, DR₁, DR₂.
Every one of the eight belongs to the four-row differential ideal J. -/
def EightRowsAreFour : Prop :=
  ∀ k : Constants ℂ,
    Ideal.span (Set.range (row8 k)) = Ideal.span (Set.range (theoremAGenerators k)) ∧
      ∀ j : Fin 8, row8 k j ∈ J k

end QS
