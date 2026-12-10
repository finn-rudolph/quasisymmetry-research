module

public import QS.Defs.CertPlaceMeaning

@[expose] public section

namespace QS

open Cert.Place

/-- M152, Lemma C1 and clause C; M155 clause T. A checked range gives all the indicated
coefficients of the actual Laurent expression, for every completion of the finite inputs.
A field check certifies vanishing below its stated exclusive precision. -/
def CertCurveCoeffSound : Prop :=
  ∀ (c : SeriesCert) (x : ℕ → ℂ) (args : ℕ → LaurentSeries ℂ) (v : LaurentSeries ℂ),
    (∀ i w, c.inputs[i]? = some w → HasCoefficients x w (args i)) →
    curveValue x args v c.speed = v →
    let f := curveValue x args v c.residual
    (checkSeries .curve c = true →
      (∀ i < c.first, f.coeff i = 0) ∧
      ∀ (j : ℕ) (p : Poly), c.expected[j]? = some p → f.coeff (c.first + j) = p.value x) ∧
    (∀ P, checkField .curve c P = true → ∀ i : ℤ, (∀ b ∈ P, i < b) → f.coeff i = 0)

end QS
