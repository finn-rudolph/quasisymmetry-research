module

public import QS.Lib.ChartExpressions
public import QS.Statements.ChartIdentities

/-! The three linear pivot identities for the last three chart velocities. The valuation
letters are precisely the frozen jet alphabet, except that slots 3 and 4 are computed as
inverses. The temporary argument `q₂` allows extraction of the coefficient of `Q''` in
the third identity by a finite difference. -/

@[expose] public section

namespace QS.ChartField

open ChartCalc TStar

noncomputable section

def bias : ℕ := 256^1 + 256^2 + 256^20 + 256^21

def sub (p q : Expr) : Expr := p.add q.neg

def rawLetters (q₂ : Expr) : ℕ → Expr
  | 3 => .invVar 1
  | 4 => .invVar 2
  | 24 => q₂
  | j => .var j

def delta : Expr := sub ((Expr.var 1).mul (.var 6)) ((Expr.var 2).mul (.var 5))

def constants : Constants Expr :=
  ⟨delta, .var 7, .var 8, .var 9, .var 10, .var 11, .var 12, .var 13, .var 14,
    .var 15, .var 16, .var 17, .var 18, .var 19⟩

def normalized (z : Expr) (barred : Bool) : Expr := z.mul (.invVar (if barred then 21 else 20))

def coordExpr (q₂ : Expr) : Coord → Expr
  | .t => (Expr.invVar 1).mul (.invVar 2)
  | .c => ((Expr.var 20).mul (.var 2)).mul (.invVar 1)
  | .d => ((Expr.var 21).mul (.var 1)).mul (.invVar 2)
  | .a => (Expr.var 5).mul (.invVar 1)
  | .u => normalized (.var 22) false
  | .v => normalized (.var 23) true
  | .eta => (Expr.rat (1/2)).mul (sub (normalized q₂ false) (normalized (.var 25) true))

def symbolsExpr (q₂ : Expr) : Fin 24 → Expr :=
  let p := coordExpr q₂
  symbols (p .t) (p .c) (p .d) (p .a) (p .u) (p .v) (p .eta)
    ((Expr.var 1).mul (.var 2)) (((Expr.invVar 20).mul (.invVar 2)).mul (.var 1))
    (((Expr.invVar 21).mul (.invVar 1)).mul (.var 2)) id constants

def component (q₂ : Expr) (i : Coord) : Expr := Expr.chart (symbolsExpr q₂) (fieldTable i)

def rawC3 : Expr := Expr.raw (rawLetters (.var 24)) 28 JetRows.C3 JetRows.C3_den

def rawW11 (q₂ : Expr) : Expr := Expr.raw (rawLetters q₂) 28 JetRows.W11 JetRows.W11_den

def velocity (barred : Bool) : Expr :=
  let r := if barred then 25 else 24
  let u := coordExpr (.var 24) (if barred then .v else .u)
  sub (normalized (.var r) barred) (u.pow 2)

def cPivot : Expr :=
  ((((Expr.rat 16).mul (.var 1)).mul (.var 2)).mul (.var 20)).mul (.var 21)

def velocityResidual (barred : Bool) : Expr :=
  sub (velocity barred) (component (.var 24) (if barred then .v else .u))

def etaVelocity (q₂ : Expr) : Expr :=
  let du := sub (normalized (.var 26) false) ((normalized q₂ false).mul (coordExpr q₂ .u))
  let dv := sub (normalized (.var 27) true) ((normalized (.var 25) true).mul (coordExpr q₂ .v))
  (Expr.rat (1/2)).mul (sub du dv)

def wPivot : Expr := (((Expr.rat 32).mul (.var 0)).mul (.var 20)).mul (.var 21)

def etaError (q₂ : Expr) : Expr :=
  sub (rawW11 q₂) (wPivot.mul (sub (etaVelocity q₂) (component q₂ .eta)))

def cSlope : Expr := (((Expr.rat 8).mul (.var 1)).mul (.var 2)).mul (.var 21)

/-- With independent barred symbols, both quadratic-jet residuals equal C3 divided by the same unit. -/
theorem check_velocity (barred : Bool) :
    (sub (cPivot.mul (velocityResidual barred)) rawC3).zeroCheck bias = true := by
  cases barred <;> decide +kernel

/-- The remaining part of W11 is a multiple of C3. Its multiplier is obtained by differencing
at the independent unbarred second jet 1 and 0, and clearing the coefficient of that jet in C3. -/
theorem check_eta :
    (sub (cSlope.mul (etaError (.var 24)))
      ((sub (etaError (.rat 1)) (etaError (.rat 0))).mul rawC3)).zeroCheck bias = true := by
  decide +kernel

end
end QS.ChartField
