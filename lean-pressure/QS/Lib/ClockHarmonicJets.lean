module

public import QS.Lib.ClockHarmonicSubst
public import QS.Lib.ClockHarmonicModes
public import QS.Lib.ClockCurveExclusionShiftEval
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! The two conic substitutions. The first parameter t is n/2 in
both cases, so all differential polynomials have integer coefficients.
The Boolean is true for the matched frequency. -/

@[expose] public section

namespace QS.ClockCurve.Curve.Harmonic

open Cert ActiveClock Packed LaurentSeries TaylorField

noncomputable section

def slope (r : Bool) : ℂ := if r then 0 else 1/2
def speed (r : Bool) : ℂ := 1 - slope r

def param (u : Curve) (U : ℂ) : ℕ → ℂ
  | 0 => u.n / 2
  | 1 => u.n⁻¹
  | 2 => u.meanAt
  | 3 => u.d.profiles.I₂
  | 4 => u.d.profiles.I₄
  | 5 => u.d.profiles.pp
  | 6 => u.d.profiles.pp2
  | 7 => u.d.profiles.b 2 0
  | 8 => u.d.profiles.b 1 1
  | 9 => u.d.profiles.b 0 2
  | 10 => u.d.profiles.b 3 0
  | 11 => u.d.profiles.b 2 1
  | 12 => u.d.profiles.b 1 2
  | 13 => u.d.profiles.b 4 0
  | 14 => u.d.profiles.b 3 1
  | 15 => u.d.profiles.b 2 2
  | 16 => u.d.profiles.b 1 3
  | 17 => u.d.profiles.b 0 4
  | 18 => u.d.profiles.b 5 0
  | 19 => u.d.profiles.b 4 1
  | 20 => u.d.profiles.b 3 2
  | 21 => u.d.profiles.b 2 3
  | 22 => u.d.profiles.b 1 4
  | 23 => u.d.profiles.b 0 5
  | 24 => u.d.profiles.I₆
  | 25 => u.d.profiles.pp4
  | 26 => re u U 2 2
  | 27 => im u U 2 2
  | 28 => re u U 3 1
  | 29 => im u U 3 1
  | 30 => re u U 4 2
  | 31 => im u U 4 2
  | 32 => (u.meanAt : ℂ)⁻¹
  | _ => 0

def point (u : Curve) (U : ℂ) := env u (param u U)

def par (i : ℕ) := v (i+3)
def empty := raw []
def nu := times (Packed.const 2) (par 0)
def omegaP (r : Bool) := if r then nu else par 0
def til := neg (times nu (v 0))
def p₀ (r : Bool) := if r then empty else neg (times (par 0) (v 0))
def y₀ (r : Bool) := if r then empty else times (par 0) (Packed.plus (sq (v 2)) (neg (par 2)))

def rates (r : Bool) : List (ℕ × Packed) := [
  (0,times (neg (omegaP r)) (Packed.plus (Packed.plus (Packed.const 1) (sq (v 0)))
    (neg (sq (sq (v 2)))))),
  (1,times (times (omegaP r) (v 1)) (v 0)),
  (2,neg (times (times (omegaP r) (v 2)) (v 0)))]

def forward (r : Bool) (p : Packed) := p.diff (rates r) [3,5]

def dx (i : ℕ) := Packed.plus (times (par i) (Packed.plus (sq (v 1)) (neg (par 2))))
  (times (par (i+1)) (times (sq (v 1)) (v 0)))
def dy (i : ℕ) := Packed.plus (times (par (i+1)) (Packed.plus (sq (v 1)) (neg (par 2))))
  (neg (times (par i) (times (sq (v 1)) (v 0))))

variable {u : Curve} {U : ℂ} {r : Bool}

theorem par_ok (u : Curve) (U : ℂ) (i : ℕ) :
    Gives (point u U) (par i) (c (param u U i)) := var _ _

theorem empty_ok (u : Curve) (U : ℂ) : Gives (point u U) empty 0 := fun _ => eval_nil _

theorem nu_ok (u : Curve) (U : ℂ) : Gives (point u U) nu (c u.n) := by
  have he := (num (point u U) 2).mul (par_ok u U 0)
  rw [Int.cast_ofNat,param,map_div₀,map_ofNat,mul_div_cancel₀ _ two_ne] at he
  exact he

theorem til_ok (u : Curve) (U : ℂ) : Gives (point u U) til u.x := by
  rw [xS u]
  exact ((nu_ok u U).mul (var _ 0)).neg

theorem omega_ok (u : Curve) (U : ℂ) (r : Bool) :
    Gives (point u U) (omegaP r) (c (speed r * u.n)) := by
  cases r
  · rw [show speed false * u.n = u.n / 2 by simp [speed,slope]; ring]
    exact par_ok u U 0
  · rw [show speed true * u.n = u.n by simp [speed,slope]]
    exact nu_ok u U

