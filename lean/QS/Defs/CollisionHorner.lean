module

public import QS.Defs.CertPlacePoly

/-! Sparse Horner polynomials over the 24 frozen letters and the two homogenizers. -/

@[expose] public section
namespace QS.TStar.Grading.CollisionHorner

inductive Expression where
  | const (c : ℤ)
  | times (j : Fin 26) (p : Expression)
  | hor (j : Fin 26) (p q : Expression)

structure Bands where
  top : Cert.Place.Poly
  lower : Cert.Place.Poly

structure Form where
  den : ℕ
  num : Expression
  bands : Bands

end QS.TStar.Grading.CollisionHorner
