module

public import QS.Lib.IndependentClockDimensionCurves
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

/-! Stationarity with arbitrary Euler multiplier. Keep the
homogeneous equation in all six coordinates until a case has
eliminated the redundant variables. -/

@[expose] public section

namespace QS.Conic20

open IndependentClock IndependentClock.Shell IndependentClock.Pole.Formula

noncomputable section

section
variable {K : Type*} [CommRing K]

def quart (x u v a b s : K) :=
  -45*x^3*(u+a) +
  x^2*(32*u^2-98*u*a-42*v^2-26*v*b+20*a^2-14*b^2) +
  x*(40*u^3+72*u^2*a-40*u*v^2-156*u*v*b-80*u*a^2-20*u*b^2-52*v^2*a+
    12*v*a*b-24*v*s-32*a^3-32*a*b^2-8*b*s) +
  (-64*u^4+176*u^3*a+64*u^2*v^2-144*u^2*v*b-16*u^2*b^2-112*u*v^2*a-
    208*u*v*a*b-128*u*v*s-8*u*a^3+8*u*a*b^2-8*u*b*s+16*v^3*b+
    128*v^2*a^2+32*v^2*b^2+88*v*a^2*b+56*v*a*s+8*v*b^3+32*a^4+8*s^2)

def spin (x u v a b s m : K) :=
  -8*a*s-5*x^2*v-5*x^2*b-9*x*u*b-13*x*v*a-12*x*a*b-5*x*s-20*u*a*b-
    4*u*s+4*v*b^2+4*m*s

end

variable {K : Type*} [Field K]

theorem quart_value (y : ℕ → K) :
    value y quartic = quart (y 4) (y 5) (y 12) (y 40) (y 41) (y 42) := by
  norm_num [quartic,cubic,quadratic,mixed,Shell.base,p,x,t,a,b,s,add,mul,value,quart]
  ring

structure Fixed (x u v a b s m : K) : Prop where
  dx : x^2+m*x = 0
  dp : a*u-b*v+m*u = 0
  dt : a*v+b*u+m*v = 0
  da : -4*a^2+(x*(u+a)+4*u*a)+2*m*a = 0
  db : s+m*b = 0
  ds : spin x u v a b s m = 0
  q : quart x u v a b s = 0

def Still (y : ℕ → K) (m : K) :=
  Fixed (y 4) (y 5) (y 12) (y 40) (y 41) (y 42) m

theorem still {δ : Derivation ℤ K K} {y : ℕ → K} {m : K} (h : System δ y m)
    (hz : ∀ i ∈ Slice.coords, δ (y i) = 0) : Still y m := by
  refine ⟨h.dx.symm.trans (hz _ (by decide)),h.dp.symm.trans (hz _ (by decide)),
    h.dt.symm.trans (hz _ (by decide)),?_,h.db.symm.trans (hz _ (by decide)),?_,
    (quart_value _).symm.trans h.row⟩
  · have hh := h.da.symm
    rw [hz 40 (by decide),mul_zero] at hh
    norm_num [radial,x,p,a,add,mul,value] at hh
    linear_combination hh
  have hh := h.ds.symm
  rw [hz 42 (by decide),mul_zero] at hh
  norm_num [angular,x,p,t,a,b,s,add,mul,value] at hh
  unfold spin
  linear_combination hh

end

end QS.Conic20
