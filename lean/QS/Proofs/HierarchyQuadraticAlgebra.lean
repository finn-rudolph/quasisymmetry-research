module

public import QS.Lib.JetPolynomial
public import QS.Lib.ChartExpressions
public import QS.Data.JetRowsL34

/-! M145 (13),(15) at degree two. The pure W equation first determines the pure
coefficient of G₂, and the field equation for G₂ then recovers the octupole. This
order avoids differentiating a separately stored multipole formula. -/

@[expose] public section

namespace QS.Hierarchy.Quadratic

open DirectionalJets

abbrev P := JetPoly ℕ
def K (bar : Bool) : P := .atom (if bar then 2 else 1)
def Ki (bar : Bool) : P := .atom (if bar then 4 else 3)
def g (bar : Bool) : P := .atom (if bar then 6 else 5)
def Q (bar : Bool) : P := .atom (if bar then 21 else 20)
def hF : P := .atom 7
def hFF : P := .atom 8
def omF : P := .atom 11
def omG : P := .atom 12
def half : P := .coeff (1/2)

def dK (b : Bool) : P := g b - 2 * K (!b) * Q b
def dg (b : Bool) : P := hF * K b - 2 * g (!b) * Q b

def rate : ℕ → P
  | 1 => dK false
  | 2 => dK true
  | 3 => -(Ki false * Ki false * dK false)
  | 4 => -(Ki true * Ki true * dK true)
  | 5 => dg false
  | 6 => dg true
  | n+20 => .atom (n+22)
  | _ => 0

def D (e : P) := e.diff rate

/-- The mixed part of q₃, obtained from Δq₃ = k · ∇q₂ − P'. -/
def q12 (b : Bool) : P := .coeff (1/4) * K (!b) * Q b - .coeff (1/16) * g b

def f02 (b : Bool) : P := .coeff (3/4) * K b * K b + D (Q b)
def f11 : P := .coeff (3/2) * K false * K true + 4 * Q false * Q true

def g11 : P :=
  D f11 + 4 * Q true * f02 false + 4 * Q false * f02 true +
  K false * dK true + K true * dK false + 4 * (K false * q12 true + K true * q12 false)

/-- This equals w₀/(2i) in the unbarred formula. -/
def delta (b : Bool) : P := K b * g (!b) - K (!b) * g b

def g02 (b : Bool) : P :=
  half * Ki (!b) * (K b * g11 + 2 * f02 b * g (!b) - f11 * g b +
    half * K b * delta b - delta b * (omF * K b + omG * g b))

def g02Base (b : Bool) : P :=
  D (f02 b) + 2 * Q b * f11 + K b * dK b + 2 * K b * q12 b

def octupole (b : Bool) : P := .coeff (1/3) * Ki (!b) * (g02 b - g02Base b)

def h11 : P :=
  D g11 + 4 * Q true * g02 false + 4 * Q false * g02 true +
  K false * dg true + K true * dg false + 4 * (g false * q12 true + g true * q12 false)

def h02 : P := D (g02 false) + 2 * Q false * g11 + K false * dg false +
  2 * g false * q12 false + 3 * g true * octupole false

def profile11 : P := hF * f11 + hFF * K false * K true +
  hF * omG * (K false * g true + K true * g false) + omF * g false * g true
def profile02 : P := hF * f02 false + half * hFF * K false * K false +
  hF * omG * K false * g false + half * omF * g false * g false

def letters : ℕ → ChartCalc.Expr
  | 3 => .invVar 1
  | 4 => .invVar 2
  | j => .var j

def expr : P → ChartCalc.Expr
  | .coeff c => .rat c
  | .atom i => letters i
  | .add a b => (expr a).add (expr b)
  | .mul a b => (expr a).mul (expr b)
  | .neg a => (expr a).neg

def rawC3 := ChartCalc.Expr.raw letters 28 JetRows.C3 JetRows.C3_den
def bias : ℕ := 256^1 + 256^2

def scaled11 : P := K false * K true * (h11 - profile11)
def scaled02 : P := 2 * K true * K true * (h02 - profile02)

theorem check_mixed : ((expr scaled11).add rawC3.neg).zeroCheck bias = true := by decide +kernel
theorem check_pure : ((expr scaled02).add rawC3.neg).zeroCheck bias = true := by decide +kernel

end QS.Hierarchy.Quadratic
