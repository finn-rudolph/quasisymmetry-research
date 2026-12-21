module

public import QS.Proofs.QuarticRigidityFullLower
public import QS.Proofs.QuarticExampleInputs
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Sufficiency of the six raw row identities. The obstruction uses
`Quartic.ConicInput`, which already includes P5. Here we need the formulas
*before* imposing P5. Reuse the pre-obstruction checks and their table
semantics. The chart and input proofs live in QuarticExampleInputs.
There is no new coefficient data and no degree-five calculation. -/

public section

namespace QS.QuarticExample.Lower

open QS.Cert PressureInput PressureQuartic Quartic Quartic.Tables Quartic.Ellipse

variable {d : PressureData} {J : Set ℝ} {A w l₀ : ℝ}

section Chart

variable {a : ℝ}

private theorem eval_face (h : Given d J a A w l₀) {l : ℝ} (hl : l ∈ J) :
    val (vars d A w) l face = 0 := by
  simp only [val, face, eval_cons, eval_nil,
    show 2 = (256 : ℕ) ^ 0 + 256 ^ 0 by decide,
    mono_add_unit _ (256 ^ 0) 0 (by decide), mono_add_unit _ (256 ^ 1) 1 (by decide),
    mono_add_unit _ (256 ^ 6) 6 (by decide), mono_unit]
  change (↑(1 : ℤ)) * (d.k l * d.k l) + (↑(1 : ℤ) * ((d.k l)⁻¹ * (d.k l)⁻¹) +
    (↑(-2 : ℤ) * A + (↑(1 : ℤ) * (z d w l * z d w l) + 0))) = 0
  push_cast
  linear_combination relation h hl

