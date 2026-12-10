module

public import QS.Defs.CertBranchRank
public import Mathlib.Algebra.MvPolynomial.Basic
public import Mathlib.RingTheory.Ideal.Quotient.Operations
public import Mathlib.RingTheory.Localization.FractionRing
public import Mathlib.LinearAlgebra.Dimension.Finrank

/-! The local algebra of M165's C5 after eliminating η. -/

@[expose] public section

namespace QS.Cert.BranchRank

noncomputable section

/-- The order-e neighbourhood of the origin in three-space over K. -/
abbrev JetRing (K : Type) [Field K] (e : ℕ) :=
  (MvPolynomial (Fin 3) K) ⧸ (Ideal.span (Set.range (MvPolynomial.X : Fin 3 → MvPolynomial (Fin 3) K))) ^ (e+1)

/-- The local ideal of the input generators, at parameter values x. -/
def jetIdeal {K : Type} [Field K] (x : ℕ → K) (e : ℕ) (fs : List Jet) : Ideal (JetRing K e) :=
  let localVars (j : ℕ) : MvPolynomial (Fin 3) K :=
    if h : j < 3 then MvPolynomial.X ⟨j,h⟩ else 0
  Ideal.span ((fun f : Jet => Ideal.Quotient.mk _ <|
    MvPolynomial.C ((f.den : K)⁻¹) *
    (f.terms.map fun (m,p) => MvPolynomial.C (eval x p) * mono localVars m).sum) '' {f | f ∈ fs})

/-- The generic parameter point. Unused slots are zero. -/
def genericPoint (n : ℕ) (j : ℕ) : FractionRing (MvPolynomial (Fin n) ℚ) :=
  if h : j < n then algebraMap (MvPolynomial (Fin n) ℚ) _ (MvPolynomial.X (⟨j,h⟩ : Fin n)) else 0

end
end QS.Cert.BranchRank
