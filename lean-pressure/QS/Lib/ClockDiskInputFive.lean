module

public import QS.Lib.ClockDiskInputSources
public import QS.Data.ClockDiskInputRow52
public import QS.Data.ClockDiskInputRow54
import QS.Lib.CertSum

/-! A shared computation for the four bounded-spin cases.

The hypotheses on the two modes of degree four vary from case to case.
Use a single pair of rows with both of them free. The earlier pivot in
column 1 need not be performed at degree five. Both desired columns use
the same curl through u² and hence the same W through u³. -/

@[expose] public section

namespace QS.PressurePlace.Quintic

open PressureInput PressureQuartic Cert Quartic DiskRows

noncomputable section

def before5 : TTab := bfO 5 inputs5 5 solved4

def wind5 := WOfU 3 5 inputs5 (ufT 3 before5) (ufT 4 before5)

def curl5 :=
  subO (duO (PvOfU 3 5 inputs5 wind5 (ufT 3 before5)))
    (dvO (PuOfU 2 5 inputs5 wind5 (ufT 3 before5)))

def checkFive : Bool :=
  finalCheck 64 64 row52 720 0 2 2 curl5 && finalCheck 64 64 row54 1440 0 0 4 curl5

variable {d : PressureData} {J : Set ℝ}

theorem rep_curl5 {X : Pressure.Triple} (hi : InsOk (jets d) J d 5 inputs5)
    (hf : RepT (jets d) J B X before5) :
    RepU (jets d) J 4 2 (Pressure.du (Pressure.Pv d X) - Pressure.dv (Pressure.Pu d X)) curl5 := by
  have ht (a : ℕ) : RepUT (jets d) J 6 a X (ufT a before5) :=
    repUT_uf (RepUT.of_rep (hf.mono (by decide)))
  have hw : RepUT (jets d) J 5 3 (Pressure.W d X) wind5 :=
    repUT_WOfU hi ((ht 3).mono (by decide) le_rfl) ((ht 4).mono (by decide) le_rfl)
  exact repU_sub (repU_du (repU_PvOfU hi hw (ht 3)))
    (repU_dv (repU_PuOfU hi (hw.mono le_rfl (by decide)) (ht 3)))

theorem six_C5 (d : PressureData) (l : ℝ) {i : ℕ} (hi : 2 ≤ i) (hi5 : i < 5) :
    6 * Pressure.C d 5 i l =
      Pressure.coeff (Pressure.du (Pressure.Pv d (pre d 5)) -
        Pressure.dv (Pressure.Pu d (pre d 5))) (4 - i) i l := by
  rw [Pressure.C, shape_eq d (by decide), column_trial d (by decide) _ hi5, cf_column _ _ hi5]
  norm_num [show i ≠ 0 by omega, show i ≠ 1 by omega, ← mul_assoc]

theorem five_of_checks (ha : checkLong = true) (hb : checkJac = true) (hs : supportF = true)
    (hc : checkFive = true) (h : d.RegularOn J) (hr : d.RatesOn J) {l : ℝ} (hl : l ∈ J) :
    val (jets d) l row52 = 4320 * Pressure.C d 5 2 l ∧
    val (jets d) l row54 = 8640 * Pressure.C d 5 4 l := by
  have hi := inputs5_ok h hr
  have hf : RepT (jets d) J B (pre d 5) before5 :=
    rep_bf hi (solved_jets ha hb hs h hr) le_rfl (by decide) (by decide)
  obtain ⟨g, hg, ht⟩ := rep_curl5 hi hf
  have G := hi.env.guards l hl
  simp only [checkFive, Bool.and_eq_true] at hc
  constructor
  · have he := finalCheck_sound ht hc.1 (by decide) hl G.1 G.2
    rw [he, mono_zero, mul_one, hg (key 2 2) (by rw [key_apply0]; decide)]
    change (↑(720 : ℤ) : ℝ) * Pressure.coeff (Pressure.du (Pressure.Pv d (pre d 5)) -
      Pressure.dv (Pressure.Pu d (pre d 5))) (4 - 2) 2 l = _
    rw [← six_C5 d l le_rfl (by decide), ← mul_assoc]
    norm_num
  · have he := finalCheck_sound ht hc.2 (by decide) hl G.1 G.2
    rw [he, mono_zero, mul_one, hg (key 0 4) (by rw [key_apply0]; decide)]
    change (↑(1440 : ℤ) : ℝ) * Pressure.coeff (Pressure.du (Pressure.Pv d (pre d 5)) -
      Pressure.dv (Pressure.Pu d (pre d 5))) (4 - 4) 4 l = _
    rw [← six_C5 d l (i := 4) (by decide) (by decide), ← mul_assoc]
    norm_num

end

end QS.PressurePlace.Quintic
