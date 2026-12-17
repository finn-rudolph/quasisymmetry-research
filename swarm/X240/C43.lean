module

public import QS.Lib.PressureQuarticChainU

/-! Direct check of the same two entries on the degree-three input shared
with the production calculation. Use the existing representative of x3. -/

@[expose] public section

namespace QS.PressureQuartic

open QS QS.Cert QS.PressureRowModel QS.PressureInput QS.PressureInput.Data

noncomputable section

def x240Shape : TTab := bfO 4 quarticIns 4 x3T
def x240U : OTab := coeffO 0 4 (PuO 4 quarticIns x240Shape)
def x240V : OTab := coeffO 1 3 (PvO 4 quarticIns x240Shape)

set_option maxRecDepth 1000000 in
set_option maxHeartbeats 240000000 in -- one reduction from x3 through the full column
theorem x240Check : finalCheck 64 64 QS.RowLift.jet_C43_0 72 0 0 0 (c43O x240U x240V) = true := by
  decide +kernel

theorem c43_identified_keys : ∀ (d : PressureData) (J : Set ℝ), d.RegularOn J → d.RatesOn J → PilotRegime d →
    ∀ l ∈ J, inputValue d QS.RowLift.jet_C43_0 l = 360 * Pressure.C d 4 3 l := by
  intro d J h hR hP
  have hi := quarticIns_ok h hR hP
  have hb := rep_bf hi (m := 4) (rep_x3 h hR hP).1 le_rfl (by decide) (by decide)
  have hf := hb.mono (show 4 + 1 ≤ B by decide)
  exact c43_of_reps h (rep_coeff (i := 0) (j := 4) (rep_Pu hi hf) (by decide))
    (rep_coeff (i := 1) (j := 3) (rep_Pv hi hf) (by decide)) x240Check

end

end QS.PressureQuartic
