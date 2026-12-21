module

public import QS.Lib.ClockHarmonicInput
public import QS.Proofs.ClockDiskInput
public import QS.Lib.ActiveClockFieldDifferentials
import QS.Lib.ClockDiskInputLong
import QS.Lib.ClockDiskInputJac
import QS.Lib.ClockDiskInputCompare
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.LinearCombination

/-! Obtain the continuous and antiperiodic inputs separately. The C₄₃
calculation omitting degree three is used exactly once, before the
matched fifth row is specialized. -/

@[expose] public section

namespace QS.ClockCurve.Curve.Harmonic

open Cert ActiveClock Packed RowLift Pressure PressurePlace.Quartic PressurePlace.Quintic

noncomputable section

def packed (r : Bool) (n : ℕ) := put (inputs r) n

variable {u : Curve} {U : ℂ} {r : Bool}

theorem agrees48 (u : Curve) (r : Bool) (i : ℕ) (hi : i < 48) :
    actual u r i = u.diskVars i := by
  have he : u.diskVars10 i = u.diskVars i := by interval_cases i <;> rfl
  cases r
  · exact (ite_eq_right (show ¬(61 ≤ i ∧ i ≤ 64) by omega)).trans he
  · exact he

theorem agrees50 (u : Curve) (r : Bool) (i : ℕ) (hi : i < 50) :
    actual u r i = u.diskVars8 i := by
  have he : u.diskVars10 i = u.diskVars8 i := by unfold diskVars10; rw [ite_eq_left hi]
  cases r
  · exact (ite_eq_right (show ¬(61 ≤ i ∧ i ≤ 64) by omega)).trans he
  · exact he

theorem c43_zero (u : Curve) : eval u.diskVars row = 0 := by
  have h := corrected_regular u.hr
  have hr := PressureRowModel.ratesOn_of_riccatiOn h (corrected_riccati u.d u.J)
  exact u.disk_transfer (fun _ hl => c43_identity h hr hl)
    ((corrected_same u.hr u.hs u.rows).C_eq 4 3)
    ((u.rows.2 4 (by decide) u.four_le).2 3 (by decide) (by decide))

theorem Setup.pre (h : Setup u U true) :
    Gives (point u U) (packed true 48 row) (c 72 * u.cosMode 3 1) := by
  have ht : ∀ i, i < 48 → Gives (point u U) (inputs true i) (omit3 u.diskVars i) := by
    intro i hi
    by_cases hz : i = 23 ∨ i = 24 ∨ i = 40 ∨ i = 41
    · rcases hz with rfl|rfl|rfl|rfl <;> exact empty_ok _ _
    rw [omit3,ite_eq_right hz,← agrees48 u true i hi]
    exact h.slot i (by omega) (by omega) (by omega)
  have he := put_ok ht row
  have hh := u.base_four_columns.2
  rw [(inactive (by decide) (by unfold TransportPairs.slot; decide) h.no33).1,mul_zero,
    sub_zero] at hh
  rw [u.base_c43,show 360*u.baseC 4 3 = c 72 * u.cosMode 3 1 by
    rw [map_ofNat]; linear_combination 72*hh] at he
  exact he

private theorem source_ok {p : Packed} (h : (flatten p).ok = true) : p.ok = true :=
  (Bool.and_eq_true_iff.mp h).1

/-- After antiperiodicity, all slots agree including the delayed phase. -/
theorem Setup.complete (h : Setup u U r) (ho : verified (packed true 48 row) = true) :
    ∀ i, i < 66 → Gives (point u U) (inputs r i) (actual u r i) := by
  have hc : Gives (point u U) (inputs r 23) (u.cosMode 3 1) ∧
      Gives (point u U) (inputs r 40) (u.sinMode 3 1) := by
    cases r
    · exact pair_ok (i := 28) (by decide) (by unfold TransportPairs.slot; decide)
        h.conic h.nonzero h.wave rfl rfl
    · obtain ⟨hok,ha⟩ := Bool.and_eq_true_iff.mp ho
      have he := chart u (param u U) ha
      have hf := (flatten_ok (X := param u U) h.conic rfl _ hok).trans
        (h.pre (source_ok hok))
      rw [show eval _ _ = _ from hf] at he
      obtain ⟨hc,hs⟩ := odd h.conic h.wave (a := 72) (by norm_num) he
      rw [hc,hs]
      exact ⟨empty_ok _ _,empty_ok _ _⟩
  intro i hi
  by_cases hz : i = 23 ∨ i = 40
  · rcases hz with rfl|rfl
    · rw [agrees48 _ _ _ (by decide)]; exact hc.1
    · rw [agrees48 _ _ _ (by decide)]; exact hc.2
  exact h.slot i hi (by omega) (by omega)