/-- Recover the row polynomial in (K, η) from the chart calculation by
clearing K¹⁰ and reducing along z² + k² + k⁻² = 2A. -/
private theorem transfer_sound (h : Given d J a A w l₀) {p j q : CPoly} {L D : ℕ} {F : ℝ → ℝ}
    (ht : transfer p j q L = true) (hL : L ≠ 0)
    (hj : ∀ l ∈ J, val (vars d A w) l j = (D : ℝ) * L * F l) :
    Raw.Formula d J A w D p F := by
  intro l hl
  simp only [transfer, Bool.and_eq_true] at ht
  obtain ⟨⟨⟨h1,h2⟩,h3⟩,h4⟩ := ht
  have hr := val_redP ((env h).guards l hl)
    (addP (mulP face q) (addP (shiftP L 0 (recode p)) (negP (mulP [(1, 20)] j))))
  rw [isNil_eq_true h4] at hr
  have hk : val (vars d A w) l [(1, 20)] = (d.k l) ^ 20 := by
    have hm := (RowLiftAlt.mono_add_units (fun i => vars d A w i l) (i := 0)
      20 0 (by decide)).1
    simpa only [val, eval_cons, eval_nil, Int.cast_one, one_mul, add_zero,
      pow_zero, mul_one, zero_add, mono_zero, show vars d A w 0 l = d.k l from rfl] using hm
  have hs := val_shiftP (x := vars d A w) (l := l) L (recode p)
  rw [eval_code d A w l p h1] at hs
  have hz := eval_face h hl
  have hj' := hj l hl
  unfold val at hr hs hz hk hj'
  rw [eval_nil, eval_addP, eval_addP, eval_negP, eval_mulP _ _ _ h2, eval_mulP _ _ _ h3,
    hk, hs, hz, hj'] at hr
  apply mul_left_cancel₀ (show (L : ℝ) ≠ 0 by exact_mod_cast hL)
  push_cast at hr
  unfold PressureData.kSq
  linear_combination -hr

end Chart

variable {a n : ℕ}

theorem rep_pivot (h : Given d J a A w l₀) {m : ℕ} {Y : Pressure.Triple} {tt : OTab}
    (ht : Rep (vars d A w) J n (Pressure.terminal d Y m) tt)
    (hk : m - 1 - 1 + 1 ≤ n) (hm : 2 ≤ m) :
    Rep (vars d A w) J B (Pressure.axial (Pressure.free d m Y)) (pivot a m tt) := by
  rw [free_eq, Pressure.axial, map_mul]
  refine rep_mulR (env h).guards (rep_axial fun l hl => ?_) (rep_coeff ht hk)
  simp only [val, eval_cons, eval_nil, add_zero,
    mono_add_unit _ (256 ^ 1) 3 (by decide), mono_unit, Int.cast_natCast]
  have hn := h.conic.2.2.2.1
  have hw := h.conic.2.2.1
  have ha : (a : ℝ) ≠ 0 := left_ne_zero_of_mul (hn ▸ h.regular.transverse)
  have hl' : (d.k l) ≠ 0 := (h.regular.positive l hl).ne'
  have h1 : ((m - 1 : ℕ) : ℝ) ≠ 0 := by exact_mod_cast (show m - 1 ≠ 0 by omega)
  have h2 : (m : ℝ) ≠ 0 := by exact_mod_cast (show m ≠ 0 by omega)
  change _ = (↑(m + 1 : ℕ) : ℝ) * ((d.k l)⁻¹ * w⁻¹)
  rw [hn, Nat.cast_mul, Nat.cast_mul, Nat.cast_mul]
  field_simp

theorem rep_free_column {m : ℕ} {X : Pressure.Triple} {r : OTab} (h : Given d J a A w l₀)
    (hr : Rep (vars d A w) J B (Pressure.axial fun l => ((m : ℝ)+1) *
      Pressure.coeff (Pressure.terminal d X m) (m-1-1) 1 l) r) {f : OTab}
    (hf : eqvO (mulO B (cstO (a*m*(m-1)) [(1, 256^1+256^3)]) r) f = true) (hm : 2 ≤ m) :
    Rep (vars d A w) J B (Pressure.axial (Pressure.free d m X)) f := by
  have e : Pressure.free d m X =
      (fun l => ((m : ℝ) * ((m : ℝ)-1) * d.profiles.n * d.k l)⁻¹) *
      (fun l => ((m : ℝ)+1) * Pressure.coeff (Pressure.terminal d X m) (m-1-1) 1 l) := by
    funext l
    rw [Pi.mul_apply, mul_comm, ← div_eq_mul_inv]
    rfl
  rw [e, Pressure.axial, map_mul]
  refine rep_eqv (env h).guards (rep_mul (rep_axial fun l hl => ?_) hr) hf
  simp only [val, eval_cons, eval_nil, add_zero, mono_add_unit _ (256^1) 3 (by decide),
    mono_unit, Int.cast_one, one_mul]
  have hn := h.conic.2.2.2.1
  have hw := h.conic.2.2.1
  have ha : (a : ℝ) ≠ 0 := left_ne_zero_of_mul (hn ▸ h.regular.transverse)
  have hk := (h.regular.positive l hl).ne'
  have h1 : (m : ℝ) - 1 ≠ 0 := by exact sub_ne_zero.mpr (by exact_mod_cast (show m ≠ 1 by omega))
  have h2 : (m : ℝ) ≠ 0 := by exact_mod_cast (show m ≠ 0 by omega)
  change _ = (d.k l)⁻¹ * w⁻¹
  rw [hn, Nat.cast_mul, Nat.cast_mul, Nat.cast_sub (by omega), Nat.cast_one]
  field_simp

variable {p q j : CPoly} {m i : ℕ} {t : OTab}

/- Read any terminal column with the same scale in its jet and transfer.
Degree four uses scale five, while the two smaller degrees use one. -/

theorem q_row {L : ℕ} (h : Given d J a A w l₀) (hm : 2 ≤ m) (hL : L ≠ 0)
    (ht : Rep (vars d A w) J m (Pressure.terminal d (Pressure.shape d m) m) t)
    (hj : finalCheck 64 64 j (↑(2160*L*a*(m-1) : ℕ)) (256^2) (m-1) 0 t = true)
    (hp : transfer p j q L = true) : Raw.Formula d J A w 2160 p (Pressure.Q d m) := by
  apply transfer_sound h hp hL
  intro l hl
  have hg := (env h).guards l hl
  have hv := finalCheck_sound ht hj (by omega) hl hg.1 hg.2
  rw [mono_unit] at hv
  change _ = _ * w * Pressure.C d m 0 l at hv
  rw [hv, Pressure.Q, h.conic.2.2.2.1]
  push_cast [Nat.cast_sub (show 1 ≤ m by omega)]
  ring

theorem c_row {L : ℕ} (h : Given d J a A w l₀) (hi : i < m) (hL : L ≠ 0)
    (ht : Rep (vars d A w) J m (Pressure.terminal d (Pressure.shape d m) m) t)
    (hj : finalCheck 64 64 j (↑(2160*L : ℕ)) 0 (m-1-i) i t = true)
    (hp : transfer p j q L = true) : Raw.Formula d J A w 2160 p (Pressure.C d m i) := by
  apply transfer_sound h hp hL
  intro l hl
  have hg := (env h).guards l hl
  have hv := finalCheck_sound ht hj (by omega) hl hg.1 hg.2
  rw [mono_zero] at hv
  change _ = _ * (1 : ℝ) * Pressure.C d m i l at hv
  rw [hv]
  push_cast
  ring

theorem qsmall (h : Given d J a A w l₀) (hm : 2 ≤ m)
    (ht : Rep (vars d A w) J m (Pressure.terminal d (Pressure.shape d m) m) t)
    (hj : finalCheck 64 64 j (↑(2160*a*(m-1) : ℕ)) (256^2) (m-1) 0 t = true)
    (hp : transfer p j q 1 = true) : Raw.Formula d J A w 2160 p (Pressure.Q d m) :=
  q_row (L := 1) h hm (by decide) ht hj hp

theorem csmall (h : Given d J a A w l₀) (hi : i < m)
    (ht : Rep (vars d A w) J m (Pressure.terminal d (Pressure.shape d m) m) t)
    (hj : finalCheck 64 64 j 2160 0 (m-1-i) i t = true)
    (hp : transfer p j q 1 = true) : Raw.Formula d J A w 2160 p (Pressure.C d m i) :=
  c_row (L := 1) h hi (by decide) ht hj hp

theorem qlarge (h : Given d J a A w l₀) (hm : 2 ≤ m)
    (ht : Rep (vars d A w) J B (Pressure.axial fun l => ((m : ℝ)+1) *
      Pressure.coeff (Pressure.terminal d (Pressure.shape d m) m) (m-1) 0 l) t)
    (hj : finalCheck 64 64 j (↑(2160*a*(m-1) : ℕ)) (256^2) 0 0 t = true)
    (hp : transfer p j q (m+1) = true) : Raw.Formula d J A w 2160 p (Pressure.Q d m) := by
  apply transfer_sound h hp (by omega)
  intro l hl
  have hv := axial_val ht hj hl (env h).guards
  rw [mono_unit] at hv
  change _ = _ * w * (((m : ℝ)+1) * Pressure.C d m 0 l) at hv
  rw [hv, Pressure.Q, h.conic.2.2.2.1]
  push_cast [Nat.cast_sub (show 1 ≤ m by omega)]
  ring

theorem clarge (h : Given d J a A w l₀)
    (ht : Rep (vars d A w) J B (Pressure.axial fun l => ((m : ℝ)+1) *
      Pressure.coeff (Pressure.terminal d (Pressure.shape d m) m) (m-1-i) i l) t)
    (hj : finalCheck 64 64 j 2160 0 0 0 t = true)
    (hp : transfer p j q (m+1) = true) : Raw.Formula d J A w 2160 p (Pressure.C d m i) := by
  apply transfer_sound h hp (by omega)
  intro l hl
  have hv := axial_val ht hj hl (env h).guards
  rw [mono_zero] at hv
  change _ = _ * (1 : ℝ) * (((m : ℝ)+1) * Pressure.C d m i l) at hv
  rw [hv]
  push_cast
  ring

open QS.Quartic.Ellipse.Full

private theorem advance_given (h : Given d J a A w l₀)
    {X : Pressure.Triple} {z : TTab} (hm : 2 ≤ m) (hm4 : m ≤ 4)
    (ht : RepT (vars d A w) J B X z) :
    RepT (vars d A w) J B (Pressure.advance d m X) (step a m (input a m) z) := by
  have hi := input_ok h (n := m) (by omega) hm4
  have hn : m+2 ≤ B := by unfold B; omega
  have hb := rep_bf hi ht le_rfl (by omega) hn
  have hp := rep_terminal hi (hb.mono (by omega)) le_rfl (by omega)
  exact rep_advance hb (rep_pivot h hp (by omega) hm)

/-- The three terminal tables represent the actual recurrence for either
speed before any of the six rows are assumed to vanish. -/
theorem terminals (h : Given d J a A w l₀) :
    Rep (vars d A w) J 2 (Pressure.terminal d (Pressure.shape d 2) 2)
      (terminalO 2 (input a 2) (two a) 2) ∧
    Rep (vars d A w) J 3 (Pressure.terminal d (Pressure.shape d 3) 3)
      (terminalO 3 (input a 3) (three a) 3) ∧
    Rep (vars d A w) J 4 (Pressure.terminal d (Pressure.shape d 4) 4)
      (terminalO 4 (input a 4) (four a) 4) := by
  have i2 := input_ok h (n := 2) (by decide) (by decide)
  have i3 := input_ok h (n := 3) (by decide) (by decide)
  have i4 := input_ok h (n := 4) (by decide) (by decide)
  have s2 : RepT (vars d A w) J B (Pressure.shape d 2) (two a) :=
    advance_given (m := 2) h (by decide) (by decide) (rep_leading i2)
  have s3 : RepT (vars d A w) J B (Pressure.shape d 3) (three a) :=
    advance_given (m := 3) h (by decide) (by decide) s2
  have s4 : RepT (vars d A w) J B (Pressure.shape d 4) (four a) :=
    advance_given (m := 4) h (by decide) (by decide) s3
  exact ⟨rep_terminal i2 (s2.mono (by decide)) le_rfl (by decide),
    rep_terminal i3 (s3.mono (by decide)) le_rfl (by decide),
    rep_terminal i4 (s4.mono (by decide)) le_rfl (by decide)⟩

/-- All six full-speed formulas without any prior row vanishing. -/
theorem lower (hc : Given d J 1 A w l₀) : RawFull.Lower d J A w := by
  have h : Given d J (↑(1 : ℕ)) A w l₀ := by simpa using hc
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
