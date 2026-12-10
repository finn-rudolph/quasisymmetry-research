module

public import QS.Defs.CertPlaceMeaning

@[expose] public section

namespace QS

open Cert.Place TStar

/-- Kind 11 (`lean/statements/CertPlaceSound.md`, Statement 4; `swarm/M152/lemma.md`, clause S;
M152/1 static charts and `expect`).
If a weighted check passes: the Laurent normalization of the source has weighted total degree exactly the stated
`N`, with weight-`N` component the stored form; at a place with uniformizer `z`, for values `y` on the inverse pairs
with `ν (y i) ≥ -w i` and `b i` congruent to `z ^ (w i) * y i`, `z ^ N P(y)` is integral and congruent to the form at
`b`. With X91's 24 letters and pairs the stored form is `TStarGradings`' weighted leading form. -/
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