def Fits (u : Curve) (U : ℂ) (r : Bool) :=
  ∀ i, i < 66 → Gives (point u U) (inputs r i) (actual u r i)

namespace Fits
variable (h : Fits u U r)
include h

theorem four (p : CPoly) (he : eval u.diskVars p = 0) :
    Gives (point u U) (packed r 48 p) 0 := by
  rw [← he]
  exact put_ok (fun i hi => (agrees48 u r i hi) ▸ h i (by omega)) p

theorem wide (hq : checkQ4 = true) (hs : supportF = true) :
    Gives (point u U) (packed r 50 rowQ4) 0 := by
  rw [← u.q4_input_of_checks checked_long checked_jac hs hq]
  exact put_ok (fun i hi => (agrees50 u r i hi) ▸ h i (by omega)) _

theorem pilot (p : CPoly) (hp : digit (orAll p) 31 = 0 ∧ digit (orAll p) 32 = 0 ∧
    digit (orAll p) 33 = 0 ∧ digit (orAll p) 34 = 0)
    (he : eval (jetVars u.d u.s) p = 0) : Gives (point u U) (packed r 39 p) 0 := by
  let y (i : ℕ) := if i < 39 then actual u r i else jetVars u.d u.s i
  have eq : eval y p = eval (jetVars u.d u.s) p := by
    apply eval_match
    intro i hi
    unfold y
    split
    · next hj =>
      rw [agrees48 _ _ _ (by omega)]
      obtain ⟨h₁,h₂,h₃,h₄⟩ := hp
      interval_cases i <;> first | rfl | contradiction
    · rfl
  rw [← he,← eq]
  apply put_ok
  intro i hi
  rw [show y i = actual u r i from ite_eq_left hi]
  exact h i (by omega)

theorem low :
    Gives (point u U) (packed r 39 jet_Q2_0) 0 ∧
    Gives (point u U) (packed r 39 jet_C32_0) 0 ∧
    Gives (point u U) (packed r 39 jet_Q3_0) 0 := by
  have he := pilot_equations u.hr u.hs (pilot_of_active u.hc u.hs u.le_four u.active)
    u.two_le u.rows
  exact ⟨h.pilot _ (by decide +kernel) he.q2,h.pilot _ (by decide +kernel) he.c32,
    h.pilot _ (by decide +kernel) he.q3⟩

theorem columns :
    Gives (point u U) (packed r 48 row42) 0 ∧ Gives (point u U) (packed r 48 row) 0 :=
  ⟨h.four _ (u.c42_input_of_checks checked_long checked_jac checked_curl),
    h.four _ (c43_zero u)⟩

theorem last (h6 : u.lvl = 4) (hs : supportF = true) (hc : checkFive = true) (ha : ¬u.present 4 4) :
    Gives (point u U) (packed r 66 row52) 0 ∧
      (r = true → Gives (point u U) (packed r 66 row54) 0) := by
  cases r
  · have hb := u.base_five (five_of_checks checked_long checked_jac hs hc)
    have hz := (u.base_five_columns h6).1
    rw [(inactive le_rfl (by unfold TransportPairs.slot; decide) ha).2,mul_zero] at hz
    have he := put_ok h row52
    rw [actual,show (if false = true then u.diskVars10 else omit4 u.diskVars10) =
      omit4 u.diskVars10 from rfl,hb.1,hz,mul_zero] at he
    exact ⟨he,fun heq => nomatch heq⟩
  · have he := u.five_input_of_checks h6 checked_long checked_jac hs hc
    exact ⟨he.1 ▸ (show Gives _ _ (eval u.diskVars10 row52) from put_ok h row52),
      fun _ => he.2 ▸ (show Gives _ _ (eval u.diskVars10 row54) from put_ok h row54)⟩

end Fits
end
end QS.ClockCurve.Curve.Harmonic
