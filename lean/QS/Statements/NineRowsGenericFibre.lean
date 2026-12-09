module

public import QS.Defs.TStarGradings

@[expose] public section

namespace QS

open TStar TStar.Grading

/-- Graph fa81b4a3, M165 n0.tex Theorem 1 (C1–C8), M160 §1. At the generic position h
belongs to the radical of the nine covered homogenized rows. In the chart the nine rows
give a nonzero position equation, and they belong to the frozen differential ideal. -/
def NineRowsGenericFibre : Prop :=
  ∀ k : Constants ℂ, k.dl * k.hF ≠ 0 →
    (MvPolynomial.X 4 : Covered) ∈ (Ideal.span (Set.range (coveredRow k))).radical ∧
    (∃ p : ChartRing, p ∈ positions ∧ p ≠ 0 ∧ p ∈ nineRowIdeal k) ∧
    nineRowIdeal k ≤ J k

end QS
