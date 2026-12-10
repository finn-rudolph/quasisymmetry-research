module

public import QS.Lib.ChartExpressions
public import Mathlib.Analysis.Complex.Basic
public import Mathlib.Analysis.Calculus.Deriv.Basic
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Pow

/-! The product rule on polynomial expressions, before the alphabet is specialized to
the chart. At this stage a variable and an inverse letter can have independent values
and velocities. A missing velocity is a constant with derivative zero. -/

@[expose] public section

namespace QS.ChartCalc.Expr

noncomputable section

def subst (v w : ℕ → Expr) : Expr → Expr
  | .var j => v j
  | .invVar j => w j
  | .rat c => .rat c
  | .add a b => .add (a.subst v w) (b.subst v w)
  | .mul a b => .mul (a.subst v w) (b.subst v w)
  | .neg a => .neg (a.subst v w)
  | .pow a n => .pow (a.subst v w) n

def evalWith {F : Type*} [Field F] [CharZero F] (v w : ℕ → F) : Expr → F
  | .var j => v j
  | .invVar j => w j
  | .rat c => c
  | .add a b => a.evalWith v w + b.evalWith v w
  | .mul a b => a.evalWith v w * b.evalWith v w
  | .neg a => -a.evalWith v w
  | .pow a n => a.evalWith v w ^ n

theorem value_subst {F : Type*} [Field F] [CharZero F] (x : ℕ → F) (v w : ℕ → Expr) (e : Expr) :
    (e.subst v w).value x = e.evalWith (fun j => (v j).value x) (fun j => (w j).value x) := by
  induction e <;> simp [subst, evalWith, value, *]

def addVelocity : Option Expr → Option Expr → Option Expr
  | none, b => b
  | a, none => a
  | some a, some b => some (a.add b)

def differentiate (dv dw : ℕ → Option Expr) : Expr → Option Expr
  | .var j => dv j
  | .invVar j => dw j
  | .rat _ => none
  | .add a b => addVelocity (differentiate dv dw a) (differentiate dv dw b)
  | .mul a b => addVelocity ((differentiate dv dw a).map (·.mul b)) ((differentiate dv dw b).map (a.mul ·))
  | .neg a => (differentiate dv dw a).map Expr.neg
  | .pow _ 0 => none
  | .pow a (n+1) => (differentiate dv dw a).map (fun da => ((rat (n+1)).mul (a.pow n)).mul da)

def slope (v w : ℕ → ℂ) (e : Option Expr) : ℂ := e.elim 0 (evalWith v w)

private theorem slope_add (v w : ℕ → ℂ) (a b : Option Expr) :
    slope v w (addVelocity a b) = slope v w a + slope v w b := by
  cases a <;> cases b <;> simp [slope, addVelocity, evalWith]

theorem hasDerivAt_evalWith (v w : ℝ → ℕ → ℂ) (s : ℝ) (dv dw : ℕ → Option Expr)
    (hv : ∀ j, HasDerivAt (fun r => v r j) (slope (v s) (w s) (dv j)) s)
    (hw : ∀ j, HasDerivAt (fun r => w r j) (slope (v s) (w s) (dw j)) s) (e : Expr) :
    HasDerivAt (fun r => e.evalWith (v r) (w r)) (slope (v s) (w s) (e.differentiate dv dw)) s := by
  induction e with
  | var j => exact hv j
  | invVar j => exact hw j
  | rat c => exact hasDerivAt_const s _
  | add a b ha hb =>
    simpa only [differentiate, slope_add, evalWith, Pi.add_def] using ha.add hb
  | neg a ha =>
    cases h : a.differentiate dv dw <;>
      simpa [differentiate, h, slope, evalWith, Pi.neg_def] using ha.neg
  | mul a b ha hb =>
    cases h : a.differentiate dv dw <;> cases h' : b.differentiate dv dw <;>
      simpa [differentiate, h, h', addVelocity, slope, evalWith, Pi.mul_def, add_comm] using ha.mul hb
  | pow a n ha =>
    cases n with
    | zero => simpa [differentiate, slope, evalWith] using hasDerivAt_const s (1 : ℂ)
    | succ n =>
      cases h : a.differentiate dv dw <;>
        simpa [differentiate, h, slope, evalWith, Pi.pow_def, mul_assoc] using ha.pow (n+1)

end
end QS.ChartCalc.Expr
