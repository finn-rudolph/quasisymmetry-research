module

public import QS.Defs.CertSeries

/-! Substitution of chart expressions into an explicit rational polynomial. Used for the
stored cleared rows of M155 in the frozen series expression language. -/

@[expose] public section

namespace QS.Cert.Place

noncomputable section

/-- Evaluate each term using the given images in base-256 digit order. The source
polynomial's denominator applies to every term. The caller supplies an image for every
letter of its alphabet. -/
def chartPolynomial (images : List Expr) (p : Poly) : Expr :=
  p.num.foldl (fun acc t =>
    let start := Expr.coeff ⟨[(t.1, 0)], p.den⟩
    let term := images.zipIdx.foldl (fun a ij =>
      let e := digit t.2 ij.2
      if e = 0 then a else Expr.mul a (Expr.pow ij.1 e)) start
    Expr.add acc term) (.coeff .zero)

end

end QS.Cert.Place
