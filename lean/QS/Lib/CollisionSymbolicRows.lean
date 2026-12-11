module

public import QS.Lib.BigradedTruncatedProgram
public import QS.Lib.CollisionJetShapes

/-! Symbolic first-order substitution in the source rows. Projection onto the
linear h-coordinate leaves the six correction variables free. -/

@[expose] public section
namespace QS.TStar.Grading
open Cert Cert.Place

def TableOps.quadratic {E : Type*} (o : TableOps E) (s₀ s₁ : E) : TableOps (E × E) where
  rat c := (o.rat c,o.rat 0)
  add x y := (o.add x.1 y.1,o.add x.2 y.2)
  mul x y :=
    let b := o.mul x.2 y.2
    (o.add (o.mul x.1 y.1) (o.mul s₀ b),
     o.add (o.add (o.mul x.1 y.2) (o.mul x.2 y.1)) (o.mul s₁ b))

abbrev Sym := Option BoundaryPoly

noncomputable def quickOps : TableOps Sym where
  rat := (laurentOps collisionPairs).rat
  add := (laurentOps collisionPairs).add
  mul p q := do
    let a ← p
    if a.num.isEmpty then return .zero
    let b ← q
    if b.num.isEmpty then return .zero
    a.mul collisionPairs b

@[expose] noncomputable def symbolicRoot : Sym :=
  let o := quickOps
  o.product [o.rat (1/12),varPoly 4,varPoly 5,varPoly 6,varPoly 7,varPoly 0,varPoly 0,varPoly 0]

@[expose] noncomputable def symbolicOps : TableOps ((Sym × Sym) × (Sym × Sym)) :=
  quickOps.jet.quadratic (quickOps.rat 0,some (varPoly 24)) (symbolicRoot,some (varPoly 25))

noncomputable def symbolicScalar (f : Sym) : (Sym × Sym) × (Sym × Sym) :=
  ((f,quickOps.rat 0),(quickOps.rat 0,quickOps.rat 0))

noncomputable def symbolicRawLetters : Fin 24 → (Sym × Sym) × (Sym × Sym) :=
  let o := quickOps
  let one := o.rat 1
  let zero := o.rat 0
  let X (n : ℕ) : Sym := some (varPoly n)
  let omF := o.add (o.rat 4) (X 7)
  let lFG := o.mul (o.rat (1/2)) (o.add (X 8) (o.mul (o.rat (-1)) (o.mul omF (X 10))))
  let k : Constants Sym := ⟨one,X 9,X 12,X 13,X 14,omF,X 10,X 15,lFG,X 11,X 16,X 17,X 18,X 19⟩
  symbols (symbolicScalar (X 1)) (symbolicScalar (X 2)) (symbolicScalar (X 3)) (symbolicScalar one)
    ((zero,zero),(one,zero)) ((symbolicRoot,X 20),(o.rat (-1),X 21))
    ((o.mul (o.rat (-1/2)) symbolicRoot,X 22),(one,X 23))
    (symbolicScalar (X 4)) (symbolicScalar (X 5)) (symbolicScalar (X 6)) symbolicScalar k

noncomputable def symbolicFirst (i : Fin 24) (im : Bool) : Sym :=
  let o := quickOps
  let num := (RowProgram.row i).trimEvaluate symbolicOps symbolicRawLetters (symbolicScalar (some (varPoly 0)))
    ((o.rat 0,o.rat 1),(o.rat 0,o.rat 0))
  let nt : List Sym := if unitExponent i < 0 then List.replicate (unitExponent i).natAbs (some (varPoly 1))
    else List.replicate (unitExponent i).natAbs (some (varPoly 4))
  o.mul (o.product ((some (varPoly 5)) :: some (varPoly 6) :: nt)) (if im then num.2.2 else num.1.2)

noncomputable def symbolExpectation (i : Fin 24) (im : Bool) : Sym :=
  let o := quickOps
  let d := if im then affineRowsIm i else affineRowsRe i
  o.add (some (d 6)) (o.sum (List.ofFn fun j : Fin 6 => o.mul (some (d j.castSucc)) (some (varPoly (20+j.val)))))

noncomputable def rawBandCheck (i : Fin 24) (im : Bool) : Bool :=
  samePoly (symbolicFirst i im) (symbolExpectation i im)

end QS.TStar.Grading
