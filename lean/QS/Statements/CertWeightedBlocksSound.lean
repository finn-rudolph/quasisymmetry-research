module

public import QS.Defs.CertPlaceMeaning

@[expose] public section

namespace QS

open Cert.Place

/-- S5 Requirements 7 and kind 11. The sum of the block inputs has the claimed greatest
weight and leading component after cancellation, including coincidences between blocks. -/
def CertWeightedBlocksSound : Prop :=
  ∀ c : WeightedBlocks, checkBlocks c = true →
    let n := c.weights.length
    let w : Fin n → ℤ := c.weights.get
    let f := normalForm c.inverses ((c.blocks.map fun b => b.1.ordinary n).sum)
    MvPolynomial.weightedTotalDegree' w f = (c.degree : WithBot ℤ) ∧
    MvPolynomial.weightedHomogeneousComponent w c.degree f = c.form.ordinary n

end QS
