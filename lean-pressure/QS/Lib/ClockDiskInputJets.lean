module

public import QS.Lib.ClockDiskInputQ4
import Mathlib.Tactic.IntervalCases

/-! The variables for the two degree-five columns.

Keep the fifty Q₄ slots. Append the ninth and tenth arclength jets
of p and Y, then B₅₀ through B₀₅, I₆, the two quartic pairs and pp4.
Only the jets up to order nine need rates. The new waves occur in
the final radial term, too late to enter a differentiated shape. -/

@[expose] public section

namespace QS.PressurePlace.Quintic

open PressureInput PressureRowModel PressureQuartic Cert Quartic
open scoped ContDiff

noncomputable section

def jets (d : PressureData) (i : ℕ) : ℝ → ℝ :=
  if i < 50 then wide d i else
    match i with
    | 50 => deriv^[9] d.pD
    | 51 => deriv^[9] d.Yc
    | 52 => deriv^[10] d.pD
    | 53 => deriv^[10] d.Yc
    | 60 => fun _ => d.profiles.I₆
    | 61 => d.modes.a 4 2
    | 62 => d.modes.b 4 2
    | 63 => d.modes.a 4 4
    | 64 => d.modes.b 4 4
    | 65 => fun _ => d.profiles.pp4
    | _ => fun _ => d.profiles.b (59 - i) (i - 54)

def jetRates : List (ℕ × CPoly) := [(48, var 50), (49, var 51), (50, var 52), (51, var 53)]
def jetConsts : List ℕ := [54, 55, 56, 57, 58, 59, 60]

def params5 : PIns :=
  { params with b := fun i j => if i + j = 5 then var (54 + j) else params.b i j }

def profiles5 : QIns := { profiles with P := params5 }

variable {d : PressureData} {J : Set ℝ}

theorem agrees (d : PressureData) (i : ℕ) (hi : i < 50) : wide d i = jets d i := by
  unfold jets
  rw [ite_eq_left hi]

theorem agrees48 (d : PressureData) (i : ℕ) (hi : i < 48) : expanded d i = jets d i :=
  (wide_agrees d i hi).trans (agrees d i (by omega))

theorem smooth_jets (h : d.RegularOn J) (i : ℕ) : ContDiffOn ℝ ∞ (jets d i) J := by
  have h2 := h.modes 4 2 le_rfl (by unfold TransportPairs.slot; decide)
  have h4 := h.modes 4 4 le_rfl (by unfold TransportPairs.slot; decide)
  unfold jets
  split
  · exact smooth_wide h _
  split
  · exact contDiffOn_iterate_deriv h.isOpen (contDiffOn_pD h) _
  · exact contDiffOn_iterate_deriv h.isOpen (contDiffOn_Yc h) _
  · exact contDiffOn_iterate_deriv h.isOpen (contDiffOn_pD h) _
  · exact contDiffOn_iterate_deriv h.isOpen (contDiffOn_Yc h) _
  · exact contDiffOn_const
  · exact h2.1
  · exact h2.2.1
  · exact h4.1
  · exact h4.2.1
  · exact contDiffOn_const
  · exact contDiffOn_const

theorem env4 (h : d.RegularOn J) (hr : d.RatesOn J) :
    Env (jets d) J wideInputs.rs wideInputs.cs where
  isOpen := h.isOpen
  smooth := smooth_jets h
  rates := by
    intro a ha l hl
    have hc : (wideInputs.rs.all fun e => Nat.blt e.1 50 && within 50 e.2) = true := by
      decide +kernel
    obtain ⟨hi, hp⟩ := Bool.and_eq_true_iff.mp (List.all_eq_true.mp hc a ha)
    rw [← agrees d _ (Nat.blt_eq.mp hi), ← extend_val (agrees d) hp]
    exact (wide_env h hr).rates a ha l hl
  consts := by
    intro i hi
    have hc : (wideInputs.cs.all fun j => Nat.blt j 50) = true := by decide +kernel
    rw [← agrees d _ (Nat.blt_eq.mp (List.all_eq_true.mp hc i hi))]
    exact (wide_env h hr).consts i hi
  guards := (wide_env h hr).guards

