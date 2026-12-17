module

public import QS.Lib.ClockHarmonicRows
import Mathlib.Tactic.Ring

/-! The terminal polynomial of the solved fifth shape differentiates
the free coefficient once. Extend X257's pre-solve jet environment
without changing the original inputs or the recurrence. -/

@[expose] public section

namespace QS.ClockCurve.Curve.Harmonic.Fifth

open PressureInput PressureRowModel PressureQuartic Cert PressurePlace.Quartic
open PressurePlace.Quintic ActiveClock Pressure LaurentSeries
open scoped ContDiff

noncomputable section

def extra : List (ℕ × CPoly) :=
  [(52, var 66), (53, var 67),
   (61, shiftP (-2) 0 (mulPair (var 2) (var 62))),
   (62, shiftP 2 0 (mulPair (var 2) (var 61))),
   (63, shiftP (-4) 0 (mulPair (var 2) (var 64))),
   (64, shiftP 4 0 (mulPair (var 2) (var 63)))]

def full : Ins := { inputs5 with rs := inputs5.rs ++ extra }

def eleven (d : PressureData) (i : ℕ) :=
  if i < 66 then jets d i else if i = 66 then deriv^[11] d.pD else deriv^[11] d.Yc

theorem agree (d : PressureData) (i : ℕ) (hi : i < 66) : jets d i = eleven d i := by
  rw [eleven,ite_eq_left hi]

variable {d : PressureData} {J : Set ℝ}

theorem smooth (h : d.RegularOn J) (i : ℕ) : ContDiffOn ℝ ∞ (eleven d i) J := by
  unfold eleven
  split
  · exact smooth_jets h _
  split
  · exact contDiffOn_iterate_deriv h.isOpen (contDiffOn_pD h) _
  · exact contDiffOn_iterate_deriv h.isOpen (contDiffOn_Yc h) _

theorem env_ok (h : d.RegularOn J) (hr : d.RatesOn J) :
    Env (eleven d) J full.rs full.cs where
  isOpen := h.isOpen
  smooth := smooth h
  guards := (inputs5_ok h hr).env.guards
  consts := by
    intro i hi
    have hc : (full.cs.all fun j => Nat.blt j 66) = true := by decide +kernel
    rw [← agree d i (Nat.blt_eq.mp (List.all_eq_true.mp hc i hi))]
    exact (inputs5_ok h hr).env.consts i hi
  rates := by
    intro e he l hl
    rcases List.mem_append.mp he with he | he
    · have hc : (inputs5.rs.all fun e => Nat.blt e.1 66 && within 66 e.2) = true := by
        decide +kernel
      obtain ⟨hi,hp⟩ := Bool.and_eq_true_iff.mp (List.all_eq_true.mp hc e he)
      rw [← agree d _ (Nat.blt_eq.mp hi), ← extend_val (agree d) hp]
      exact (inputs5_ok h hr).env.rates e he l hl
    have h₂ := (h.modes 4 2 le_rfl (by unfold TransportPairs.slot; decide)).2.2 l hl
    have h₄ := (h.modes 4 4 le_rfl (by unfold TransportPairs.slot; decide)).2.2 l hl
    simp only [extra,List.mem_cons,List.not_mem_nil,or_false] at he
    rcases he with rfl|rfl|rfl|rfl|rfl|rfl
    · rw [val_var]; exact congrFun (Function.iterate_succ_apply' deriv 10 d.pD).symm l
    · rw [val_var]; exact congrFun (Function.iterate_succ_apply' deriv 10 d.Yc).symm l
    all_goals rw [val_shiftP,val_mulPair _ _ (by decide) (by decide),val_var,val_var]
    · simpa only [mul_assoc,Nat.cast_ofNat,Int.cast_neg,Int.cast_ofNat] using! h₂.1
    · simpa only [mul_assoc,Nat.cast_ofNat,Int.cast_ofNat] using! h₂.2
    · simpa only [mul_assoc,Nat.cast_ofNat,Int.cast_neg,Int.cast_ofNat] using! h₄.1
    · simpa only [mul_assoc,Nat.cast_ofNat,Int.cast_ofNat] using! h₄.2

theorem full_ok (h : d.RegularOn J) (hr : d.RatesOn J) :
    InsOk (eleven d) J d 5 full := by
  have hi := inputs5_ok h hr
  have ha := agree d
  refine ⟨hi.pos, env_ok h hr, fun m => extend_rep ha (hi.k m) ?_,
    fun m => extend_rep ha (hi.τ m) ?_, fun m => extend_rep ha (hi.σ m) ?_,
    fun m => extend_rep ha (hi.ki m) ?_, fun m => extend_rep ha (hi.k2i m) ?_,
    fun l hl => (hi.nk l hl).trans (extend_val ha ?_ l),
    extend_rep ha hi.density ?_, extend_rep ha hi.longitudinal ?_,
    extend_rep ha hi.radial ?_, extend_rep ha hi.angular ?_, extend_rep ha hi.speed ?_⟩
  all_goals decide +kernel

def more (i : ℕ) :=
  if i < 66 then inputs true i
  else if i = 66 then (forward true)^[11] (p₀ true) else (forward true)^[11] (y₀ true)

variable {u : Curve} {U : ℂ}

theorem more_ok (hc : u.Conic (slope true)) (h : Fits u U true) (i : ℕ) (_hi : i < 68) :
    Packed.Gives (point u U) (more i)
      (taylorAt (eleven (replaceTau u.d (corrected u.d)) i) u.s) := by
  let d := replaceTau u.d (corrected u.d)
  have he := u.diskVars10_corrected
  unfold more eleven
  split
  · rename_i hi
    rw [← congrFun he i]; exact h i hi
  split
  · have hp : (derivative ℂ)^[10] u.p = taylorAt (deriv^[10] d.pD) u.s := congrFun he 52
    have hx := jets_ok hc (p_ok hc U) 11
    rw [show 11 = 10 + 1 from rfl,Function.iterate_succ_apply' (derivative ℂ),hp] at hx
    rw [show 11 = 10 + 1 from rfl,Function.iterate_succ_apply' deriv,taylor_deriv]
    exact hx
  · have hy : (derivative ℂ)^[10] u.Y = taylorAt (deriv^[10] d.Yc) u.s := congrFun he 53
    have hx := jets_ok hc (y_ok hc U) 11
    rw [show 11 = 10 + 1 from rfl,Function.iterate_succ_apply' (derivative ℂ),hy] at hx
    rw [show 11 = 10 + 1 from rfl,Function.iterate_succ_apply' deriv,taylor_deriv]
    exact hx

end
end QS.ClockCurve.Curve.Harmonic.Fifth
