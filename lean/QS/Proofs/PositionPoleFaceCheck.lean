module

public import QS.Proofs.PositionPoleBounded
public import QS.Data.PositionPoleRows
public import QS.Lib.RationalPolynomialExpression
import Mathlib.Tactic

/-! The first two homogeneous layers of the frozen field and compatibility rows. -/

@[expose] public section
namespace QS.TStar.PositionPole
open ChartWords ChartCalc
open PositionPoleData

def monExpr (y : ℕ → Expr) (l : List ℕ) : Expr :=
  l.foldr (fun i z => (y i).mul z) (.rat 1)

def formExpr (y : ℕ → Expr) (p : Form) : Expr :=
  Expr.sum (p.map fun (a,l) => (.rat a : Expr).mul (monExpr y l))

def tables : Fin 6 → TermTable :=
  ![Data.D_u, Data.D_v, Data.D_e, Data.R0_Xi, Data.R1_W12, Data.R2_W21]

def heights : Fin 6 → ℤ := ![2,2,3,6,7,7]

def seed (i : Fin 6) := seeds[i.val]?.getD []

/-- Free parameters r,l,m,e,old a,δ,t,p; all other letters are free as well. -/
def inputExpr (i : Fin 24) : Expr :=
  match i.val with
  | 0 => .var 6
  | 1 => .mul (.rat (1/2)) (.add (.rat 1) (.var 0))
  | 2 => .mul (.rat (1/2)) (.add (.rat 1) (.neg (.var 0)))
  | 3 => .var 4
  | 4 => .mul (.rat (1/2)) (.add (.var 1) (.var 2))
  | 5 => .mul (.rat (1/2)) (.add (.var 1) (.neg (.var 2)))
  | 6 => .var 3
  | 10 => .var 5
  | j => .var (8+j)

def normalExpr : ℕ → Expr
  | 4 => .mul (.var 7) (.var 4)
  | 5 => .mul (.var 7) (.mul (.var 6) (.var 5))
  | i => .var i

def factorExpr (i : Fin 6) : Expr :=
  if i.val < 3 then .rat 1 else
    .mul (.pow (.var 6) (5-i.val)) (.mul (inputExpr 1) (inputExpr 2))

def lowExpr (i : Fin 6) : Expr :=
  let p := (words (tables i)).filter fun t => ((heights i - weight weights t.2).toNat ≤ 1)
  Expr.sum (p.map fun (a,l) =>
    .mul (.mul (.rat a) (.pow (.var 7) (heights i-weight weights l).toNat))
      (monExpr (fun j => inputExpr (Fin.ofNat 24 j)) (l.map Fin.val)))

def difference (i : Fin 6) : Expr :=
  (lowExpr i).add (.neg ((factorExpr i).mul (formExpr normalExpr (seed i))))

theorem table_bounds (i : Fin 6) : bounded (words (tables i)) weights (heights i) := by
  fin_cases i <;> decide +kernel

-- Kernel reduction compares the top two layers of six frozen word tables.
set_option maxHeartbeats 3000000 in
theorem face_check (i : Fin 6) : (difference i).ratPolynomial && (difference i).zeroCheck 0 := by
  fin_cases i <;> decide +kernel

end QS.TStar.PositionPole
