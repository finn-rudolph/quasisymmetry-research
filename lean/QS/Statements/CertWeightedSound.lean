module

public import QS.Defs.CertPlaceMeaning

@[expose] public section

namespace QS

open Cert.Place TStar

/-- M152 static charts, clause S and `expect`. The checked weight is attained, the stored
form is its whole component, and evaluation at a place gives the leading residue. The
24-letter specialization computes TStarGradings' frozen weighted leading form. -/
def CertWeightedSound : Prop :=
  (∀ c : Weighted, checkWeighted c = true →
    let n := c.weights.length
    let w : Fin n → ℤ := c.weights.get
    let f := normalForm c.inverses (c.source.ordinary n)
    MvPolynomial.weightedTotalDegree' w f = (c.degree : WithBot ℤ) ∧
    MvPolynomial.weightedHomogeneousComponent w c.degree f = c.form.ordinary n ∧
    ∀ (F : Type) [Field F] [Algebra ℂ F] (ν : AddValuation F (WithTop ℤ)), IsPlace ν →
    ∀ z : F, ν z = 1 → ∀ y b : ℕ → F,
      (∀ ij ∈ c.inverses, y ij.1 * y ij.2 = 1) →
      (∀ i : Fin n, ((-w i : ℤ) : WithTop ℤ) ≤ ν (y i)) →
      (∀ i : Fin n, 0 < ν (z ^ (w i) * y i - b i)) →
      0 ≤ ν (z ^ c.degree * c.source.value y) ∧
      0 < ν (z ^ c.degree * c.source.value y - c.form.value b)) ∧
  (∀ (ws : List ℤ) (p : Cert.Place.Poly) (d : ℤ) (q : Cert.Place.Poly), chartWeights ws p d q = true →
    Grading.weightedLeadingForm (fun i => ws[i.val]?.getD 0) (p.ordinary 24) = q.ordinary 24)

end QS
