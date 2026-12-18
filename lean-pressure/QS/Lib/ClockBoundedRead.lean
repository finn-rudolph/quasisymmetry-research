module

public import QS.Lib.ClockBoundedRows
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Restore the integer scales of Q₄, C₄₂ and C₄₃ in each combination.
Use the actual fourth harmonics supplied by the increment formulas. -/

public section

namespace QS.ClockCurve.Curve.Bounded

open ActiveClock Packed Divergent.Eliminate
open Divergent (gives_sub)

variable {u : Curve} {w : EndPlace u} {J : IntegerJet w 2 2} {t v : ℂ}

theorem cube_val (J : IntegerJet w 2 2) (t : ℂ) : Gives (env J t) cube (u.n^3) := by
  rw [pow_succ]
  exact (var _ 2).square.mul (var _ 2)

theorem d_val (J : IntegerJet w 2 2) (t : ℂ) :
    Gives (env J t) d (12*t*u.n+8*u.n*(u.d.profiles.I₂:ℂ)+1) := by
  rw [mul_assoc (12:ℂ),mul_assoc (8:ℂ)]
  have he := (((num (env J t) 12).mul ((var _ 4).mul (var _ 2))).add
    ((num _ 8).mul ((var _ 2).mul (var _ 35)))).add (num _ 1)
  rw [Int.cast_ofNat,Int.cast_ofNat,Int.cast_one] at he
  exact he

theorem times_zero {X : ℕ → ℂ} {p q : Packed} (h : Gives X q 0) : Gives X (times p q) 0 := by
  have hp : Gives X p (val X p) := fun _ => rfl
  simpa only [mul_zero] using hp.mul h

namespace Rows

variable (h : Rows J t)
include h

theorem half_spin_val (hh : ¬u.present 4 4) :
    Gives (env J t) halfSpin (-(360*(u.n^3*(12*t*u.n+8*u.n*(u.d.profiles.I₂:ℂ)+1)))) := by
  have he : u.sinMode 4 4 = 0 := (inactive_zero u.hr u.hs le_rfl slot44 hh).2
  have ha := h.a 2 le_rfl
  rw [sine,he,mul_zero,J.high (Higher.zero _ _),mul_zero] at ha
  have hq : Gives (env J t) (times (const 12) nQ) 0 := times_zero (times_zero h.q)
  have hu : Gives (env J t) (times (const 6) nnU) 0 := times_zero (times_zero h.u4)
  have hv : Gives (env J t) (times (const 3) innV) 0 := times_zero (times_zero h.v4)
  have hd := (num _ 360).mul ((cube_val J t).mul (d_val J t))
  have hr := gives_sub ((ha.add hq).add (hu.add hv)) hd
  rw [zero_add,zero_add,zero_sub,Int.cast_ofNat] at hr
  exact hr

theorem half_mode_val
    (hv : AtValue w (u.cosMode 4 2/u.k^4) (Complex.I*(u.n^3*v))) :
    Gives (env J t) halfMode (8640*(u.n^3*v)-720*u.n^3) := by
  have hs := h.sum
  rw [sine,second_sine J slot42 hv] at hs
  have hq : Gives (env J t) (times (const 12) nQ) 0 := times_zero (times_zero h.q)
  have hu : Gives (env J t) (times (const 6) nnU) 0 := times_zero (times_zero h.u4)
  have hw : Gives (env J t) (times (const 6) innV) 0 := times_zero (times_zero h.v4)
  have hr := gives_sub ((gives_sub hs hq).add (gives_sub hw hu)) ((num _ 720).mul (cube_val J t))
  rw [sub_zero,sub_zero,add_zero,Int.cast_ofNat] at hr
  exact hr

theorem quarters_val (hr : 1/2 < w.index u.k) :
    Gives (env J t) quarters (-(900*u.n^3)) := by
  have hs := h.sum
  rw [sine,second42_zero J hr,mul_zero] at hs
  have hp : Gives (env J t) (times (const 4) plusPair) 0 := times_zero hs
  have hq : Gives (env J t) (times (const 102) nQ) 0 := times_zero (times_zero h.q)
  have hu : Gives (env J t) (times (const 81) nnU) 0 := times_zero (times_zero h.u4)
  have hw : Gives (env J t) (times (const 15) innV) 0 := times_zero (times_zero h.v4)
  have he := gives_sub ((gives_sub hp hq).add (gives_sub hu hw)) ((num _ 900).mul (cube_val J t))
  rw [sub_zero,zero_add,zero_sub,Int.cast_ofNat] at he
  exact he

theorem full_val (hr : 1/2 < w.index u.k)
    (hv : AtValue w (u.cosMode 4 4/u.k^4) (Complex.I*(u.n^3*v))) :
    Gives (env J t) unitPair (8640*(6*(u.n^3*v))) := by
  have he := h.diff
  rw [sine,sine,second42_zero J hr,second_sine J slot44 hv,sub_zero] at he
  exact he

end Rows

end QS.ClockCurve.Curve.Bounded
