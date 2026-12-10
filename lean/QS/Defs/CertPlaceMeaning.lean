module

public import QS.Defs.CertSeries
public import QS.Defs.CertWeighted
public import QS.Defs.Places
public import QS.Defs.TStarGradings
public import Mathlib.RingTheory.LaurentSeries

/-! Interpret the input and output data directly in Laurent series, valued fields and
polynomials. None of these interpretations runs the check. -/

@[expose] public section

namespace QS.Cert.Place

noncomputable section

def Window.coefficient {K : Type*} [Field K] (x : ℕ → K) (w : Window) (i : ℤ) : K :=
  (w.terms.map fun (j,p) => if i = j then p.value x else 0).sum

def Window.specialize {K : Type*} [Field K] (x : ℕ → K) (z : K) (w : Window) : K :=
  (w.terms.map fun (j,p) => p.value x * z ^ j).sum

def HasCoefficients (x : ℕ → ℂ) (w : Window) (f : LaurentSeries ℂ) : Prop :=
  ∀ i : ℤ, (∀ bound ∈ w.cut, i < bound) → f.coeff i = w.coefficient x i

def curveValue (x : ℕ → ℂ) (args : ℕ → LaurentSeries ℂ) (v : LaurentSeries ℂ)
    (e : Expr) : LaurentSeries ℂ :=
  e.value (fun j => HahnSeries.C (x j)) args (HahnSeries.single 1 1)
    (fun f => v * LaurentSeries.derivative ℂ f)

/-- The ordinary polynomial over the rationals encoded by p on n declared letters. -/
def Poly.ordinary (n : ℕ) (p : Poly) : MvPolynomial (Fin n) ℚ :=
  MvPolynomial.C (1 / (p.den : ℚ)) *
    eval (fun j => if h : j < n then MvPolynomial.X (⟨j,h⟩ : Fin n) else 0) p.num

/-- Mathematical Laurent normalization in an arbitrary chart alphabet. Both slots of a
pair subtract the opposing exponent in ℕ, keeping the positive part on each side. -/
def normalForm {n : ℕ} (pairs : Pairs) (p : MvPolynomial (Fin n) ℚ) : MvPolynomial (Fin n) ℚ :=
  let opposite := pairs ++ pairs.map Prod.swap
  ∑ a ∈ p.support, MvPolynomial.monomial (Finsupp.equivFunOnFinite.symm fun i : Fin n =>
    match opposite.lookup i.val with
    | some j => if h : j < n then a i - a ⟨j,h⟩ else a i
    | none => a i) (p.coeff a)

end

end QS.Cert.Place
