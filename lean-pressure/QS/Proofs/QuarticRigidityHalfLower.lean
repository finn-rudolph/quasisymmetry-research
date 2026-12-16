module

public import QS.Data.QuarticRigidityHalfBasis
public import QS.Proofs.QuarticRigidityRecurrence

/-! Assembly of the six unforced rows at half speed. -/

public section

namespace QS.Quartic.Ellipse.Half

open QS.Cert PressureInput Tables

variable {d : PressureData} {J : Set ℝ} {A ω l₀ : ℝ}

theorem lower (hc : ConicInput d J 2 A ω l₀) : RawHalf.Lower d J A ω := by
  have h : ConicInput d J (↑(2 : ℕ)) A ω l₀ := by simpa using hc
  have t2 := rep_terminal (input_ok h (n := 2) (by decide) (by decide))
    ((two_ok h).mono (by decide)) le_rfl (by decide)
  have t3 := rep_terminal (input_ok h (n := 3) (by decide) (by decide))
    ((three_ok h).mono (by decide)) le_rfl (by decide)
  have t4 := rep_terminal (input_ok h (n := 4) (by decide) (by decide))
    ((four_ok h).mono (by decide)) le_rfl (by decide)
  obtain ⟨hq3,hc32⟩ := Bool.and_eq_true_iff.mp checks3
  obtain ⟨h4,hc43⟩ := Bool.and_eq_true_iff.mp checks4
  obtain ⟨hq4,hc42⟩ := Bool.and_eq_true_iff.mp h4
  exact ⟨q_direct (L := 1) h (by decide) (by decide) t2 checks2 transferQ2,
    c_direct (i := 2) (L := 1) h (by decide) (by decide) t3 hc32 transferC32,
    q_direct (L := 1) h (by decide) (by decide) t3 hq3 transferQ3,
    c_direct (i := 2) (L := 5) h (by decide) (by decide) t4 hc42 transferC42,
    c_direct (i := 3) (L := 5) h (by decide) (by decide) t4 hc43 transferC43,
    q_direct (L := 5) h (by decide) (by decide) t4 hq4 transferQ4⟩

end QS.Quartic.Ellipse.Half
