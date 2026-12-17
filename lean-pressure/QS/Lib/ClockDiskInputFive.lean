module

public import QS.Lib.ClockDiskInputFiveMethod
public import QS.Data.ClockDiskInputShape
public import QS.Data.ClockDiskInputRow52
public import QS.Data.ClockDiskInputRow54

/-! A shared computation for the four bounded-spin cases. Keep both
quartic modes free. Compare the change of shape with the recurrence
once, then use that shape for each terminal coefficient.

The shape corrections come from gen/clock_disk_shape.py. The input
rows are the original unrestricted rows from gen/clock_disk_five.py. -/

@[expose] public section

namespace QS.PressurePlace.Quintic

open PressureInput Cert Quartic

noncomputable section

/-- Direct form retained for the separate Q₅ calculation. -/
def before5 : TTab := bfO 5 inputs5 5 solved4

def steps : Corrections :=
  ⟨some (pivot4_N, pivot4_T), some (euler5_N, euler5_T),
   some (long5_N, long5_T), some (jac5_N, jac5_T)⟩

def checkFive : Bool :=
  steps.checkPivot && steps.checkEuler && steps.checkNormal && steps.checkBinormal &&
    steps.checkColumn 2 4320 row52 && steps.checkColumn 4 8640 row54

variable {d : PressureData} {J : Set ℝ}

theorem five_of_checks (ha : checkLong = true) (hb : checkJac = true) (hs : supportF = true)
    (hc : checkFive = true) (h : d.RegularOn J) (hr : d.RatesOn J) {l : ℝ} (hl : l ∈ J) :
    val (jets d) l row52 = 4320 * Pressure.C d 5 2 l ∧
    val (jets d) l row54 = 8640 * Pressure.C d 5 4 l := by
  simp only [checkFive, Bool.and_eq_true] at hc
  obtain ⟨⟨⟨⟨⟨hp, ht⟩, hn⟩, hlb⟩, h2⟩, h4⟩ := hc
  have hi := inputs5_ok h hr
  have hf := steps.rep_shape hi (solved_jets ha hb hs h hr) hp ht hn hlb
  constructor
  · simpa only [Nat.cast_ofNat] using steps.column_of_check hi hf (j := 2) le_rfl (by decide) h2 hl
  · simpa only [Nat.cast_ofNat] using steps.column_of_check hi hf (j := 4) (by decide) (by decide) h4 hl

end

end QS.PressurePlace.Quintic
