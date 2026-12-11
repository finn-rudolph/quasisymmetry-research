module

public import QS.Data.CurveNoPoleIIFields
public import QS.Proofs.CurveNoPoleIIChart
public import QS.Proofs.StationaryWordRows
import Mathlib.Tactic

@[expose] public section
namespace QS.CurveNoPoleIIProof

open TStar Cert.Place Cert.Data.M152CurveIiAlt2Series

noncomputable section

def image (i : Fin 24) : Expr := images[i.val]?.getD .parameter

def symbol (i : Fin 24) : ChartCalc.Expr :=
  if 7 ≤ i.val ∧ i.val < 10 then .invVar (i.val-7) else .var i.val

def point {k : Constants ℂ} (c : Canonical k) (n : ℕ) : LaurentSeries ℂ :=
  c.φ (Cert.chartSymbols k (Fin.ofNat 24 n))

def field (i : Coord) : ChartCalc.Expr := ChartCalc.Expr.chart symbol (fieldTable i)

theorem average_fill : average.fill image = chart_A := by rfl
theorem velocity_fill : barredVelocity.fill image = chart_D_v := by rfl
theorem eta_fill : etaField.fill image = chart_D_e := by rfl

theorem average_uses : average.usesOnly (fun i => i != 6) = true := by decide +kernel

-- Compare the arithmetic expressions in 21 independent variables with three inverse letters.
theorem average_check :
    ((average.polynomial symbol).add ((symbol 6).add
      ((symbol 4).pow 2).neg) |>.add (field .u).neg).zeroCheck 65793 = true := by decide +kernel

theorem velocity_check :
    ((barredVelocity.polynomial symbol).add (field .v).neg).zeroCheck 65793 = true := by decide +kernel

-- The eta table has more terms than the two velocity components.
set_option maxHeartbeats 2000000 in
theorem eta_check :
    ((etaField.polynomial symbol).add (field .eta).neg).zeroCheck 65793 = true := by decide +kernel

end
end QS.CurveNoPoleIIProof
