module

public import QS.Lib.ChartExpressionDerivative
public import QS.Data.JetRowsW5
public import QS.Data.JetRowsL34

/-! In the constant-curvature section the velocity is (Dx/x) times the Euler derivative.
The letters are x, t, δ, i, the thirteen profiles, then the successive Euler jets of
one of the two quadrupoles. Both orientations use the same alphabet. -/

@[expose] public section
namespace QS.TStar.FixedCurvature.Pole
open ChartCalc
noncomputable section

inductive Row | c3 | w11 | w12 | w21 deriving DecidableEq

def table : Row → Cert.CPoly
  | .c3 => JetRows.C3 | .w11 => JetRows.W11 | .w12 => JetRows.W12 | .w21 => JetRows.W21

def denominator : Row → ℕ
  | .c3 => JetRows.C3_den | .w11 => JetRows.W11_den | .w12 => JetRows.W12_den | .w21 => JetRows.W21_den

def sub (a b : Expr) := a.add b.neg
def times (q : ℚ) (a : Expr) := (Expr.rat q).mul a
def X : Expr := .var 0
def T : Expr := .var 1
def dl : Expr := .var 2
def Y : Expr := .var 17
def c (left : Bool) := if left then Y else sub X Y
def d (left : Bool) := if left then sub X Y else Y
def a := sub X (times (1/2) (dl.mul T))
def sig (left : Bool) := (dl.mul T).add (times 2 (sub (c left) (d left)))
def dx (left : Bool) := sub (sub (.var 4) (a.pow 2)) (times 2 ((dl.mul T).mul (c left)))

def thetaLetter (i : ℕ) : Expr := if i=0 then X else if 17 ≤ i then .var (i+1) else .rat 0
def delta (left : Bool) (e : Expr) := ((dx left).mul (.invVar 0)).mul (e.diff thetaLetter)

/-- Bishop jets on the section K=1, with the two opposite connection terms. -/
def bishop (left bar : Bool) : ℕ → Expr
  | 0 => if bar then (Expr.invVar 1).mul (d left) else T.mul (c left)
  | j+1 =>
    let f := bishop left bar j
    let twist := (sig left).mul f
    if bar then (delta left f).add twist else sub (delta left f) twist

def letter (left : Bool) : ℕ → Expr
  | 0 => .var 3 | 1 => .rat 1 | 2 => .invVar 1 | 3 => .rat 1 | 4 => T | 5 => a
  | 6 => (a.mul (.invVar 1)).add dl
  | n+7 => if n < 13 then .var (n+4) else
    let j := n-13
    bishop left (j%2 != 0) (j/2)

def equation (left : Bool) (r : Row) : Expr := Expr.raw (letter left) 32 (table r) (denominator r)

end
end QS.TStar.FixedCurvature.Pole
