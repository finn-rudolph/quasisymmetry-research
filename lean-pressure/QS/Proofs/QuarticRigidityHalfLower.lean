module

public import QS.Proofs.QuarticRigidityHalfBasis
public import QS.Proofs.QuarticRigidityRecurrence

/-! Assembly of the six unforced rows at half speed. -/

public section

namespace QS.Quartic.Ellipse.Half

open QS.Cert PressureInput Tables

variable {d : PressureData} {J : Set ℝ} {A ω l₀ : ℝ}

theorem stage2 (h : ConicInput d J (↑(2 : ℕ)) A ω l₀) :
    RepT (vars d A ω) J B (Pressure.shape d 2) x2 :=
  second h x2_check

theorem stage3 (h : ConicInput d J (↑(2 : ℕ)) A ω l₀) :
    Three d J A ω x3 pu3 pv3 :=
  third h (stage2 h) t3_check a3_check b3_check x3_check pu3_check pv3_check

theorem stage4 (h : ConicInput d J (↑(2 : ℕ)) A ω l₀) :
    Ready d J A ω 4 x4 xw := by
  have hi := input_ok h (n := 4) (by decide) (by decide)
  have ht := stage3 h
  have he : Rep (vars d A ω) J (3+1) (Pressure.euler d (Pressure.shape d 3))
      (addO (shiftUO pu3) (shiftVO pv3)) := rep_add (rep_shiftU ht.pu) (rep_shiftV ht.pv)
  have htt : Rep (vars d A ω) J B (Pressure.scalar (1 / ((4 : ℕ) : ℝ)) *
      Pressure.degreePart (Pressure.euler d (Pressure.shape d 3)) 4) t4 :=
    rep_mul (rep_scalar_inv (by decide)) (rep_hc (n' := B) he le_rfl)
  have ha : GoodA (vars d A ω) J d 4 y4 a4 :=
    goodA hi (by decide) (t := y4) (l := dl) (w := dw)
      (triple_check dlN_check dlL_check dlT_check)
      (triple_check dwN_check dwL_check dwT_check) a4_check
  have hb : GoodB (vars d A ω) J d 4 z4 b4 :=
    goodB hi (by decide) (by decide) dl3_check j4_check b4_check
  have hx : RepT (vars d A ω) J B (Pressure.beforeFree d 4 (Pressure.shape d 3)) bf4 :=
    rep_beforeAB ht.shape htt ha hb
  exact ready h (y := fw) (u := fu22) (v := fv31) (f := f4) (n := xwN) (b := xwL)
    hi (by decide) (by decide) hx fwN_check fwL_check fwT_check fu22_check fv31_check f4_check
    xwN_check xwL_check rfl

theorem lower (hc : ConicInput d J 2 A ω l₀) : RawHalf.Lower d J A ω := by
  have h : ConicInput d J (↑(2 : ℕ)) A ω l₀ := by simpa using hc
  have h2 := input_ok h (n := 2) (by decide) (by decide)
  have ht2 := rep_terminal h2 ((stage2 h).mono (by decide)) le_rfl (by decide)
  have h3 := stage3 h
  have ht3 := rep_termOf (m := 3) h3.pu h3.pv (by decide)
  have hi := input_ok h (n := 4) (by decide) (by decide)
  have h4 := stage4 h
  have hx := h4.shape.mono (m := 4+1) (by decide)
  have r0 := rep_curl (i := 3) (j := 0) hi hx h4.W (by decide) xu31_check xv40_check
  have r2 := rep_curl (i := 1) (j := 2) hi hx h4.W (by decide) xu13_check xv22_check
  have r3 := rep_curl (i := 0) (j := 3) hi hx h4.W (by decide) xu04_check xv13_check
  exact ⟨qsmall h (by decide) ht2 jetQ2_check transferQ2,
    csmall h (i := 2) (by decide) ht3 jetC32_check transferC32,
    qsmall h (by decide) ht3 jetQ3_check transferQ3,
    clarge h (i := 2) (m := 4) r2 jetC42_check transferC42,
    clarge h (i := 3) (m := 4) r3 jetC43_check transferC43,
    qlarge h (m := 4) (by decide) r0 jetQ4_check transferQ4⟩

end QS.Quartic.Ellipse.Half
