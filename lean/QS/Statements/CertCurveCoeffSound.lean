module

public import QS.Defs.CertPlaceMeaning

@[expose] public section

namespace QS

open Cert.Place

/-- Kind 10 at a curve place (`lean/statements/CertPlaceSound.md`, Statement 1; `swarm/M152/lemma.md`,
Lemma C1 and clause C; M152/1 Laurent charts; M155/1 §2, twisted jets as expressions).
If a series certificate passes in a curve chart, then for all complex values `x` of its letters and all Laurent
series realizing its input windows at `x`, with `D = v d/dp` and `v` the value of its expression for `D p`: the
residual's coefficients below the first order vanish and the next ones are the expected polynomials at `x`; a
passing field check at precision `P` gives zero coefficients below `P` (all of them if exact). -/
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
