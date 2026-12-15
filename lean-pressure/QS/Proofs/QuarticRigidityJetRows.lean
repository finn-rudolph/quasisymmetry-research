module

public import QS.Proofs.QuarticRigidityJetC32
import QS.Lib.PressureQuarticU
import QS.Lib.CertUnit
import Mathlib.Tactic.Ring

/-! The two undivided equations in X85. For the cubic column use the
u-adic congruence of PressureQuarticU at degree 3. -/

public section

namespace QS.Quartic.Tables

open QS.Cert PressureInput PressureQuartic

variable {d : PressureData} {J : Set ℝ} {k : ℝ}

theorem jq2_val (h : FixedK d J k) (l : ℝ) (hl : l ∈ J) :
    val (coords d (jets d)) l jq2 = 3 * Pressure.Q d 2 l := by
  have hi := jet_ins_ok h (n := 2) (by decide) (by decide)
  have hg := hi.env.guards l hl
  have hc := finalCheck_sound
    (rep_row hi (by unfold B; norm_num) le_rfl (by norm_num)) jq2_check (by norm_num) hl hg.1 hg.2
  rw [hc, mono_unit]
  unfold Pressure.Q Pressure.C Pressure.column Pressure.coeff
  have hn : coords d (jets d) 2 l = d.profiles.n := rfl
  have hk : key 1 0 = Finsupp.single 0 (2 - 1 - 0) + Finsupp.single 1 0 := rfl
  rw [hn, hk]
  push_cast
  ring

theorem c32_before (d : PressureData) (l : ℝ) :
    Pressure.C d 3 2 l =
      Pressure.coeff (Pressure.terminal d (Pressure.beforeFree d 3 (Pressure.shape d 2)) 3) 0 2 l := by
  have hX := ueqT_advance d 3 (Pressure.shape d 2)
  have hu := ueq_Pu (d := d) (hX.mono (show 2 + 1 ≤ 3 by decide))
  have hv := ueq_Pv (d := d) (hX.mono (show 2 + 1 ≤ 3 by decide))
  have hs : Pressure.shape d 3 = Pressure.advance d 3 (Pressure.shape d 2) := rfl
  unfold Pressure.C Pressure.column
  rw [hs, show 3 - 1 - 2 = 0 by decide, coeff_terminal_zero, coeff_terminal_zero]
  simp only [Pressure.coeff]
  rw [hu _ (by simp), hv _ (by simp)]

theorem jc32_val (h : FixedK d J k) (l : ℝ) (hl : l ∈ J) :
    val (coords d (jets d)) l jc32 = 24 * Pressure.C d 3 2 l := by
  have hi := jet_ins_ok h (n := 3) (by decide) (by decide)
  have hg := hi.env.guards l hl
  have hn : 3 + 2 ≤ B := by decide
  have hx : RepT (coords d (jets d)) J B (Pressure.shape d 2) jx :=
    repT_eqv hi.env.guards (rep_shape hi hn 2 (by decide)) jx_check
  have hb : RepT (coords d (jets d)) J B (Pressure.beforeFree d 3 (Pressure.shape d 2)) jbf :=
    rep_bf_split hi hx le_rfl (by decide) hn jtt_check ja_check jb_check
  have hc := finalCheck_sound
    (rep_terminal hi (hb.mono (by decide)) le_rfl (by decide)) jc32_check (by decide) hl hg.1 hg.2
  rw [hc, mono_zero, c32_before]
  unfold Pressure.coeff
  have hk : key 0 2 = Finsupp.single 0 0 + Finsupp.single 1 2 := rfl
  rw [hk]
  push_cast
  ring

end QS.Quartic.Tables
