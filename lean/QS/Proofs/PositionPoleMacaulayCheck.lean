module

public import QS.Proofs.PositionPoleLineCheck
public import QS.Data.PositionPoleMinor
import Mathlib.Tactic

/-! Polynomial identities linking the residue matrices to the frozen equations. -/

@[expose] public section
namespace QS.TStar.PositionPole.Macaulay
open ChartCalc PositionPoleData Lines

def horner (r : Expr) (cs : List ℤ) :=
  cs.foldr (fun (c : ℤ) y => (.rat c : Expr).add (r.mul y)) (.rat 0)

def colExponents (j : ℕ) := columns[j]?.getD (0,0,0)

def monomial (l m : Expr) (j : ℕ) : Expr :=
  let (a,b,c) := colExponents j
  ((l.pow a).mul (m.pow b)).mul ((minus (m.pow 2) (l.pow 2)).pow c)

def rowSum (i : ℕ) : Expr := Expr.sum (List.ofFn fun j : Fin 43 =>
  (horner (rv 0) (((coeffs[i]?.getD [])[j.val]?).getD [])).mul (monomial (rv 1) (rv 2) j.val))

def smallForm (y : ℕ → Expr) (w : List Form) (i : ℕ) := formExpr y (w[i]?.getD [])

def normOrCross (y : ℕ → Expr) (i j : ℕ) : Expr :=
  let a := smallForm y slopes
  let b := smallForm y intercepts
  if i=j then
    (minus ((.rat (-16) : Expr).mul ((b i).pow 2)) (((smallForm y quadratic 1).mul (a i)).mul (b i))).add
      ((smallForm y quadratic 2).mul ((a i).pow 2))
  else minus ((a i).mul (b j)) ((a j).mul (b i))

def multiple (i : ℕ) : Expr :=
  let (i,j,h,t,k,q) := multipliers[i]?.getD (0,0,0,0,0,0)
  (((((.rat q : Expr).mul ((rv 1).pow h)).mul ((rv 2).pow t)).mul
    ((minus ((rv 2).pow 2) ((rv 1).pow 2)).pow k)).mul (normOrCross rv i j))

def onZero (i : ℕ) := if i=1 then .rat 0 else rv i

def zeroSum (i : ℕ) : Expr := Expr.sum (List.ofFn fun j : Fin 8 =>
  (horner (rv 0) (((zeroCoeffs[i]?.getD [])[j.val]?).getD [])).mul ((rv 2).pow j.val))

def wall : Expr := minus ((rv 2).pow 2) ((.rat 8 : Expr).mul (minus ((rv 0).pow 2) (.rat 1)))

def zeroMultiple (i : ℕ) : Expr :=
  let (s,k) := powersAtZero[i]?.getD (0,0)
  let pair := if s=0 then (1,1) else if s=1 then (2,2) else (1,2)
  ((rv 2).pow k).mul (normOrCross onZero pair.1 pair.2)

-- Each check compares one polynomial row with the norm or cross product which generates it.
set_option maxHeartbeats 4000000 in
theorem matrix_rows (i : Fin 42) : eqCheck (rowSum i) (multiple i) := by
  fin_cases i <;> decide +kernel

-- In the univariate stratum all eight multiples are divisible by the conic equation.
set_option maxHeartbeats 1000000 in
theorem zero_rows (i : Fin 8) : eqCheck (wall.mul (zeroSum i)) (zeroMultiple i) := by
  fin_cases i <;> decide +kernel

theorem multiplier_indices (i : Fin 42) :
    let (a,b,_,_,_,_) := multipliers[i.val]?.getD (0,0,0,0,0,0)
    a < 7 ∧ b < 7 := by fin_cases i <;> decide +kernel

end QS.TStar.PositionPole.Macaulay
