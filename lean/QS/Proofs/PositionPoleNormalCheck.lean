module

public import QS.Proofs.PositionPoleLineCheck
public import QS.Data.PositionPoleNormal
public import QS.Proofs.PositionPoleNormals
import Mathlib.Tactic

/-! Membership certificates in the square of the normal ideal, modulo the
defining equation for z. Each derivative row uses the preceding linear row. -/

@[expose] public section
namespace QS.TStar.PositionPole.Tangent
open PositionPoleNormalData ChartCalc Lines

def termExpr (y : ℕ → Expr) (ts : Terms) : Expr :=
  Expr.sum (ts.map fun (q,w) => (.rat q : Expr).mul
    (w.foldr (fun (j,n) t => ((y j).pow n).mul t) (.rat 1)))

def rawLetter : ℕ → Expr
  | 0 => .var 0 | 1 => .var 2 | 2 => .var 1 | 3 => .var 3
  | 4 => .var 5 | 5 => .var 6 | _ => .rat 0

def rawSeed (i : Fin 6) := formExpr rawLetter (seed i)

def speedExpr : Expr :=
  ((halfOf ((rawLetter 1).add ((rawLetter 0).mul (rawLetter 2)))).add
    ((.rat 2 : Expr).mul ((rawLetter 0).pow 2))).add ((rawLetter 0).mul (rawLetter 5))

def drExpr := (minus (.rat 1) ((rawLetter 0).pow 2)).mul
  (((halfOf (rawLetter 2)).add ((.rat 2 : Expr).mul (rawLetter 0))).add (rawLetter 5))
def dmExpr := minus (minus (rawSeed 0) (rawSeed 1)) (speedExpr.mul (rawLetter 2))

def rawField : ℕ → Expr
  | 0 => drExpr
  | 1 => dmExpr
  | 2 => minus ((rawSeed 0).add (rawSeed 1)) (speedExpr.mul (rawLetter 1))
  | 3 => minus (rawSeed 2) (((.rat 2 : Expr).mul speedExpr).mul (rawLetter 3))
  | 4 => minus (((.rat 2 : Expr).mul (rawLetter 2)).mul dmExpr)
      (((.rat 16 : Expr).mul (rawLetter 0)).mul drExpr)
  | 5 => minus (minus (speedExpr.neg.mul (rawLetter 4)) ((rawLetter 4).pow 2))
      ((rawLetter 5).mul ((.rat 1 : Expr).add (rawLetter 0)))
  | 6 => (rawLetter 5).mul (minus (minus (minus (.rat 2) ((.rat 2 : Expr).mul (rawLetter 4)))
      (rawLetter 5)) speedExpr)
  | _ => .rat 0

def jet (i : ℕ) := termExpr .var (fields[i]?.getD [])
def coeff (i j : ℕ) := termExpr .var (((rows[i]?.getD [])[j]?).getD [])
def linRow (i : ℕ) := Expr.sum (List.ofFn fun j : Fin 5 => (coeff i j).mul (.var (j.val+2)))

def input (i : Fin 13) : Expr :=
  if i.val<7 then rawField i else if i.val=7 then rawSeed 3 else if i.val=12 then rawSeed 4 else
    (linRow (i.val-8)).diff jet

def output (i : Fin 13) : Expr := if i.val<7 then jet i else linRow (i.val-7)

def factor : Option (Fin 5 × Fin 5) → Expr
  | none => minus (minus ((.var 1 : Expr).pow 2)
        ((.rat 8 : Expr).mul (minus ((.var 0 : Expr).pow 2) (.rat 1)))) (.var 4)
  | some (i,j) => (.var (i.val+2) : Expr).mul (.var (j.val+2))

def correction (i : Fin 13) := Expr.sum ((certs[i.val]?.getD []).map fun (tag,v) =>
  (factor tag).mul (termExpr .var v))

-- Membership in the conic relation and the products of two normal variables.
set_option maxHeartbeats 6000000 in
theorem jet_check (i : Fin 13) : eqCheck (input i) ((output i).add (correction i)) := by
  fin_cases i <;> decide +kernel

end QS.TStar.PositionPole.Tangent
