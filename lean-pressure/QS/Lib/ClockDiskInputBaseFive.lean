module

public import QS.Lib.ClockDiskInputBase
public import QS.Lib.ClockDiskInputFiveCurve
import QS.Proofs.DiskRowsDelta
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.LinearCombination

/-! Specialize the quintic pair by `u.base_five Quintic.five_identity`.
The factors in the two combinations below account for the different
integral scales of the jets. No sign or speed enters this transfer. -/

@[expose] public section

namespace QS.ClockCurve.Curve

open Pressure ActiveClock PressureRowModel PressurePlace.Quintic Cert

noncomputable section

def omit4 (x : ℕ → Ser) (i : ℕ) := if 61 ≤ i ∧ i ≤ 64 then 0 else x i

theorem omit4_taylor (d : PressureData) (s : ℝ) :
    omit4 (fun i => taylorAt (jets d i) s) =
      fun i => taylorAt (jets (d.without 4) i) s := by
  funext i
  unfold omit4
  split
  · next hi =>
      obtain ⟨hl, hh⟩ := hi
      interval_cases i <;> change 0 = taylorAt (fun _ => 0) s <;>
        rw [taylor_const, Complex.ofReal_zero, map_zero]
  · have he : jets d i = jets (d.without 4) i := by
      by_cases hj : i ≤ 65
      · interval_cases i <;> first | rfl | omega
      · obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le (show 66 ≤ i by omega)
        rw [Nat.add_comm]
        unfold jets
        rw [ite_eq_right (show ¬ j + 66 < 50 by omega), ite_eq_right (show ¬ j + 66 < 50 by omega)]
        rfl
    dsimp only
    rw [he]

variable (u : Curve)

theorem base_five
    (hi : ∀ {d : PressureData} {J : Set ℝ}, d.RegularOn J → d.RatesOn J →
      ∀ {l : ℝ}, l ∈ J → PressureInput.val (jets d) l row52 = 4320 * C d 5 2 l ∧
        PressureInput.val (jets d) l row54 = 8640 * C d 5 4 l) :
    eval (omit4 u.diskVars10) row52 = 4320 * u.baseC 5 2 ∧
    eval (omit4 u.diskVars10) row54 = 8640 * u.baseC 5 4 := by
  have h := corrected_regular u.hr
  have hr := ratesOn_of_riccatiOn h (corrected_riccati u.d u.J)
  have ho := DiskRows.regular_without h 4
  rw [u.diskVars10_corrected, omit4_taylor]
  constructor
  · simpa only [Complex.ofReal_ofNat, map_ofNat] using!
      u.transfer_omitted (smooth_jets ho) (fun _ hl => (hi ho hr hl).1) ((u.change_omitted 4).C_eq 5 2)
  · simpa only [Complex.ofReal_ofNat, map_ofNat] using!
      u.transfer_omitted (smooth_jets ho) (fun _ hl => (hi ho hr hl).2) ((u.change_omitted 4).C_eq 5 4)

/-- Tests C2 and C3 use the sum on the first line. C4 uses the difference on the second. -/
theorem base_five_combinations (h6 : u.lvl = 4)
    (hb : eval (omit4 u.diskVars10) row52 = 4320 * u.baseC 5 2 ∧
      eval (omit4 u.diskVars10) row54 = 8640 * u.baseC 5 4) :
    eval (omit4 u.diskVars10) row52 + 3 * eval (omit4 u.diskVars10) row54 = 8640 * u.sinMode 4 2 ∧
    2 * eval (omit4 u.diskVars10) row52 - 3 * eval (omit4 u.diskVars10) row54 =
      8640 * (6 * u.sinMode 4 4 - u.sinMode 4 2) := by
  rw [hb.1, hb.2]
  constructor
  · linear_combination 4320 * u.base_five_cancel h6
  · linear_combination 8640 * u.base_five_unit h6

end

end QS.ClockCurve.Curve
