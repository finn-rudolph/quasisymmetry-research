module

public import QS.Lib.ChartDifferentiation
public import QS.Statements.ChartIdentities

/-! Frame-charge substitution and the differential recursion for the normalized quadrupole jets.
The first 24 slots are precisely the TStar alphabet, followed by the nonzero frame scale K and i. -/

@[expose] public section

namespace QS.ChartRows

open ChartCalc TStar

noncomputable section

def bias : ℕ := 1 + 256 + 256^2 + 256^24

def chartLetter : ℕ → Expr
  | 7 => .invVar 0
  | 8 => .invVar 1
  | 9 => .invVar 2
  | 24 | 25 => .rat 0
  | i => .var i

def fieldExpr (i : Coord) : Expr := Expr.chart (fun l => .var l.val) (fieldTable i)

def invSlope (j : ℕ) (i : Coord) : Expr := ((Expr.var j).pow 2).neg.mul (fieldExpr i)

def flow : ℕ → Option Expr
  | 0 => some (fieldExpr .t)
  | 1 => some (fieldExpr .c)
  | 2 => some (fieldExpr .d)
  | 3 => some (fieldExpr .a)
  | 4 => some (fieldExpr .u)
  | 5 => some (fieldExpr .v)
  | 6 => some (fieldExpr .eta)
  | 7 => some (invSlope 7 .t)
  | 8 => some (invSlope 8 .c)
  | 9 => some (invSlope 9 .d)
  | _ => none

/-- At a solution of the chart ODE this expression evaluates to Q^(j)/Q, or to its barred analogue. -/
def jetExpr (barred : Bool) : ℕ → Expr
  | 0 => .rat 1
  | 1 => .var (if barred then 5 else 4)
  | n + 2 =>
    let prev := jetExpr barred (n + 1)
    let scaled := (Expr.var (if barred then 5 else 4)).mul prev
    match prev.differentiate flow (fun _ => none) with
    | none => scaled
    | some slope => slope.add scaled

def normalizedJet (barred : Bool) (n : ℕ) : Expr :=
  (jetExpr barred n).subst chartLetter (fun _ => .rat 0)

def q0 (barred : Bool) : Expr :=
  if barred then ((Expr.var 2).mul (.invVar 0)).mul ((Expr.invVar 24).pow 2)
  else ((Expr.var 1).mul (.var 0)).mul ((Expr.var 24).pow 2)

def rawLetter : ℕ → Expr
  | 0 => .var 25
  | 1 => .var 24
  | 2 => (Expr.invVar 0).mul (.invVar 24)
  | 3 => .invVar 24
  | 4 => (Expr.var 0).mul (.var 24)
  | 5 => (Expr.var 3).mul (.var 24)
  | 6 => (Expr.invVar 24).mul (((Expr.var 3).mul (.invVar 0)).add (.var 10))
  | n + 7 =>
    if n < 13 then .var (n + 11)
    else
      let j := n - 13
      let barred := j % 2 == 1
      (q0 barred).mul (normalizedJet barred (j / 2))

def chartRow (j : Fin 4) : Expr := Expr.chart (fun l => chartLetter l.val) (rowTable j)

def rawRow (p : Cert.CPoly) (d : ℕ) : Expr := Expr.raw rawLetter 34 p d

/-- Multiplying the four stored rows by their respective units yields the chart rows. Write W = i * … 
in the other direction, so i stays an independent symbol in the universal calculation. -/
def identity (j : Fin 4) : Expr :=
  let r := chartRow j
  let K := Expr.var 24
  let i := Expr.var 25
  let lhs := ![(K.pow 3).mul r, (i.mul K).mul r, (i.mul (.invVar 24)).mul r, (K.pow 4).mul r] j
  let rhs := ![(Expr.rat 6).mul (rawRow JetRows.H03 JetRows.H03_den),
    rawRow JetRows.W12 JetRows.W12_den, rawRow JetRows.W21 JetRows.W21_den, rawRow JetRows.H04 JetRows.H04_den] j
  lhs.add rhs.neg

end
end QS.ChartRows
