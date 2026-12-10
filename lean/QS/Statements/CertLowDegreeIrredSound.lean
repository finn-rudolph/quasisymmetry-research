module

public import QS.Defs.CertLowDegreeIrred
public import Mathlib.Algebra.Polynomial.FieldDivision

@[expose] public section

namespace QS

open Cert

/-- Inventory kind 13, M148 Prop. 3, fam_bc.sing C4 (graph 5d4db2d5). The checked quadratic or
cubic is irreducible as a polynomial over the rationals. -/
def CertLowDegreeIrredSound : Prop :=
  ∀ c : LowDegreeIrred, checkLowDegreeIrred c = true →
    Irreducible (Polynomial.C (1 / (c.poly.den : ℚ)) *
      eval (fun _ => (Polynomial.X : Polynomial ℚ)) c.poly.num)

end QS
