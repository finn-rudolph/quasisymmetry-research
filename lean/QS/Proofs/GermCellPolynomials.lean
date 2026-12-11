module

public import QS.Lib.GroupedLaurentPolynomial
public import QS.Lib.ChartExpressionDerivative

/-! Polynomial residuals in the ordinary Euler jets, in denominator-cleared form. -/

@[expose] public section
namespace QS.GermCell
open ChartCalc TStar
noncomputable section

def sub (a b : Expr) : Expr := a.add b.neg
def times (q : ℚ) (a : Expr) : Expr := (.rat q : Expr).mul a
def T : Expr := .var 0
def X : Expr := .var 1
def L : Expr := .var 2
def P : Expr := .var 3
def dl : Expr := .var 4

/-- Slots 4j+1 through 4j+3 carry the jth jets. Slot 0 is t and the other
multiples of four are parameters, beginning with δ. -/
def velocity (i : ℕ) : Expr :=
  if i = 0 then times 2 T else if i % 4 = 0 then .rat 0 else .var (i+4)

def D (e : Expr) : Expr := (times (-1/2) L).mul (e.diff velocity)

def c (ch : Chart) : Expr :=
  match ch with
  | .Z => ((times (1/2) X).add (times (-1/4) L)).add ((times (1/4) P).add (times (-1/8) (dl.mul T)))
  | .C => P
  | .D => sub (sub X (times (1/2) L)) P

def d (ch : Chart) : Expr := sub (sub X (times (1/2) L)) (c ch)
def a : Expr := sub X (times (1/2) (dl.mul T))
def sigma (ch : Chart) : Expr := (dl.mul T).add (times 2 (sub (c ch) (d ch)))

def U (ch : Chart) : Expr := sub (D (c ch)) ((sigma ch).mul (c ch))
def W (ch : Chart) : Expr := (D (d ch)).add ((sigma ch).mul (d ch))
def R (ch : Chart) : Expr := sub (D (U ch)) ((sigma ch).mul (U ch))
def H (ch : Chart) : Expr := (D (W ch)).add ((sigma ch).mul (W ch))
def N (ch : Chart) : Expr := times (1/2) (sub ((d ch).mul (R ch)) ((c ch).mul (H ch)))

/-- Source alphabet after clearing denominators. The first seven slots are
t,c,d,a,cu,dv,cdη. Slots 10 through 23 are the frozen source parameters. -/
def pieces (ch : Chart) : ℕ → Expr
  | 0 => T | 1 => c ch | 2 => d ch | 3 => a | 4 => U ch | 5 => W ch | 6 => N ch
  | j => .var (4*(j-10+1))

def residual (A E : Terms) (ch : Chart) : Equation → Expr
  | .S => ((D X).add (.var 8 : Expr).neg).add ((X.pow 2).add (times (1/2) ((dl.mul T).mul P)))
  | .F => sub (times (1/2) (T.mul (((d ch).mul (R ch)).add ((c ch).mul (H ch))))) (termsExpr (pieces ch) A)
  | .G =>
    let cd := (c ch).mul (d ch)
    sub ((T.pow 2).mul (sub ((D (N ch)).mul cd) ((N ch).mul (D cd)))) (termsExpr (pieces ch) E)

end
end QS.GermCell
