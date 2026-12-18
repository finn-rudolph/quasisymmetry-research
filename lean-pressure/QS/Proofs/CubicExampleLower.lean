module

public import QS.Proofs.QuarticExampleLower
public import QS.Data.QuarticRigidityHalfBasis

/-! The half-speed example uses the same terminal tables as the full-speed
example, specialized to n = 2ω. The grouped checks and transfers come from
QuarticRigidityHalfLowerJets and QuarticRigidityHalfBasis. -/

public section

namespace QS.QuarticExample.Lower

open QS.Cert PressureInput Quartic Quartic.Tables Quartic.Ellipse Quartic.Ellipse.Half

variable {d : PressureData} {J : Set ℝ} {A w l₀ : ℝ}

/-- All six half-speed formulas without any prior row vanishing. -/
theorem half (hc : Given d J 2 A w l₀) : RawHalf.Lower d J A w := by
  have h : Given d J (↑(2 : ℕ)) A w l₀ := by simpa using hc
  obtain ⟨t2,t3,t4⟩ := terminals h
  obtain ⟨hq3,hc32⟩ := Bool.and_eq_true_iff.mp checks3
  obtain ⟨h4,hc43⟩ := Bool.and_eq_true_iff.mp checks4
  obtain ⟨hq4,hc42⟩ := Bool.and_eq_true_iff.mp h4
  exact ⟨qsmall h (by decide) t2 checks2 transferQ2,
    csmall h (i := 2) (by decide) t3 hc32 transferC32,
    qsmall h (by decide) t3 hq3 transferQ3,
    c_row (i := 2) (L := 5) h (by decide) (by decide) t4 hc42 transferC42,
    c_row (i := 3) (L := 5) h (by decide) (by decide) t4 hc43 transferC43,
    q_row (L := 5) h (by decide) (by decide) t4 hq4 transferQ4⟩

end QS.QuarticExample.Lower
