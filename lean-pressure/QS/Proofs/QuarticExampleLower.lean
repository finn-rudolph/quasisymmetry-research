module

public import QS.Proofs.QuarticRigidityFullLower
import QS.Lib.PressureRowModelVars
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Sufficiency of the six raw row identities. The obstruction uses
`Quartic.ConicInput`, which already includes P5. Here we need the formulas
*before* imposing P5. Reuse the pre-obstruction checks and their table
semantics. The links below specialize QuarticRigidity{Chart, Inputs,
Columns, Recode, Recurrence, FullLower} at de5c5a2 to the smaller premise.
There is no new coefficient data and no degree-five calculation. -/

public section

namespace QS.QuarticExample.Lower

open QS.Cert PressureInput PressureQuartic Quartic Quartic.Tables Quartic.Ellipse
open scoped ContDiff

/-- Hypotheses for computing the rows. Only pairs of degrees at most
three enter, so the two quartic pairs are entirely free. -/
structure Given (d : PressureData) (J : Set ℝ) (a A w l₀ : ℝ) : Prop where
  regular : d.RegularOn J
  particular : d.ParticularThrough J 3
  conic : d.HasConicOn J a A w l₀

variable {d : PressureData} {J : Set ℝ} {A w l₀ : ℝ}

section Chart

variable {a : ℝ}

/- The three moving variables of the differential chart are k, 1/k and
z = -k'/w. Derive their rates using the oscillator in (K-A, kz). This
avoids dividing by k' at a turn. -/

private theorem relation (h : Given d J a A w l₀) {l : ℝ} (hl : l ∈ J) :
    z d w l ^ 2 + d.k l ^ 2 + (d.k l)⁻¹ ^ 2 = 2 * A := by
  have hs := (orbit h.regular h.conic).sq hl
  rw [eta_eq, mul_pow, PressureData.kSq] at hs
  have hk := (h.regular.positive l hl).ne'
  field_simp
  linear_combination hs

private theorem z_smooth (h : Given d J a A w l₀) : ContDiffOn ℝ ∞ (z d w) J :=
  (PressureRowModel.contDiffOn_iterate_deriv h.regular.isOpen h.regular.curvature 1).neg.div_const w

private theorem dz (h : Given d J a A w l₀) {l : ℝ} (hl : l ∈ J) :
    deriv (z d w) l = w * (d.k l - (d.k l)⁻¹ ^ 3) := by
  have hk := ((h.regular.curvature.differentiableOn (by simp)) l hl).differentiableAt
    (h.regular.isOpen.mem_nhds hl)
  have hz := (((z_smooth h).differentiableOn (by simp)) l hl).differentiableAt
    (h.regular.isOpen.mem_nhds hl)
  have he := ((orbit h.regular h.conic).spin l hl).2
  rw [show η d w = fun l => d.k l * z d w l from funext (eta_eq d w)] at he
  have hder := (hk.hasDerivAt.mul hz.hasDerivAt).unique he
  rw [dk d h.conic.2.2.1, ξ, PressureData.kSq] at hder
  have hp := (h.regular.positive l hl).ne'
  apply mul_left_cancel₀ hp
  calc
    _ = 2 * w * (d.k l ^ 2 - A) + w * z d w l ^ 2 := by linear_combination hder
    _ = d.k l * (w * (d.k l ^ 2 - (d.k l)⁻¹ ^ 2) / d.k l) := by
      rw [mul_div_cancel₀ _ hp]
      linear_combination w * relation h hl
    _ = _ := by field_simp

