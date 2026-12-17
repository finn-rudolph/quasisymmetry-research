module

public import QS.Proofs.QuarticExampleLower
public import QS.Proofs.QuarticRigidityHalfBasis

/-! The half-speed analogue of QuarticExample.Lower.lower. Assemble the
existing half-speed checks on the weaker hypotheses of the examples,
before imposing any row equations. The fourth stage uses the separately
checked longitudinal and Jacobian terms of QuarticRigidityHalfLower. -/

public section

namespace QS.QuarticExample.Lower

open QS.Cert PressureInput Quartic Quartic.Tables Quartic.Ellipse Quartic.Ellipse.Half

variable {d : PressureData} {J : Set ℝ} {A w l₀ : ℝ}

private theorem halfShape2 (h : Given d J (↑(2 : ℕ)) A w l₀) :
    RepT (vars d A w) J B (Pressure.shape d 2) x2 := by
  have hi := input_ok h (n := 2) (by decide) (by decide)
  have hb := rep_bf hi (rep_leading hi) le_rfl (by decide) (by decide)
  have hf := rep_pivot h (rep_terminal hi (hb.mono (by decide)) le_rfl (by decide)) (by decide) (by decide)
  exact repT_eqv hi.env.guards (rep_advance hb hf) x2_check

private theorem halfShape3 (h : Given d J (↑(2 : ℕ)) A w l₀) :
    Three d J A w x3 pu3 pv3 := by
  have hi := input_ok h (n := 3) (by decide) (by decide)
  have hg := hi.env.guards
  have hf := rep_bf_split hi (halfShape2 h) le_rfl (by decide) (by decide) t3_check a3_check b3_check
  have hp := rep_pivot h (rep_terminal hi (hf.mono (by decide)) le_rfl (by decide)) (by decide) (by decide)
  have h3 : RepT (vars d A w) J B (Pressure.shape d 3) x3 :=
    repT_eqv hg (rep_advance hf hp) x3_check
  exact ⟨h3, rep_eqv hg (rep_Pu hi (h3.mono (by decide))) pu3_check,
    rep_eqv hg (rep_Pv hi (h3.mono (by decide))) pv3_check⟩

private theorem halfShape4 (h : Given d J (↑(2 : ℕ)) A w l₀) (h3 : Three d J A w x3 pu3 pv3) :
    Ready d J A w 4 x4 xw := by
  have hi := input_ok h (n := 4) (by decide) (by decide)
  have he : Rep (vars d A w) J (3+1) (Pressure.euler d (Pressure.shape d 3))
      (addO (shiftUO pu3) (shiftVO pv3)) := rep_add (rep_shiftU h3.pu) (rep_shiftV h3.pv)
  have htt : Rep (vars d A w) J B (Pressure.scalar (1 / ((4 : ℕ) : ℝ)) *
      Pressure.degreePart (Pressure.euler d (Pressure.shape d 3)) 4) t4 :=
    rep_mul (rep_scalar_inv (by decide)) (rep_hc (n' := B) he le_rfl)
  have ha : GoodA (vars d A w) J d 4 y4 a4 :=
    goodA hi (by decide) (t := y4) (l := dl) (w := dw)
      (triple_check dlN_check dlL_check dlT_check)
      (triple_check dwN_check dwL_check dwT_check) a4_check
  have hb : GoodB (vars d A w) J d 4 z4 b4 :=
    goodB hi (by decide) (by decide) dl3_check j4_check b4_check
  have hx : RepT (vars d A w) J B (Pressure.beforeFree d 4 (Pressure.shape d 3)) bf4 :=
    rep_beforeAB h3.shape htt ha hb
  have hg := hi.env.guards
  have hw := rep_wP hi (hx.mono (by decide))
  have hw' : RepT (vars d A w) J 4 (Pressure.W d (Pressure.beforeFree d 4 (Pressure.shape d 3))) fw :=
    ⟨rep_eqv hg hw.1 fwN_check, rep_eqv hg hw.2.1 fwL_check, rep_eqv hg hw.2.2 fwT_check⟩
  have hrow := rep_curl (i := 2) (j := 1) hi (hx.mono (by decide)) hw' (by decide)
    fu22_check fv31_check
  have hr : RepT (vars d A w) J B (Pressure.shape d 4) x4 :=
    rep_advance hx (rep_free_column h hrow f4_check (by decide))
  have hy := rep_wP hi (hr.mono (by decide))
  exact ⟨hr, rep_eqv hg hy.1 xwN_check, rep_eqv hg hy.2.1 xwL_check,
    rep_eqv hg hy.2.2 (by rw [x4, wt_eq]; exact fwT_check)⟩

/-- All six half-speed formulas without any prior row vanishing. -/
theorem half (hc : Given d J 2 A w l₀) : RawHalf.Lower d J A w := by
  have h : Given d J (↑(2 : ℕ)) A w l₀ := by simpa using hc
  have h2 := input_ok h (n := 2) (by decide) (by decide)
  have ht2 := rep_terminal h2 ((halfShape2 h).mono (by decide)) le_rfl (by decide)
  have h3 := halfShape3 h
  have ht3 := rep_termOf (m := 3) h3.pu h3.pv (by decide)
  have hi := input_ok h (n := 4) (by decide) (by decide)
  have h4 := halfShape4 h h3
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

end QS.QuarticExample.Lower