theorem p_ok (h : u.Conic (slope r)) (U : ℂ) : Gives (point u U) (p₀ r) u.p := by
  rw [h.speed,xS]
  cases r
  · have he := ((par_ok u U 0).mul (var _ 0)).neg
    convert he using 1
    · rfl
    change c (1/2) * -(c u.n * S u) = -(c (u.n/2)*S u)
    rw [map_div₀,map_div₀,map_one]
    ring
  · rw [show slope true = 0 by rfl,map_zero,zero_mul]
    exact empty_ok _ _

theorem y_ok (h : u.Conic (slope r)) (U : ℂ) : Gives (point u U) (y₀ r) u.Y := by
  have he : u.Y = c (slope r * u.n) * (u.k⁻¹^2 - c u.meanAt) := by
    apply mul_left_cancel₀ u.cn
    rw [h.tilt,ParticularConic.shift,u.scaled_energy,h.mean,inv_pow,map_mul]
    have hn := two_ne
    have hk := u.nk
    field_simp
    ring
  rw [he]
  cases r
  · rw [show slope false * u.n = u.n/2 by simp [slope]; ring,sub_eq_add_neg]
    exact (par_ok u U 0).mul ((var _ 2).square.add (par_ok u U 2).neg)
  · rw [show slope true = 0 by rfl,zero_mul,map_zero,zero_mul]
    exact empty_ok _ _

theorem Dk (h : u.Conic (slope r)) :
    derivative ℂ u.k = c (speed r * u.n) * u.k * S u := by
  have he : u.P = c (slope r)*u.x-u.x := by rw [← h.speed,u.pn,add_sub_cancel_right]
  rw [← div_mul_cancel₀ (derivative ℂ u.k) u.nk,← P,he,xS,speed,map_mul,map_sub,map_one]
  ring

theorem DS (h : u.Conic (slope r)) :
    derivative ℂ (S u) = -c (speed r*u.n)*(1 + S u^2 - (u.k⁻¹^2)^2) := by
  have hr := h.rotation.2
  rw [AS,map_neg,derivative_mul,h.rotation.1,h.mean,AS] at hr
  have hn := two_ne
  have hk := u.nK
  apply mul_left_cancel₀ hk
  rw [speed,map_mul,map_sub,map_one,inv_pow,← K]
  have hi := u.F_id
  rw [h.mean,AS] at hi
  field_simp
  linear_combination -u.K*hr + c u.n*(1-c (slope r))*hi

theorem rates_ok (h : u.Conic (slope r)) (U : ℂ) :
    ∀ a ∈ rates r, Gives (point u U) a.2 (laurentD.intDeriv (point u U a.1)) := by
  intro a ha
  simp only [rates,List.mem_cons,List.not_mem_nil,or_false] at ha
  rcases ha with rfl|rfl|rfl
  · change Gives _ _ (derivative ℂ (S u))
    rw [DS h,sub_eq_add_neg]
    have he := (num (point u U) 1).add (var _ 0).square
    rw [Int.cast_one] at he
    exact (omega_ok u U r).neg.mul (he.add (var _ 2).square.square.neg)
  · change Gives _ _ (derivative ℂ u.k)
    rw [Dk h]
    exact ((omega_ok u U r).mul (var _ 1)).mul (var _ 0)
  · change Gives _ _ (derivative ℂ u.k⁻¹)
    rw [laurentD.inv,Dk h]
    have he := (((omega_ok u U r).mul (var _ 2)).mul (var _ 0)).neg
    convert he using 1
    change -(c (speed r*u.n) * u.k * S u) * u.k⁻¹ ^ 2 = -(c (speed r*u.n) * u.k⁻¹ * S u)
    field_simp [u.nk]

theorem jets_ok (h : u.Conic (slope r)) {p : Packed} {a : Ser}
    (hp : Gives (point u U) p a) (l : ℕ) :
    Gives (point u U) ((forward r)^[l] p) ((derivative ℂ)^[l] a) := by
  induction l with
  | zero => exact hp
  | succ l ih =>
    rw [Function.iterate_succ_apply',Function.iterate_succ_apply']
    intro ho
    have h₀ : ((forward r)^[l] p).ok = true := by
      simp only [forward,diff,Bool.and_eq_true] at ho
      exact ho.1.1.1
    rw [← ih h₀]
    refine diff_val _ laurentD.intDeriv (rates_ok h U) ?_ ho
    intro i hi
    simp only [List.mem_cons,List.not_mem_nil,or_false] at hi
    rcases hi with rfl|rfl <;> exact derivative_C _

end
end QS.ClockCurve.Curve.Harmonic
