module

public import QS.Lib.PressureInputPilot
public import QS.Data.RowLiftJetC32
public import QS.Data.RowLiftJetQ3
import QS.Lib.CertUnit
import QS.Lib.CertSum

/-! M209 benchmark (not part of the package): **the unsplit row-3 check.** One kernel evaluation of the frozen
recursion through the shape of degree 3 (`shapeO 3 (pilotIns 3) 3`, M205's table operations, no literal
checkpoints, the original full-degree Jacobian), and both final comparisons (`C₃₂`, `Q₃`). The theorems
`c32_mono`, `q3_mono` are the complete identities (same statements as M205's `c32_input`, `q3_input`), via
`rep_row`. Compile from `lean-pressure/` with
`lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false ../swarm/M209/bench/lean/Mono.lean`. -/

namespace QS.PressureInput.M209Mono

open QS QS.Cert QS.PressureRowModel QS.PressureInput

/-- The terminal table of row 3, unsplit. -/
noncomputable def term3 : OTab := terminalO 3 (pilotIns 3) (shapeO 3 (pilotIns 3) 3) 3

/-- One kernel evaluation for both rows. -/
theorem mono_check : (finalCheck 64 64 QS.RowLift.jet_C32_0 24 0 0 2 term3 &&
    finalCheck 64 64 QS.RowLift.jet_Q3_0 24 (256 ^ 2) 2 0 term3) = true := by
  decide +kernel

variable {d : PressureData} {J : Set ℝ}

theorem rep_term3 (h : d.RegularOn J) (hR : d.RatesOn J) (hP : PilotRegime d) :
    Rep (vars d) J 3 (Pressure.terminal d (Pressure.shape d 3) 3) term3 :=
  rep_row (pilotIns_ok h hR hP (n := 3) (by norm_num) (by norm_num)) (by unfold B; norm_num) le_rfl
    (by norm_num)

theorem c32_mono (h : d.RegularOn J) (hR : d.RatesOn J) (hP : PilotRegime d) :
    ∀ l ∈ J, inputValue d QS.RowLift.jet_C32_0 l = 24 * Pressure.C d 3 2 l := by
  intro l hl
  have hg := pilot_guards h hl
  have hc := finalCheck_sound (rep_term3 h hR hP) (Bool.and_eq_true _ _ ▸ mono_check).1 (by norm_num) hl
    hg.1 hg.2
  rw [mono_zero] at hc
  have hv : val (vars d) l QS.RowLift.jet_C32_0 = inputValue d QS.RowLift.jet_C32_0 l := rfl
  rw [← hv, hc]
  unfold Pressure.C Pressure.column Pressure.coeff
  have hk : key 0 2 = Finsupp.single 0 (3 - 1 - 2) + Finsupp.single 1 2 := rfl
  rw [hk]
  push_cast
  ring

theorem q3_mono (h : d.RegularOn J) (hR : d.RatesOn J) (hP : PilotRegime d) :
    ∀ l ∈ J, inputValue d QS.RowLift.jet_Q3_0 l = 12 * Pressure.Q d 3 l := by
  intro l hl
  have hg := pilot_guards h hl
  have hc := finalCheck_sound (rep_term3 h hR hP) (Bool.and_eq_true _ _ ▸ mono_check).2 (by norm_num) hl
    hg.1 hg.2
  rw [mono_unit] at hc
  have hv : val (vars d) l QS.RowLift.jet_Q3_0 = inputValue d QS.RowLift.jet_Q3_0 l := rfl
  rw [← hv, hc]
  unfold Pressure.Q Pressure.C Pressure.column Pressure.coeff
  have hn : vars d 2 l = d.profiles.n := rfl
  have hk : key 2 0 = Finsupp.single 0 (3 - 1 - 0) + Finsupp.single 1 0 := rfl
  rw [hn, hk]
  push_cast
  ring

end QS.PressureInput.M209Mono
