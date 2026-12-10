module

public import QS.Defs.CertPlaceMeaning

@[expose] public section

namespace QS

open Cert.Place

/-- Kind 11 in blocks (`lean/statements/CertPlaceSound.md`, Statement 5; inventory,
Requirements 7).
If a check in blocks passes, the Laurent normalization of the sum of the blocks has weighted total degree exactly
the stated `N`, and its weight-`N` component is the stored form, including coincidences between blocks. -/
def CertWeightedBlocksSound : Prop :=
  ∀ c : WeightedBlocks, checkBlocks c = true →
    let n := c.weights.length
    let w : Fin n → ℤ := c.weights.get
    let f := normalForm c.inverses ((c.blocks.map fun b => b.1.ordinary n).sum)
    MvPolynomial.weightedTotalDegree' w f = (c.degree : WithBot ℤ) ∧
    MvPolynomial.weightedHomogeneousComponent w c.degree f = c.form.ordinary n

end QS
