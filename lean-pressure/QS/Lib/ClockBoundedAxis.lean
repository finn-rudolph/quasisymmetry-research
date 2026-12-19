module

public import QS.Lib.ClockBoundedCode
public import QS.Lib.ClockBoundedFourth
public import QS.Lib.ClockDivergentAxis
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Ring

/-! Interpret the free coefficients in the projection. No Taylor truncation
of the Laurent series is assumed. The product and derivative rules use the
`IntegerJet.Ready` bounds through degree two. -/

@[expose] public section

namespace QS.ClockCurve.Curve.Bounded

open ActiveClock Packed IntegerJet Coeffs LaurentSeries IntermediateField PressureRowModel TaylorField
open Divergent (gives_sub)

noncomputable section

variable {u : Curve} {w : EndPlace u} {J : IntegerJet w 2 2} {t : ℂ}

structure Frame (J : IntegerJet w 2 2) (t : ℂ) : Prop where
  ready : J.Ready u.Y
  tilt : AtValue w u.x (-(Complex.I*u.n))
  spin : AtValue w u.Y t
  absent : ¬u.present 1 1
  lower : 1/2 ≤ w.index u.k
  second : u.cosMode 2 2/u.k^2 ∈ w.reg
  third : u.cosMode 3 3/u.k^4 ∈ w.reg

def env (J : IntegerJet w 2 2) (t : ℂ) (i : ℕ) : ℂ :=
  if 25 ≤ i ∧ i < 39 then vars u.d i u.s else
  match i with
  | 0 => Complex.I
  | 1 => w.index u.k
  | 2 => u.n
  | 3 => u.n⁻¹
  | 4 => t
  | 5 => J.coeff 1 u.x
  | 6 => J.coeff 2 u.x
  | 7 => J.coeff 1 u.P
  | 8 => J.coeff 2 u.P
  | 9 => J.coeff 1 u.Y
  | 10 => J.coeff 2 u.Y
  | 11 => J.coeff 1 (J.H^2*u.cosMode 2 2)
  | 12 => J.coeff 2 (J.H^2*u.cosMode 2 2)
  | 15 => J.coeff 1 (J.H^3*u.cosMode 3 3)
  | 16 => J.coeff 2 (J.H^3*u.cosMode 3 3)
  | 19 => J.coeff 2 (J.H^3*u.cosMode 3 1)
  | 39 => u.d.profiles.b 4 0
  | 60 => u.d.profiles.I₆
  | 65 => u.d.profiles.pp4
  | _ => u.d.profiles.b (59-i) (i-54)

namespace Frame

variable (h : Frame J t)
include h

theorem tilt_fits : J.Fits (env J t) Bounded.tilt u.x := by
  refine ⟨h.ready.tilt,fun j hj => ?_⟩
  interval_cases j
  · rw [J.zero h.tilt]
    exact ((var _ 0).mul (var _ 2)).neg
  · exact var _ 5
  · exact var _ 6

theorem speed_fits : J.Fits (env J t) speed u.P := by
  refine ⟨h.ready.speed,fun j hj => ?_⟩
  interval_cases j
  · rw [J.zero J.speed]
    exact ((var _ 0).mul (var _ 2)).mul (var _ 1)
  · exact var _ 7
  · exact var _ 8

theorem spin_fits : J.Fits (env J t) Bounded.spin u.Y := by
  refine ⟨h.ready.spin,fun j hj => ?_⟩
  interval_cases j
  · rw [J.zero h.spin]
    exact var _ 4
  · exact var _ 9
  · exact var _ 10

theorem p_fits (k : ℕ) :
    J.Fits (env J t) (axial false k) ((derivative ℂ)^[k] u.p) := by
  induction k with
  | zero =>
    rw [u.pn]
    exact h.speed_fits.add h.tilt_fits
  | succ k ih =>
    rw [Function.iterate_succ_apply']
    exact ih.deriv (Expansion.mem_iter u.state.2.2.2.2.1 _) h.speed_fits

theorem Y_fits (k : ℕ) :
    J.Fits (env J t) (axial true k) ((derivative ℂ)^[k] u.Y) := by
  induction k with
  | zero => exact h.spin_fits
  | succ k ih =>
    rw [Function.iterate_succ_apply']
    exact ih.deriv (Expansion.mem_iter u.state.2.2.2.2.2 _) h.speed_fits

theorem ric_eq (j : ℕ) (hj : j+1 ≤ 2) : Gives (env J t) (ric j) 0 := by
  have ht := h.tilt_fits
  have hd := (ht.deriv u.state.2.2.2.1 h.speed_fits).get _ hj
  have hm := (ht.mul ht).get _ hj
  have hy : Gives (env J t) (times (times (const 2) (v 2)) (Bounded.spin j))
      (2*u.n*J.coeff j u.Y) := by
    simpa only [Int.cast_ofNat,show env J t 2 = u.n from rfl] using
      ((num (env J t) 2).mul (var _ 2)).mul (h.spin_fits.get j (by omega))
  have hs : Gives (env J t) (if j+1 = 2 then sq (v 2) else zeroP)
      (u.n^2 * (if j+1 = 2 then 1 else 0)) := by
    split
    · rw [mul_one]; exact (var _ 2).square
    · rw [mul_zero]; exact nil_gives _
  have hh := gives_sub ((gives_sub hd hm).add hs) hy
  rw [J.coeff_D hj ht.good u.state.2.2.2.1 h.ready.speed,J.product hj ht.good ht.good,
    h.ready.riccati hj,show 4/2 = (2:ℕ) by decide] at hh
  unfold ric
  convert hh using 1
  ring

end Frame

end

end QS.ClockCurve.Curve.Bounded
