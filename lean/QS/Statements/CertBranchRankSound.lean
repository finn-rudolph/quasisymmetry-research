module

public import QS.Defs.CertBranchJetAlgebra

@[expose] public section

namespace QS

open Cert.BranchRank

/-- Inventory kind 9, M165 n0.tex (branch-points lemma, C5; graph fa81b4a3). The ideal of the input
jets in the truncated local ring has the claimed generic rank. The generic quotient
dimension is a lower bound at every characteristic-zero specialization. -/
def CertBranchRankSound : Prop :=
  ∀ c : Certificate, check c = true →
    let n := c.point.length
    let L := FractionRing (MvPolynomial (Fin n) ℚ)
    let J := jetIdeal (genericPoint n) c.order c.generators
    let N := (c.order + 3).choose 3
    Module.finrank L J = c.rank ∧
    Module.finrank L (JetRing L c.order ⧸ J) + c.rank = N ∧
    ∀ (K : Type) [Field K] [CharZero K] (x : ℕ → K),
      N ≤ Module.finrank K (JetRing K c.order ⧸ jetIdeal x c.order c.generators) + c.rank

end QS