theorem env5 (h : d.RegularOn J) (hr : d.RatesOn J) :
    Env (jets d) J (wideInputs.rs ++ jetRates) (wideInputs.cs ++ jetConsts) where
  isOpen := h.isOpen
  smooth := smooth_jets h
  rates := by
    intro a ha
    rcases List.mem_append.mp ha with ha | ha
    · exact (env4 h hr).rates a ha
    simp only [jetRates, List.mem_cons, List.not_mem_nil, or_false] at ha
    intro l _
    rcases ha with rfl | rfl | rfl | rfl <;> rw [val_var]
    · exact congrFun (Function.iterate_succ_apply' deriv 8 d.pD).symm l
    · exact congrFun (Function.iterate_succ_apply' deriv 8 d.Yc).symm l
    · exact congrFun (Function.iterate_succ_apply' deriv 9 d.pD).symm l
    · exact congrFun (Function.iterate_succ_apply' deriv 9 d.Yc).symm l
  consts := by
    intro i hi
    rcases List.mem_append.mp hi with hi | hi
    · exact (env4 h hr).consts i hi
    simp only [jetConsts, List.mem_cons, List.not_mem_nil, or_false] at hi
    intro l _
    rcases hi with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> exact deriv_const l _
  guards := (env4 h hr).guards

theorem params5_ok : PInsOk (jets d) J d params5 where
  b := by
    intro i j h2 h3 l hl
    have hi : i ≤ 3 := by omega
    have hj : j ≤ 3 := by omega
    rw [(params_ok (d := d) (J := J)).b i j h2 h3 l hl]
    simp only [params5, ite_eq_right (show i + j ≠ 5 by omega)]
    refine extend_val (agrees48 d) ?_ l
    interval_cases i <;> interval_cases j <;> decide +kernel
  n := fun l _ => (val_var (jets d) l 2).symm
  ni := fun l _ => (val_var (jets d) l 3).symm
  jn := fun l _ => (val_var (jets d) l 34).symm
  I₂ := fun l _ => (val_var (jets d) l 35).symm
  I₄ := fun l _ => (val_var (jets d) l 36).symm
  j₂ := fun l _ => (val_var (jets d) l 32).symm
  j₄ := fun l _ => (val_var (jets d) l 33).symm
  pp := fun l _ => (val_var (jets d) l 37).symm
  pp2 := fun l _ => (val_var (jets d) l 38).symm
  a := fun j h1 h2 l hl => by
    rw [(params_ok (d := d) (J := J)).a j h1 h2 l hl]
    exact extend_val (agrees48 d) (by interval_cases j <;> decide +kernel) l
  bm := fun j h1 h2 l hl => by
    rw [(params_ok (d := d) (J := J)).bm j h1 h2 l hl]
    exact extend_val (agrees48 d) (by interval_cases j <;> decide +kernel) l

theorem profiles5_ok : QInsOk (jets d) J d profiles5 where
  P := params5_ok
  b4 := by
    intro i j hij l hl
    rw [(profiles_ok (d := d) (J := J)).b4 i j hij l hl]
    have hi : i ≤ 4 := by omega
    obtain rfl : j = 4 - i := by omega
    simp only [profiles5, params5, ite_eq_right (show i + (4 - i) ≠ 5 by omega)]
    exact extend_val (agrees48 d) (by interval_cases i <;> decide +kernel) l
  c4 := by
    intro l hl
    rw [(profiles_ok (d := d) (J := J)).c4 l hl]
    exact extend_val (agrees48 d) (by decide +kernel) l
  a31 := fun l _ => (val_var (jets d) l 23).symm
  b31 := fun l _ => (val_var (jets d) l 40).symm
  a33 := fun l _ => (val_var (jets d) l 24).symm
  b33 := fun l _ => (val_var (jets d) l 41).symm

theorem strength_coeff {i j : ℕ} (h2 : 2 ≤ i + j) (h5 : i + j ≤ 5) (l : ℝ) (hl : l ∈ J) :
    d.profiles.b i j = val (jets d) l (profiles5.P.b i j) := by
  by_cases h : i + j = 5
  · have hi : i ≤ 5 := by omega
    obtain rfl : j = 5 - i := by omega
    simp only [profiles5, params5, ite_eq_left h, val_var]
    interval_cases i <;> rfl
  · exact (profiles5_ok (d := d) (J := J)).b i j h2 (by omega) l hl

theorem inputs4_ok (h : d.RegularOn J) (hr : d.RatesOn J) : InsOk (jets d) J d 4 wideInputs := by
  have hi := wide_inputs_ok h hr
  refine ⟨hi.pos, env4 h hr, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · exact fun m => extend_rep (agrees d) (hi.k m) (by decide +kernel)
  · exact fun m => extend_rep (agrees d) (hi.τ m) (by decide +kernel)
  · exact fun m => extend_rep (agrees d) (hi.σ m) (by decide +kernel)
  · exact fun m => extend_rep (agrees d) (hi.ki m) (by decide +kernel)
  · exact fun m => extend_rep (agrees d) (hi.k2i m) (by decide +kernel)
  · exact fun l _ => (val_nk (jets d) l).symm
  · exact extend_rep (agrees d) hi.density (by decide +kernel)
  · exact extend_rep (agrees d) hi.longitudinal (by decide +kernel)
  · exact extend_rep (agrees d) hi.radial (by decide +kernel)
  · exact extend_rep (agrees d) hi.angular (by decide +kernel)
  · exact extend_rep (agrees d) hi.speed (by decide +kernel)

/-- Carry the solved shape on the same jet coordinates as the next two rows. -/
theorem solved_jets (ha : checkLong = true) (hb : checkJac = true) (hs : supportF = true)
    (h : d.RegularOn J) (hr : d.RatesOn J) :
    RepT (jets d) J B (Pressure.shape d 4) solved4 := by
  have hf := before_of_checks ha hb h hr
  simp only [supportF, Bool.and_eq_true] at hs
  have hF : RepT (jets d) J B (Pressure.beforeFree d 4 (Pressure.shape d 3)) F :=
    ⟨extend_rep (agrees48 d) hf.1 hs.1.1, extend_rep (agrees48 d) hf.2.1 hs.1.2,
      extend_rep (agrees48 d) hf.2.2 hs.2⟩
  exact rep_advT (inputs4_ok h hr) hF le_rfl (by decide) (by decide)

end

end QS.PressurePlace.Quintic
