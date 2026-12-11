module

public import QS.Proofs.PositionPoleResidue
public import QS.Lib.RationalExpressionDerivative
import Mathlib.Tactic

/-! Reduction of seven differential consequences modulo the quadratic in η. -/

@[expose] public section
namespace QS.TStar.PositionPole.Lines
open ChartCalc PositionPoleData

def minus (x y : Expr) := x.add y.neg
def halfOf (x : Expr) := (.rat (1/2) : Expr).mul x
def rv (i : ℕ) : Expr := if i < 4 then .var i else .rat 0
def fromForm (v : List Form) (i : ℕ) := formExpr rv (v[i]?.getD [])
def p (j : Fin 6) := formExpr rv (seed j)
def alpha (j : ℕ) := fromForm slopes j
def beta (j : ℕ) := fromForm intercepts j
def lin (j : ℕ) := ((alpha j).mul (.var 3)).add (beta j)

def K : Expr := (halfOf ((rv 1).add ((rv 0).mul (rv 2)))).add ((.rat 2 : Expr).mul ((rv 0).pow 2))

def vec : ℕ → Expr
  | 0 => (minus (.rat 1) ((rv 0).pow 2)).mul ((halfOf (rv 2)).add ((.rat 2 : Expr).mul (rv 0)))
  | 1 => (rv 1).neg.mul (((.rat 2 : Expr).add (rv 1)).add K)
  | 2 => minus ((.rat 2 : Expr).mul (rv 3)) (((rv 1).add K).mul (rv 2))
  | 3 => minus (halfOf (((.rat (-3) : Expr).mul (rv 1)).mul ((rv 2).add ((rv 0).mul (rv 1)))))
      (((rv 1).add ((.rat 2 : Expr).mul K)).mul (rv 3))
  | _ => .rat 0

def before (i : Fin 7) : Expr :=
  let plus := (p 4).add (p 5)
  ![minus (p 4) (p 5), plus, (p 3).diff vec, (lin 0).diff vec,
    plus.diff vec, ((p 3).diff vec).diff vec, ((lin 0).diff vec).diff vec] i

def after (i : Fin 7) : Expr :=
  ((fromForm division i).mul (p 3)).add (if i=0 then (rv 1).mul (lin 0) else lin i)

noncomputable def eqCheck (x y : Expr) : Bool := (minus x y).ratPolynomial && (minus x y).zeroCheck 0

-- Seven polynomial divisions use derivatives through order two.
set_option maxHeartbeats 4000000 in
theorem reduction_check (i : Fin 7) : eqCheck (before i) (after i) := by
  fin_cases i <;> decide +kernel

theorem quadratic_check : eqCheck (p 3)
    (((.rat (-16) : Expr).mul ((rv 3).pow 2)).add
      (((fromForm quadratic 1).mul (rv 3)).add (fromForm quadratic 2))) := by decide +kernel

end QS.TStar.PositionPole.Lines
