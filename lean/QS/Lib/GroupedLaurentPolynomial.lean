module

public import QS.Lib.ChartExpressions

/-! The common polynomial coordinates for the three cell-(ii) charts.
A group indexes the Laurent order t·ord(T) + l·ord(ℓ) + p·ord(primary). -/

@[expose] public section
namespace QS.GermCell

open ChartCalc TStar

inductive Chart | Z | C | D deriving DecidableEq, Inhabited
inductive Equation | S | F | G deriving DecidableEq, Inhabited

abbrev Term := ℚ × List ℕ
abbrev Terms := List Term

structure Key where
  l : ℕ
  p : ℕ
  t : ℕ
  deriving DecidableEq, Inhabited

abbrev Row := List (Key × Terms)

noncomputable section

def termExpr (v : ℕ → Expr) (t : Term) : Expr :=
  t.2.foldr (fun i acc => (v i).mul acc) (.rat t.1)

def termsExpr (v : ℕ → Expr) (ts : Terms) : Expr := Expr.sum (ts.map (termExpr v))

def rowExpr (v : ℕ → Expr) (r : Row) : Expr := Expr.sum (r.map fun g => termsExpr v g.2)

def termsValue {K : Type*} [Field K] [CharZero K] (x : ℕ → K) (ts : Terms) : K :=
  (ts.map fun t => ((t.2.map x).prod * (t.1 : K))).sum

def rowValue {K : Type*} [Field K] [CharZero K] (x : ℕ → K) (r : Row) : K :=
  (r.map fun g => termsValue x g.2).sum

variable {K : Type*} [Field K] [CharZero K]

theorem termsExpr_value (x : ℕ → K) (v : ℕ → Expr) (ts : Terms) :
    (termsExpr v ts).value x = termsValue (fun j => (v j).value x) ts := by
  have h (q : ℚ) (js : List ℕ) :
      (js.foldr (fun i acc => (v i).mul acc) (.rat q)).value x =
        (js.map (fun j => (v j).value x)).prod * (q : K) := by
    induction js with
    | nil => simp [Expr.value]
    | cons i js ih => simp [Expr.value, ih, mul_assoc]
  simp [termsExpr, Expr.sum_value, termExpr, termsValue, List.map_map, Function.comp_def, h]

theorem rowExpr_value (x : ℕ → K) (v : ℕ → Expr) (r : Row) :
    (rowExpr v r).value x = rowValue (fun j => (v j).value x) r := by
  simp [rowExpr, Expr.sum_value, termsExpr_value, rowValue, List.map_map, Function.comp_def]

end
end QS.GermCell
