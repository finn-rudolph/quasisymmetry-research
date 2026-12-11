module

public import QS.Proofs.GermPoleEuler
public import QS.Proofs.GermPoleFaces
public import QS.Data.GermPoleZS
public import QS.Data.GermPoleZF
public import QS.Data.GermPoleZW
public import QS.Data.GermPoleZA
public import QS.Data.GermPoleZB
public import QS.Data.GermPoleCF
public import QS.Data.GermPoleCW
public import QS.Data.GermPoleCB
public import QS.Data.GermPoleDF
public import QS.Data.GermPoleDW
public import QS.Data.GermPoleDB

@[expose] public section
namespace QS.GermPole
open ChartCalc
open GermCell (Chart State sub)
noncomputable section

def row : Chart → Equation → PoleRow
  | .Z, .S => Data.rowZS | .Z, .F => Data.rowZF | .Z, .W => Data.rowZW
  | .Z, .A => Data.rowZA | .Z, .B => Data.rowZB
  | .C, .F => Data.rowCF | .C, .W => Data.rowCW | .C, .B => Data.rowCB
  | .D, .F => Data.rowDF | .D, .W => Data.rowDW | .D, .B => Data.rowDB
  | _, _ => []

def used (ch : Chart) (eq : Equation) : Bool :=
  match ch, eq with
  | .Z, _ | _, .F | _, .W | _, .B => true
  | _, _ => false

def rowExpr (v : ℕ → Expr) (r : PoleRow) : Expr :=
  Expr.sum (r.map fun g => GermCell.termsExpr v g.2)

theorem rowExpr_value {F : Type*} [Field F] [CharZero F] (x : ℕ → F) (v : ℕ → Expr)
    (r : PoleRow) : (rowExpr v r).value x = rowValue (fun j => (v j).value x) r := by
  simp [rowExpr, Expr.sum_value, GermCell.termsExpr_value, rowValue, List.map_map, Function.comp_def]

def residual (ch : Chart) : Equation → Expr
  | .S => slopeResidual ch
  | .F => Data.sourceF.substitute (piece ch)
  | .W => Data.sourceW.substitute (piece ch)
  | .A => (Data.sourceR1.substitute (piece ch)).add (Data.sourceR2.substitute (piece ch))
  | .B => sub (Data.sourceR1.substitute (piece ch)) (Data.sourceR2.substitute (piece ch))

def rowCheck (ch : Chart) (eq : Equation) :=
  (sub (residual ch eq) (rowExpr .var (row ch eq))).zeroCheck 0

theorem fits_row (ch : Chart) (eq : Equation) : fits (row ch eq) = true := by
  cases ch <;> cases eq <;> decide +kernel

def FaceSystem {K : Type*} [Field K] [CharZero K] (ch : Chart) (m : Point K) : Prop :=
  ∀ eq, used ch eq = true → ∀ f : Face, (∀ g ∈ row ch eq, Dom m.m m.b m.q f g.1) →
    rowValue m.lead (f.select (row ch eq)) = 0

end
end QS.GermPole
