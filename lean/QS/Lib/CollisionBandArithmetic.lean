module

public import QS.Lib.CollisionSparseDifferential
import Mathlib.Data.Fin.VecNotation

@[expose] public section
namespace QS.TStar.Grading.CollisionHorner
open Cert Cert.Place

def Bands.coeffs (d : Bands) : CoeffPair := (some d.top,some d.lower)
def Bands.positive (d : Bands) : Bool := 0 < d.top.den && 0 < d.lower.den

noncomputable def coverage (f : Form) : Bool :=
  f.bands.positive && pairTest (f.run quickOps.jet (letters genericX genericZ genericH)) f.bands.coeffs

def coordAt (n : ℕ) : Option (Fin 24) :=
  [none,some 0,some 1,some 2,some 7,some 8,some 9,some 3,some 4,some 5,some 6][n]?.join

noncomputable def genericSlope (n : ℕ) : CoeffPair :=
  match coordAt n with
  | none => quickOps.jet.rat 0
  | some j => RowProgram.trimSlope quickOps.jet genericX genericZ genericH j

def Bands.partial (d : Bands) (j : ℕ) : Bands := ⟨partialBand d.top j,partialBand d.lower j⟩

noncomputable def sparseStep (m : ℤ) (d : Bands) : CoeffPair :=
  let o := quickOps.jet
  let deriv := o.sum ((List.range 11).map fun j => o.mul (d.partial j).coeffs (genericSlope j))
  let correction := o.mul (o.rat m) (o.add (genericX 3) (o.mul (o.rat (-2)) (o.mul genericH (genericX 1))))
  o.add deriv (o.mul correction d.coeffs)

noncomputable def stepTest (m : ℤ) (p q : Bands) : Bool := pairTest (sparseStep m p) q.coeffs

end QS.TStar.Grading.CollisionHorner
