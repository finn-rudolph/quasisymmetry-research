module

public import QS.Lib.CollisionJetArithmetic
public import QS.Data.CollisionAffineRows
public import QS.Data.CollisionSeriesCandidate
import Mathlib.Tactic.FinCases

/-! The affine system and the three certificate comparisons. Scalar letters are
z,t,c,d,t⁻¹,c⁻¹,d⁻¹,g,K,hF,ωG,ℓGG. -/

@[expose] public section
namespace QS.TStar.Grading
namespace JetExpr

def affineEntry (i : Fin 24) (imag : Bool) (j : Fin 7) : JetExpr :=
  .tab (if imag then affineRowsIm i j else affineRowsRe i j)

def candidateLayer (i : Fin 24) (imag : Bool) : JetExpr :=
  (affineEntry i imag 6).add (sum (List.ofFn fun j : Fin 6 =>
    (affineEntry i imag j.castSucc).mul (.tab (collisionSeriesCandidate j))))

def inverseDen : JetExpr := ((var 4).pow 2).mul ((var 5).mul (var 6))
def Uhalf : JetExpr := (((rat (1/24)).mul (var 7)).mul (((var 4).mul (var 5)).mul (var 6))).mul ((var 0).pow 3)
def centeredValue (i : Fin 24) : JetExpr := (candidateLayer i false).add (Uhalf.mul (candidateLayer i true))

def centeredShape (i : Fin 24) : JetExpr :=
  let c := rat (collisionC i)
  let z := var 0
  let g := var 7
  let K := var 8
  let term (n : ℕ) (a : JetExpr) := (z.pow n).mul a
  sum [
    term 5 ((c.mul K).mul inverseDen),
    term 6 (c.mul (((tab collision_d6).mul g).add ((tab collision_d66).mul (g.pow 2)))),
    term 7 ((((c.mul (tab collision_d7)).mul g).mul (var 9)).mul (var 10)),
    term 8 ((((tab (collision_d8 i)).mul g).mul K).add
      (((c.mul (tab collision_d8omega)).mul (g.pow 2)).mul (var 10))),
    term 9 (((tab (collision_d9 i)).mul (g.pow 2)).add ((tab (collision_d99 i)).mul (g.pow 3)))]

def axisImagShape (i : Fin 24) : JetExpr :=
  let c := rat (collisionC i)
  let z := var 0
  let t := var 1
  let W := (var 11).add ((var 10).pow 2)
  let a := ((rat 2).mul c).mul t
  (sum [(((z.pow 3).mul a).mul (((rat 2).mul (var 2)).sub ((rat 2).mul (var 3)))),
    (((z.pow 4).mul a).mul ((rat (-3)).mul W)),
    ((z.pow 5).mul (rat (collisionKappa i))).mul (var 8)]).mul inverseDen

/-- Axis values for the three components appearing in the frozen statement,
written in their radial degrees before setting z=1. -/
def axisCoordinate (j : Fin 3) : JetExpr :=
  let z := var 0
  let ti := var 4
  let ci := var 5
  let di := var 6
  let w := var 10
  let W := (var 11).add (w.pow 2)
  let x := fun n (s : ℚ) (v : JetExpr) => ((z.pow n).mul (rat s)).mul v
  let tiCD := ti.mul (ci.mul di)
  let a := (var 9).mul (w.mul tiCD)
  let b := (var 8).mul inverseDen
  let td := ti.mul (ci.add di)
  ![sum [x 0 2 ((var 2).add (var 3)),x 2 (1/2) (w.mul (ci.sub di)),
      x 3 (3/20) td,x 4 (1/10) a,x 5 (1/126) b],
    sum [x 0 (-2) (var 3),x 2 (-1/2) (w.mul ci),x 3 (-3/40) td,x 4 (-1/20) a,
      x 4 (-1/8) (W.mul tiCD),x 5 (-1/252) b],
    x 5 (-9/56) b] j

end JetExpr

end QS.TStar.Grading
