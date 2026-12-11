module

public import QS.Lib.ThreefoldFibreAxisTruncation
public import QS.Lib.ThreefoldFibreAxisTrim
import Mathlib.Tactic.FinCases

/-! Expand the two frozen seed rows at an axis, using q=a/polar and
x=1/polar. These are jets in the two small quantities, so a vanishing
quadratic coefficient causes no loss of multiplicity. -/

@[expose] public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading Cert Cert.Place
noncomputable section

inductive AxisExpansion where
  | quadratic | cubic | exceptional
  deriving DecidableEq

abbrev AxisExpansion.order : AxisExpansion → ℕ
  | .quadratic | .exceptional => 3 | .cubic => 4

/-- Form the normalized row using an evaluator for the frozen homogeneous
tables. Position, inverse and profile letters occupy slots 9 through 32. -/
def axisRowRun {A : Type*} (o : TableOps A)
    (run : (Fin 24 → A) → A → ℤ → ℤ → TermTable → A)
    (side : Bool) (mode : AxisExpansion) (w : ℕ → A) : A :=
  let plus := o.add
  let mul := o.mul
  let neg := fun x => mul (o.rat (-1)) x
  let sub := fun x y => plus x (neg y)
  let ε := w 0
  let Q := mul ε (w 1)
  let x := mul (if mode = .exceptional then ε else mul ε ε) (w 2)
  let y := w (if side then 10 else 11)
  let U := if mode = .exceptional then o.rat 1 else w 3
  let R₂ := if mode = .exceptional then o.rat 0 else w 4
  let Rv := if mode = .exceptional then y else w 5
  let N := plus (mul U Q) (mul (w 6) x)
  let R := plus (plus (mul R₂ (mul Q Q)) (mul Rv x)) (plus (mul (w 7) (mul Q x)) (mul (w 8) (mul x x)))
  let env (e : A) (i : Fin 24) :=
    if i=3 then Q else if i=4 then (if side then o.rat 1 else N)
    else if i=5 then (if side then N else o.rat 1) else if i=6 then e else w (9+i.val)
  let field := run (env (o.rat 0)) x 2 2 (if side then Data.D_v else Data.D_u)
  let E := if side then sub (plus field (mul N N)) R else sub R (plus field (mul N N))
  let r₀ := run (env E) x 4 8 Data.R0_Xi
  if mode = .cubic then
    plus (mul (w 9) (run (env E) x 5 8 Data.R1_W12)) (mul (o.rat (if side then 3 else 9)) r₀)
  else r₀

def axisTable {A : Type*} (o : TableOps A) (v : Fin 24 → A) (h : A) (V S : ℤ) (T : TermTable) :=
  RowProgram.tableValue o v (o.rat 1) h V S T

def axisRingTable {A : Type*} [CommRing A] [Algebra ℚ A] (v : Fin 24 → A) (h : A) (V S : ℤ) (T : TermTable) :=
  RowProgram.ringTable v 1 h V S T

@[expose] def axisCheckedTable {A : Type*} (o : TableOps A) (side : Bool) (mode : AxisExpansion)
    (v : Fin 24 → A) (h : A) (V S : ℤ) (T : TermTable) :=
  if mode = .cubic then axisTable o v h V S (retainedTable side 2 4 V T) else axisTable o v h V S T

abbrev axisSymbolic (side : Bool) (mode : AxisExpansion) :=
  let o := axisJetOps mode.order
  axisRowRun o (axisCheckedTable o side mode) side mode cpVar

abbrev axisValue {A : Type*} [CommRing A] [Algebra ℚ A] (side : Bool) (mode : AxisExpansion) (w : ℕ → A) :=
  axisRowRun (ringOps A) axisRingTable side mode w

/-- Coefficients obtained by normalizing the two M148 weight-one forms
before taking residues. The powers of the polar velocity have cancelled. -/
def axisExpected {A : Type*} (o : TableOps A) (side : Bool) (mode : AxisExpansion) (w : ℕ → A) : A :=
  let add := o.add
  let m := o.mul
  let n (i : ℤ) (x : A) := m (o.rat i) x
  let sq x := m x x
  let cube x := m (sq x) x
  let ε := w 0
  let q := w 1
  let v := w 2
  let u := m (w 3) q
  let r := add (m (w 4) (sq q)) (m (w 5) v)
  let t := w 9
  let c := w 10
  let d := w 11
  let y := if side then c else d
  let p := m (m (sq t) c) d
  match mode with
  | .quadratic =>
    m (m (sq ε) (m (sq t) (m c d)))
      (o.sum [n (-16) r,n 18 (sq q),n 24 (m q u),n 16 (sq u),n 16 (m y v)])
  | .cubic =>
    let b := if side then [112,-45,144,-434,-424,-144,-440,-400] else [176,45,48,-630,-536,-48,-1160,-816]
    let inputs := [m r q,cube q,m r u,m (sq q) u,m q (sq u),cube u,m q (m y v),m u (m y v)]
    m (m (cube ε) p) (o.sum (List.zipWith n b inputs))
  | .exceptional => m (m (sq ε) (m (sq t) (m c d))) (n 58 (sq q))

def axisCheck (side : Bool) (mode : AxisExpansion) : Bool :=
  let o := axisJetOps mode.order
  let err := o.add (axisSymbolic side mode) (o.mul (o.rat (-1)) (axisExpected o side mode cpVar))
  match err with
  | none => false
  | some poly => poly.num.all fun term =>
    (mode == .exceptional && 2 ≤ term.2%256 && 1 ≤ digit term.2 2)

end
end QS.ThreefoldFibreProof