private theorem env (h : Given d J a A w l₀) : Env (vars d A w) J rates consts where
  isOpen := h.regular.isOpen
  smooth := by
    intro i
    by_cases hi : i = 0
    · subst i; exact h.regular.curvature
    by_cases hj : i = 1
    · subst i; exact h.regular.curvature.inv fun l hl => (h.regular.positive l hl).ne'
    by_cases hz : i = 6
    · subst i; exact z_smooth h
    unfold vars
    simp only [hi, hj, hz, ite_false]
    exact contDiffOn_const
  rates := by
    intro c hc l hl
    have h0 : vars d A w 0 l = d.k l := rfl
    have h1 : vars d A w 1 l = (d.k l)⁻¹ := rfl
    have h2 : vars d A w 2 l = w := rfl
    have h6 : vars d A w 6 l = z d w l := rfl
    simp only [rates, List.mem_cons, List.not_mem_nil, or_false] at hc
    rcases hc with rfl | rfl | rfl
    · simp only [val, eval_cons, eval_nil, mono_add_unit _ (256 ^ 2) 6 (by decide),
        mono_unit, h2, h6, Int.cast_neg, Int.cast_one, neg_one_mul, add_zero]
      exact dk d h.conic.2.2.1 l
    · simp only [val, eval_cons, eval_nil, mono_add_unit _ (256 ^ 1 + 256 ^ 1 + 256 ^ 2) 6 (by decide),
        mono_add_unit _ (256 ^ 1 + 256 ^ 1) 2 (by decide), mono_add_unit _ (256 ^ 1) 1 (by decide),
        mono_unit, h1, h2, h6, Int.cast_one, one_mul, add_zero]
      have hk := ((h.regular.curvature.differentiableOn (by simp)) l hl).differentiableAt
        (h.regular.isOpen.mem_nhds hl)
      change deriv (d.k)⁻¹ l = _
      rw [(hk.hasDerivAt.inv (h.regular.positive l hl).ne').deriv, dk d h.conic.2.2.1]
      simp only [div_eq_mul_inv, ← inv_pow]
      ring
    · simp only [val, eval_cons, eval_nil, mono_add_unit _ (256 ^ 0) 2 (by decide),
        mono_add_unit _ (256 ^ 1 + 256 ^ 1 + 256 ^ 1) 2 (by decide),
        mono_add_unit _ (256 ^ 1 + 256 ^ 1) 1 (by decide), mono_add_unit _ (256 ^ 1) 1 (by decide),
        mono_unit, h0, h1, h2, Int.cast_neg, Int.cast_one, one_mul, neg_one_mul, add_zero]
      change deriv (z d w) l = _
      rw [dz h hl]
      ring
  consts := by
    intro i hi l hl
    simp only [consts, List.mem_append, List.mem_cons, List.mem_map, List.not_mem_nil, or_false] at hi
    have hle : 2 ≤ i ∧ i ≠ 6 := by
      rcases hi with (rfl | rfl | rfl | rfl) | ⟨j, _, rfl⟩ <;> omega
    unfold vars
    simp only [show i ≠ 0 by omega, show i ≠ 1 by omega, hle.2, ite_false]
    exact deriv_const _ _
  guards := fun l hl => ⟨mul_inv_cancel₀ (h.regular.positive l hl).ne', mul_inv_cancel₀ h.conic.2.2.1⟩

private theorem rep_sig (h : Given d J a A w l₀) (m : ℕ) :
    Rep (vars d A w) J m (Pressure.axial d.σ) (cO sig) := by
  apply rep_axial
  intro l hl
  simp only [val, sig, eval_cons, eval_nil, mono_add_unit _ (256 ^ 1) 6 (by decide), mono_unit,
    Nat.cast_one, Int.cast_neg, Int.cast_one, neg_one_mul, one_mul, add_zero]
  change d.σ l = -((d.k l)⁻¹ * z d w l)
  rw [(h.conic.2.2.2.2 l hl).2.1, z]
  ring

private theorem rep_tau {b : ℕ} (h : Given d J b A w l₀) (m : ℕ) :
    Rep (vars d A w) J m (Pressure.axial d.τ) (tau b) := by
  have hb : b = 1 ∨ b = 2 := by exact_mod_cast h.conic.1
  have ht (l : ℝ) (hl : l ∈ J) := (h.conic.2.2.2.2 l hl).2.2
  rcases hb with rfl | rfl
  all_goals
    simp only [tau, cO]
    apply rep_axial
    intro l hl
    have h0 : vars d A w 0 l = d.k l := rfl
    have h1 : vars d A w 1 l = (d.k l)⁻¹ := rfl
    have h2 : vars d A w 2 l = w := rfl
    have h6 : vars d A w 6 l = z d w l := rfl
    have h12 : vars d A w 12 l = d.profiles.I₂ := rfl
  · simp only [val, eval_cons, eval_nil, mono_add_unit _ (256 ^ 1 + 256 ^ 1) 2 (by decide),
      mono_add_unit _ (256 ^ 1) 1 (by decide), mono_unit, h1, h2, h12,
      ht l hl, PressureData.kSq, div_eq_mul_inv, ← inv_pow]
    push_cast
    ring
  · simp only [val, eval_cons, eval_nil, mono_add_unit _ (256 ^ 1 + 256 ^ 1) 2 (by decide),
      mono_add_unit _ (256 ^ 1) 1 (by decide), mono_add_unit _ (256 ^ 0 + 256 ^ 0) 2 (by decide),
      mono_add_unit _ (256 ^ 0) 0 (by decide), mono_add_unit _ (256 ^ 2 + 256 ^ 6) 6 (by decide),
      mono_add_unit _ (256 ^ 2) 6 (by decide), mono_unit, h0, h1, h2, h6, h12,
      ht l hl, PressureData.kSq, div_eq_mul_inv, ← inv_pow]
    push_cast
    linear_combination w * relation h hl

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

private theorem data_ok (h : Given d J a A w l₀) : QInsOk (vars d A w) J d (data a) := by
  have h0 (j m : ℕ) (hj : j ≤ 3) (hs : TransportPairs.slot j m) (l : ℝ) (hl : l ∈ J) :
      d.modes.a j m l = val (vars d A w) l [] ∧ d.modes.b j m l = val (vars d A w) l [] := by
    simpa only [val, eval_nil] using h.particular j m hj hs l hl
  refine ⟨⟨fun i j _ hi l _ => b_value d A w i j (by omega) l, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_,
    fun j h1 h2 l hl => (h0 j j (by omega) ⟨h1, le_rfl, rfl⟩ l hl).1,
    fun j h1 h2 l hl => (h0 j j (by omega) ⟨h1, le_rfl, rfl⟩ l hl).2⟩,
    fun i j he l _ => b_value d A w i j (by omega) l, ?_,
    fun l hl => (h0 3 1 le_rfl (by unfold TransportPairs.slot; decide) l hl).1,
    fun l hl => (h0 3 1 le_rfl (by unfold TransportPairs.slot; decide) l hl).2,
    fun l hl => (h0 3 3 le_rfl (by unfold TransportPairs.slot; decide) l hl).1,
    fun l hl => (h0 3 3 le_rfl (by unfold TransportPairs.slot; decide) l hl).2⟩
  all_goals intro l _
  · simp only [data, val, eval_cons, eval_nil, mono_unit, Int.cast_natCast, add_zero]
    exact h.conic.2.2.2.1
  all_goals try (simp only [data, profiles, val_atom]; rfl)
  simp only [data, val, eval_cons, eval_nil, mono_add_unit _ (256 ^ 12) 14 (by decide), mono_unit]
  change _ = ((↑(2 : ℤ)) * (d.profiles.I₂ * d.profiles.j₂) + (↑(-1 : ℤ) * d.profiles.pp2 + 0))
  push_cast
  ring

private theorem rep_prefactor (h : Given d J a A w l₀) (hm : n ≤ B) :
    Rep (vars d A w) J n
      (Pressure.scalar (d.profiles.n⁻¹) - Pressure.scalar (d.profiles.j₂ / d.profiles.n ^ 2) * Pressure.q)
      (prefactor n a) := by
  have hn := h.conic.2.2.2.1
  have hw := h.conic.2.2.1
  have ha : (a : ℝ) ≠ 0 := left_ne_zero_of_mul (hn ▸ h.regular.transverse)
  refine rep_sub (rep_axial fun l _ => ?_) (rep_mul (rep_axial fun l _ => ?_) (rep_q hm))
  · rw [val_atom, hn]
    change _ = w⁻¹
    field_simp
  · simp only [val, eval_cons, eval_nil, mono_add_unit _ (256 ^ 3 + 256 ^ 3) 14 (by decide),
      mono_add_unit _ (256 ^ 3) 3 (by decide), mono_unit, Int.cast_one, one_mul, add_zero]
    change _ = w⁻¹ * w⁻¹ * d.profiles.j₂
    rw [hn]
    push_cast
    field_simp

private theorem radial_table (h : Given d J a A w l₀) :
    Rep (vars d A w) J 3 (Pressure.radial d) (radial a) := by
  have q := data_ok h
  exact rep_add (rep_through_low (rep_mul (rep_prefactor h (by decide)) (rep_angInv3 (rep_f3 q)))
    (by decide)) (rep_sum_Icc _ (trans4O (data a)) 1 3 fun _ _ => rep_trans4 q _ (by omega))

/-- The two conics share the sources of the first six rows. This and the
pivot and row lemmas also apply at a = 2 for the other witness of 22. -/
theorem input_ok (h : Given d J a A w l₀) (h1 : 1 ≤ n) (hn : n ≤ 4) :
    InsOk (vars d A w) J d n (input a n) := by
  have hq := data_ok h
  refine ⟨h1, env h, ?_, rep_tau h, rep_sig h, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro m
    exact rep_axial fun l hl => by rw [val_atom, Nat.cast_one, one_mul]; rfl
  · intro m
    exact rep_axial fun l hl => by rw [val_atom, Nat.cast_one, one_mul]; rfl
  · intro m
    apply rep_axial
    intro l _
    rw [val_atom]
    change (↑(2 : ℕ) : ℝ) * (1 / (2 * d.k l)) = (d.k l)⁻¹
    push_cast
    rw [one_div, mul_inv]
    ring
  · intro l _
    simp only [input, val, eval_cons, eval_nil, add_zero, Int.cast_one, one_mul]
    rw [mono_add_unit _ _ 4 (by decide), mono_unit, mul_comm]
    rfl
  all_goals dsimp only [input]
  · exact rep_density4 hq hn
  · exact rep_longitudinal4 hq hn
  · exact (radial_table h).mono (by omega)
  · exact rep_angular hq.P (by omega)
  · exact rep_speed hq.P (by unfold B; omega)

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

/- At m = 2,3 read the entire terminal. At m = 4 the checks give
individual curl entries with the factor m+1 still present. -/

theorem qsmall (h : Given d J a A w l₀) (hm : 2 ≤ m)
    (ht : Rep (vars d A w) J m (Pressure.terminal d (Pressure.shape d m) m) t)
    (hj : finalCheck 64 64 j (↑(2160*a*(m-1) : ℕ)) (256^2) (m-1) 0 t = true)
    (hp : transfer p j q 1 = true) : Raw.Formula d J A w 2160 p (Pressure.Q d m) := by
  apply transfer_sound h hp (by decide)
  intro l hl
  have hg := (env h).guards l hl
  have hv := finalCheck_sound ht hj (by omega) hl hg.1 hg.2
  rw [mono_unit] at hv
  change _ = _ * w * Pressure.C d m 0 l at hv
  rw [hv, Pressure.Q, h.conic.2.2.2.1]
  push_cast [Nat.cast_sub (show 1 ≤ m by omega)]
  ring

theorem csmall (h : Given d J a A w l₀) (hi : i < m)
    (ht : Rep (vars d A w) J m (Pressure.terminal d (Pressure.shape d m) m) t)
    (hj : finalCheck 64 64 j 2160 0 (m-1-i) i t = true)
    (hp : transfer p j q 1 = true) : Raw.Formula d J A w 2160 p (Pressure.C d m i) := by
  apply transfer_sound h hp (by decide)
  intro l hl
  have hg := (env h).guards l hl
  have hv := finalCheck_sound ht hj (by omega) hl hg.1 hg.2
  rw [mono_zero] at hv
  change _ = _ * (1 : ℝ) * Pressure.C d m i l at hv
  rw [hv]
  push_cast
  ring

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

private theorem shape2 (h : Given d J (↑(1 : ℕ)) A w l₀) :
    RepT (vars d A w) J B (Pressure.shape d 2) x2 := by
  have hi := input_ok h (n := 2) (by decide) (by decide)
  have hb := rep_bf hi (rep_leading hi) le_rfl (by decide) (by decide)
  have hf := rep_pivot h (rep_terminal hi (hb.mono (by decide)) le_rfl (by decide)) (by decide) (by decide)
  exact repT_eqv hi.env.guards (rep_advance hb hf) x2_check

private theorem shape3 (h : Given d J (↑(1 : ℕ)) A w l₀) :
    Three d J A w x3 pu3 pv3 := by
  have hi := input_ok h (n := 3) (by decide) (by decide)
  have hg := hi.env.guards
  have hf := rep_bf_split hi (shape2 h) le_rfl (by decide) (by decide) t3_check a3_check b3_check
  have hp := rep_pivot h (rep_terminal hi (hf.mono (by decide)) le_rfl (by decide)) (by decide) (by decide)
  have h3 : RepT (vars d A w) J B (Pressure.shape d 3) x3 :=
    repT_eqv hg (rep_advance hf hp) x3_check
  exact ⟨h3, rep_eqv hg (rep_Pu hi (h3.mono (by decide))) pu3_check,
    rep_eqv hg (rep_Pv hi (h3.mono (by decide))) pv3_check⟩

private theorem shape4 (h : Given d J (↑(1 : ℕ)) A w l₀) (h3 : Three d J A w x3 pu3 pv3) :
    Ready d J A w 4 x4 xw := by
  have hi := input_ok h (n := 4) (by decide) (by decide)
  have he : Rep (vars d A w) J 4 (Pressure.euler d (Pressure.shape d 3))
      (addO (shiftUO pu3) (shiftVO pv3)) := rep_add (rep_shiftU h3.pu) (rep_shiftV h3.pv)
  have hx : RepT (vars d A w) J B (Pressure.beforeFree d 4 (Pressure.shape d 3)) bf4 :=
    rep_beforeP hi h3.shape (by decide) (by decide)
      (rep_mul (rep_scalar_inv (by decide)) (rep_hc (n' := B) he le_rfl)) a4_check b4_check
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

/-- All six full-speed formulas without any prior row vanishing. -/
theorem lower (hc : Given d J 1 A w l₀) : RawFull.Lower d J A w := by
  have h : Given d J (↑(1 : ℕ)) A w l₀ := by simpa using hc
  have h2 := input_ok h (n := 2) (by decide) (by decide)
  have ht2 := rep_terminal h2 ((shape2 h).mono (by decide)) le_rfl (by decide)
  have h3 := shape3 h
  have ht3 := rep_termOf (m := 3) h3.pu h3.pv (by decide)
  have hi := input_ok h (n := 4) (by decide) (by decide)
  have h4 := shape4 h h3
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
