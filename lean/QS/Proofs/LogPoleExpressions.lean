module

public import QS.Proofs.LogPoleCoordinates
public import QS.Lib.TruncatedChartExpressions
import Mathlib.Tactic

/-! The finite polynomial calculations in the bounded logarithmic-pole chart.
All original rows and field components are interpreted from their frozen words. -/

@[expose] public section
namespace QS.TStar.LogPole
open ChartCalc ChartWords Cert

namespace Symbolic

abbrev t := Expr.var 0
abbrev w := Expr.var 1
abbrev a := Expr.var 2
abbrev b := Expr.var 3
abbrev h := Expr.var 4
abbrev z := Expr.var 5
abbrev x := Expr.var 6
abbrev iL := Expr.var 7
abbrev dl := Expr.var 8

def sub (p q : Expr) := p.add q.neg
def G := (Expr.rat 2).mul (sub a (w.mul x))
def P := b.add (((t.pow 2).mul a).mul h)
def H := sub G.neg P
def ea := (a.mul (b.add H)).add h
def ex := dl.neg.add (w.mul (sub (sub (.var 9) (x.pow 2)) (((Expr.rat (1/2)).mul (dl.mul t)).pow 2)))
def en := sub
  (sub (((t.pow 2).mul z).add ((((t.pow 2).mul h).mul ((sub G H).add ((Expr.rat 2).mul b)))))
    ((Expr.rat 2).mul (P.add ((Expr.rat 2).mul b))))
  (((dl.mul (t.pow 2)).mul w).mul (G.add ((Expr.rat 2).mul b)))

/-- Exact finite geometric expansion of the reciprocal of 1-(ta)^2. -/
def recip :=
  let s := (t.mul a).pow 2
  (Expr.rat 1).add (s.add ((s.pow 2).add ((s.pow 3).mul iL)))

/-- Numerators after extracting the t and w powers of a single letter.
The last fourteen letters are the free profile parameters. -/
def letter (i : Fin 24) : Expr :=
  let ta := t.mul a
  let half := Expr.rat (1/2)
  let tj := sub (sub ((t.pow 2).mul h) (.rat 2)) ((dl.mul (t.pow 2)).mul w)
  match i.val with
  | 0 | 7 => .rat 1
  | 1 => half.mul (ta.add (.rat 1))
  | 2 => half.mul (sub ta (.rat 1))
  | 3 => sub x (half.mul (dl.mul t))
  | 4 => (t.mul b).add tj
  | 5 => sub (t.mul b) tj
  | 6 => en
  | 8 => ((Expr.rat 2).mul (sub (.rat 1) ta)).mul recip
  | 9 => ((Expr.rat (-2)).mul ((Expr.rat 1).add ta)).mul recip
  | j => .var (j-2)

def tWeight (i : Fin 24) : ℤ :=
  match i.val with
  | 0 | 8 | 9 => -1
  | 1 | 2 | 4 | 5 | 6 | 7 => 1
  | _ => 0

def wWeight (i : Fin 24) : ℤ :=
  match i.val with
  | 8 | 9 => -1
  | 1 | 2 | 4 | 5 => 1
  | 6 => 2
  | _ => 0

def offset (N : ℕ) (s : Fin 24 → ℤ) (l : Word) := ((N:ℤ) - weight s l).toNat

def scaledTerm (i j : ℕ) (v : ℚ × Word) : Expr :=
  let u := (t.pow (offset i tWeight v.2)).mul (w.pow (offset j wWeight v.2))
  u.mul ((Expr.rat v.1).mul ((v.2.map letter).foldr Expr.mul (.rat 1)))

def sumExpr (p : List Expr) := Expr.sum p
def scaledExpr (i j : ℕ) (p : Row) := sumExpr (p.map (scaledTerm i j))

/-- Words with two t factors and a w factor vanish at every row cutoff. -/
def keep (i j : ℕ) (v : ℚ × Word) : Bool :=
  offset i tWeight v.2 < 2 || offset j wWeight v.2 == 0

def kept (i j : ℕ) (T : TermTable) := (words T).filter (keep i j)

def form (aa ab bb hh : ℚ) : Expr :=
  ((Expr.rat aa).mul (a.pow 2)).add (((Expr.rat ab).mul (a.mul b)).add
    (((Expr.rat bb).mul (b.pow 2)).add ((Expr.rat hh).mul h)))

def Q := form 32 56 64 8
def Q₁ := form (-64) (-112) (-24) (-16)
def Q₃ := form (-14) (-113/3) (-44) (-11/3)

/-- Weighted degree in (a,b,h,z). The w terms are handled separately. -/
def degree (m : ℕ) := digit m 2 + digit m 3 + 2*digit m 4 + 3*digit m 5

def rowDrop (d r m : ℕ) : Bool :=
  d ≤ digit m 0 && (0 < digit m 1 || (d < digit m 0 && r ≤ degree m))

noncomputable def rowCheck (i j r : ℕ) (T : TermTable) (f : Expr) :=
  Truncate.zero (rowDrop 2 r) (sub (scaledExpr i j (kept i j T)) ((t.pow 2).mul f))

end Symbolic
end QS.TStar.LogPole
