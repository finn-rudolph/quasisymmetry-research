module

public import QS.Lib.PressureRowModel
public import QS.Statements.PressureRows
import QS.Proofs.PressureRows

/-! M201. The physical instance: every gauged normalized disk of 18–19 carries pairs whose data are a
`QS.RowLift.Model` on the whole arclength line.

This module uses the first half of frozen 19 through `QS.PressureRows.proof` (still `sorry` when written),
as the lane rules allow; `model_of_hasPressureRows` in `PressureRowModel` is the sorry-free implication
`HasPressureRows → Model` that it rests on. -/

public section

namespace QS.PressureRowModel

open QS

/-- For a normalized disk in the two gauges, 19 supplies pairs with the radial split of 18 for which the
data of the disk are regular on ℝ and form a model of the pilot's derivation. -/
theorem exists_physical_model {U : Set E3} {B : E3 → E3} {p : E3 → ℝ} {D : BoozerDisk}
    (hD : IsBoozerDisk U B p D) (hg : D.InGauge) :
    ∃ c : TransportPairs, D.HasRadialSplit c ∧ (D.rowData c).RegularOn Set.univ ∧
      QS.RowLift.Model (point (D.rowData c) Set.univ) (δ isOpen_univ) := by
  obtain ⟨c, hs, hr⟩ := QS.PressureRows.proof.1 U B p D hD hg
  exact ⟨c, hs, hr.1, model_of_hasPressureRows hr⟩

end QS.PressureRowModel
