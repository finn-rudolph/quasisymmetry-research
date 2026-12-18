module

public import QS.Lib.ClockBoundedRead
public import QS.Lib.ClockBoundedRules
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! The three specializations use one projection. The only required
absence is that of the first pair. For the other pairs the oscillator
equations and the supplied regularity suffice. -/

public section

namespace QS.ClockCurve.Curve.Bounded

open ActiveClock Rates Divergent.Eliminate

variable {u : Curve} {w : EndPlace u} {J : IntegerJet w 2 2} {t a b l m v : ℂ}

theorem third_coeff (J : IntegerJet w 2 2) (f : Stationary w 1 t a b l m) :
    env J t 15 = Complex.I*(u.n^3*m) := by
  have hm := f.fit.hm
  change AtValue w (u.cosMode 3 3/(u.k^4*1)) _ at hm
  rw [mul_one] at hm
  change J.coeff 1 (J.H^3*u.cosMode 3 3) = _
  rw [pow_succ',mul_assoc,J.shift,IntegerJet.H,inv_pow,← pow_mul,inv_mul_eq_div]
  exact J.zero hm

theorem data (f : Stationary w 1 t a b l m) (hj : J.Ready u.Y)
    (hr : 1/2 ≤ w.index u.k) (hn : ¬u.present 1 1) : Frame J t := by
  have ht := f.fit.spin 0
  change AtValue w (u.Y/1) t at ht
  rw [div_one] at ht
  have hb := f.pair.hb
  rw [mul_one] at hb
  have hm := f.fit.hm
  change AtValue w (u.cosMode 3 3/(u.k^4*1)) _ at hm
  rw [mul_one] at hm
  exact ⟨hj,by rw [← neg_mul]; exact (show Signed w 1 from f.fit.signed).growing,
    ht,hn,hr,hb.regular,hm.regular⟩

theorem no_match (J : IntegerJet w 2 2) (f : Stationary w 1 t a b l m)
    (hr : 4*w.index u.k ≠ 3) : env J t 15 = 0 := by
  have hm : m = 0 := Classical.byContradiction fun hm => hr (f.mm hm)
  rw [third_coeff J f,hm,mul_zero,mul_zero]

theorem half_valid (f : Stationary w 1 t a b l m) (hr : w.index u.k = 1/2)
    (hp : u.Signature 0 (1/12)) (h : Frame J t) (hh : Rows J t) :
    Valid (env J t) (rules 2 4 false) := by
  apply h.valid hh
  · exact start_valid J t (by norm_num [hr]) hp (by norm_num) (by norm_num)
  exact no_match J f (by norm_num [hr])

variable (hw : Width) (hc : Tests) (hb : Five u) (f : Stationary w 1 t a b l m)
include hw hc hb f

theorem half_four (hr : w.index u.k = 1/2) (hp : u.Signature 0 (1/12))
    (hn : ¬u.present 1 1) (hj : J.Ready u.Y)
    (hv : AtValue w (u.cosMode 4 4/u.k^8) v) : -2*Complex.I*v/3 = 0 := by
  have h := data f hj hr.ge hn
  have hh := h.rows hw hb
  have he := conclude (half_valid f hr hp h hh) (hh.a 0 (by decide)) hc.1
  rw [sine,leading44 J hv] at he
  linear_combination he / 25920

theorem half_two (hr : w.index u.k = 1/2) (hp : u.Signature 0 (1/12))
    (hn : ¬u.present 1 1) (hj : J.Ready u.Y) (ha : ¬u.present 4 4)
    (hv : AtValue w (u.cosMode 4 2/u.k^4) (Complex.I*(u.n^3*v))) :
    let d := 12*t*u.n+8*u.n*(u.d.profiles.I₂:ℂ)+1
    v = d/15+1/12 ∧ u.n^3*d/12 = 0 := by
  have h := data f hj hr.ge hn
  have hh := h.rows hw hb
  have hs := half_valid f hr hp h hh
  have hd := conclude hs (hh.half_spin_val ha) hc.2.1
  have he := conclude hs (hh.half_mode_val hv) hc.2.2.1
  have hz := (mul_eq_zero.mp ((mul_eq_zero.mp (neg_eq_zero.mp hd)).resolve_left
    (by norm_num))).resolve_left (pow_ne_zero 3 u.nn)
  have hv' : u.n^3*(v-1/12) = 0 := by linear_combination he / 8640
  have hu := sub_eq_zero.mp ((mul_eq_zero.mp hv').resolve_left (pow_ne_zero 3 u.nn))
  dsimp only
  rw [hz,hu]
  norm_num

theorem three_quarters (hr : w.index u.k = 3/4) (hp : u.Signature (-1/4) (1/16))
    (hm : m = 1/72) (hn : ¬u.present 1 1) (hj : J.Ready u.Y) : 5*u.n^3/96 = 0 := by
  have hl : 1/2 < w.index u.k := by norm_num [hr]
  have h := data f hj hl.le hn
  have hh := h.rows hw hb
  have hs : Valid (env J t) (rules 3 3 true) := by
    refine h.valid hh (start_valid J t (by norm_num [hr]) hp (by norm_num) (by norm_num)) ?_
    change 72*env J t 15 = Complex.I*u.n^3
    rw [third_coeff J f,hm]
    ring
  have he := conclude hs (hh.quarters_val hl) hc.2.2.2.1
  linear_combination -he / 17280

theorem full_four (hr : w.index u.k = 1) (hp : u.Signature (-1/2) (1/6))
    (hn : ¬u.present 1 1) (hj : J.Ready u.Y)
    (hv : AtValue w (u.cosMode 4 4/u.k^4) (Complex.I*(u.n^3*v))) : v = 0 := by
  have hl : 1/2 < w.index u.k := by norm_num [hr]
  have h := data f hj hl.le hn
  have hh := h.rows hw hb
  have hs : Valid (env J t) (rules 4 8 false) := by
    refine h.valid hh (start_valid J t (by norm_num [hr]) hp (by norm_num) (by norm_num)) ?_
    exact no_match J f (by norm_num [hr])
  have he := conclude hs (hh.full_val hl hv) hc.2.2.2.2
  exact (mul_eq_zero.mp ((mul_eq_zero.mp ((mul_eq_zero.mp he).resolve_left
    (by norm_num))).resolve_left (by norm_num))).resolve_left (pow_ne_zero 3 u.nn)

end QS.ClockCurve.Curve.Bounded
