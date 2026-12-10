module

public import QS.Defs.CertElim
public import QS.Defs.CertPlacePoly

/-! Inventory kind 13, M148 C4. A root-free, degree-preserving reduction of a
quadratic or cubic modulo a prime. -/

@[expose] public section

namespace QS.Cert

noncomputable section

/-- The prime and M169 numerator with positive constant denominator. -/
structure LowDegreeIrred where
  poly : Place.Poly
  prime : ℕ

/-- Ensure degree two or three, preserve its leading term, and test every residue. -/
def checkLowDegreeIrred (c : LowDegreeIrred) : Bool :=
  c.poly.valid 1 && ModArith.isPrimeTD c.prime &&
    match c.poly.num.getLast? with
    | none => false
    | some (lc,d) =>
      (d == 2 || d == 3) && ModArith.modZ c.prime lc != 0 &&
        (List.range c.prime).all fun a => ModArith.modZ c.prime (evalAt [a] c.poly.num) != 0

end
end QS.Cert
