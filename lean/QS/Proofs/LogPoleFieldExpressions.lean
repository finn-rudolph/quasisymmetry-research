module

public import QS.Proofs.LogPoleExpressions

/-! Cleared equations for the two unknown logarithmic derivatives. The product
rule is applied to the full numerator of eta before reducing any monomials. -/

@[expose] public section
namespace QS.TStar.LogPole.Symbolic
open ChartCalc ChartWords Cert

/-- t² Eb, from differentiating w(u+v)=2b. -/
def ebScaled := (((t.pow 2).mul b).mul H).add ((Expr.rat (1/2)).mul
  ((scaledExpr 2 2 (words Data.D_u)).add (scaledExpr 2 2 (words Data.D_v))))

/-- The velocities of t,w,a,b,h,x under t² E. The z velocity is kept
separate, as the term t⁴ Ez. The profile slots have zero velocity. -/
def speed : ℕ → Expr
  | 0 => (t.pow 2).mul (t.mul G)
  | 1 => (t.pow 2).mul (w.mul H)
  | 2 => (t.pow 2).mul ea
  | 3 => ebScaled
  | 4 => (t.pow 2).mul z
  | 6 => (t.pow 2).mul ex
  | _ => .rat 0

def ezScaled := sub
  ((scaledExpr 3 3 (words Data.D_e)).add
    (((t.pow 2).mul (G.add ((Expr.rat 2).mul H))).mul en))
  (en.diff speed)

def aLead := sub h ((Expr.rat 2).mul (a.pow 2))
def bLead := sub ((Expr.rat (-4)).mul (a.mul b)) ((Expr.rat 3).mul (b.pow 2))

/-- At the last comparison t⁴ times a term of weight four and t²w
times any positive-valuation coordinate both vanish. -/
def zDrop (m : ℕ) : Bool :=
  (2 ≤ digit m 0 && 1 ≤ digit m 1 &&
    (2 < digit m 0 || 1 < digit m 1 || 0 < degree m)) ||
  (4 ≤ digit m 0 && 4 ≤ degree m)

def traceLead := (((Expr.rat (5/2)).mul dl).mul (t.pow 2)).mul w

end QS.TStar.LogPole.Symbolic
