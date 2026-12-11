module

public import QS.Lib.BoundaryChartPoints
public import QS.Data.VelocityFaceCertificate

public section
namespace QS.TStar.Grading

open MvPolynomial Cert Cert.Place

@[expose] noncomputable def modelOne (i : Fin 9) : BoundaryPoly := ⟨faceOneNum i, faceOneDen i⟩

@[expose] noncomputable def conicE (upper : Bool) : Option BoundaryPoly :=
  let o := ordinaryOps
  let s := o.add (cpVar 0) (cpVar 1)
  if upper then o.mul (cpVar 0) s else o.mul (o.mul (o.rat (-1)) (cpVar 1)) s

@[expose] noncomputable def conicValue (i : Fin 9) (upper : Bool) : Option BoundaryPoly :=
  let o := ordinaryOps
  o.nine (unitAlphabet o (o.rat 0) (cpVar 0) (cpVar 1) (conicE upper) (cpVar 3)) i

@[expose] noncomputable def zeroFaceValue : Option BoundaryPoly :=
  let o := ordinaryOps
  o.seed (unitAlphabet o (o.rat 0) (cpVar 0) (cpVar 1) (cpVar 2) (cpVar 3)) 0

@[expose] noncomputable def zeroFaceProduct : Option BoundaryPoly :=
  let o := ordinaryOps
  let u := cpVar 0
  let v := cpVar 1
  let e := cpVar 2
  let s := o.add u v
  o.mul (o.mul (o.rat 16) (o.add (o.mul u s) (o.mul (o.rat (-1)) e))) (o.add e (o.mul v s))

end QS.TStar.Grading
