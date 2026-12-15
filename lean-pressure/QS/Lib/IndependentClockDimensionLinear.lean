module

public import QS.Lib.IndependentClockDimensionEulerLimits
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Observability of the triangular normal equations. Differentiate
the row and eliminate the first column. The leading values at curvature
infinity guarantee a unit pivot in each of four successive steps. -/

@[expose] public section

namespace QS.IndependentClock.Direction

open AtPole

variable {K : Type*} [Field K] [CharZero K]

structure Triangular (D : Derivation ℤ K K) (ρ g i j k n d f s q l a z m : K) : Prop where
  dq : 2*D q = -ρ*q+g*l+i*a+j*z+k*m
  dl : 2*D l = -ρ*l+z+n*m
  da : 2*D a = (d-ρ)*a+f*m
  dz : 2*D z = (-4-ρ)*z+s*m
  dm : 2*D m = (-8-ρ)*m

structure Limit (o : K → ℚ) (T : ℚ) (g i j k n d f s : K) : Prop where
  sq : T^2 = 1
  hg : Near o g (8*T)
  hi : Near o i 0
  hj : Near o j (3*T)
  hk : Near o k (-27)
  hn : Near o n T
  hd : Near o d 4
  hf : Near o f 3
  hs : Near o s (12*T)

namespace Triangular

variable {o : K → ℚ} {T : ℚ} {D : Derivation ℤ K K}
  {ρ g i j k n d f s q l a z m x y u v w : K}
  (p : Triangular D ρ g i j k n d f s q l a z m)
  (h : Horizon D o) (b : Limit o T g i j k n d f s)

include p

omit [CharZero K] in
theorem first (hr : x*q+y*l+u*a+v*z+w*m = 0) :
    (2*D y+x*g-2*logD D x*y)*l+(2*D u+x*i+(d-2*logD D x)*u)*a+
    (2*D v+x*j+y+(-4-2*logD D x)*v)*z+
    (2*D w+x*k+y*n+u*f+v*s+(-8-2*logD D x)*w)*m = 0 := by
  have hh := congrArg D hr
  simp only [map_add,Derivation.leibniz,smul_eq_mul,map_zero] at hh
  linear_combination 2*hh-x*p.dq-y*p.dl-u*p.da-v*p.dz-w*p.dm+
    (ρ-2*logD D x)*hr+2*q*logD_mul D x

omit [CharZero K] in
theorem second (hr : y*l+u*a+v*z+w*m = 0) :
    (2*D u+(d-2*logD D y)*u)*a+(2*D v+y+(-4-2*logD D y)*v)*z+
    (2*D w+y*n+u*f+v*s+(-8-2*logD D y)*w)*m = 0 := by
  have hh := congrArg D hr
  simp only [map_add,Derivation.leibniz,smul_eq_mul,map_zero] at hh
  linear_combination 2*hh-y*p.dl-u*p.da-v*p.dz-w*p.dm+
    (ρ-2*logD D y)*hr+2*l*logD_mul D y

omit [CharZero K] in
theorem third (hr : u*a+v*z+w*m = 0) :
    (2*D v+(-4-d-2*logD D u)*v)*z+
    (2*D w+u*f+v*s+(-8-d-2*logD D u)*w)*m = 0 := by
  have hh := congrArg D hr
  simp only [map_add,Derivation.leibniz,smul_eq_mul,map_zero] at hh
  linear_combination 2*hh-u*p.da-v*p.dz-w*p.dm+
    (ρ-d-2*logD D u)*hr+2*a*logD_mul D u

omit [CharZero K] in
theorem fourth (hr : v*z+w*m = 0) :
    (2*D w+v*s+(-4-2*logD D v)*w)*m = 0 := by
  have hh := congrArg D hr
  simp only [map_add,Derivation.leibniz,smul_eq_mul,map_zero] at hh
  linear_combination 2*hh-v*p.dz-w*p.dm+(ρ+4-2*logD D v)*hr+2*z*logD_mul D v

include b h

theorem two (hv : Near o v (-1536*T)) (hw : Near o w 13824)
    (hr : v*z+w*m = 0) : z = 0 ∧ m = 0 := by
  have hn : -1536*T ≠ 0 := by
    intro he
    have hT := (mul_eq_zero.mp he).resolve_left (by norm_num)
    have ht := b.sq
    rw [hT] at ht
    norm_num at ht
  have he := h.log v
  rw [hv.exp_zero h hn] at he
  have hu := (Near.num o 2).mul h he
  have hh := (((Near.num o 2).mul h (hw.euler h)).add h (hv.mul h b.hs)).add h
    ((((Near.num o 4).neg h).sub h hu).mul h hw)
  have hne := (hh.unit h (by
    intro he'
    have hf : (73728:ℚ) = 0 := by linear_combination -he'-18432*b.sq
    norm_num at hf)).1
  have hm := (mul_eq_zero.mp (p.fourth hr)).resolve_left hne
  rw [hm,mul_zero,add_zero] at hr
  exact ⟨(mul_eq_zero.mp hr).resolve_left (hv.unit h hn).1,hm⟩

theorem three (hu : Near o u 512) (hv : Near o v (192*T)) (hw : Near o w (-832))
    (hr : u*a+v*z+w*m = 0) : a = 0 ∧ z = 0 ∧ m = 0 := by
  have he := h.log u
  rw [hu.exp_zero h (by norm_num)] at he
  have hx := (Near.num o 2).mul h he
  have hv' := ((Near.num o 2).mul h (hv.euler h)).add h
    (((((Near.num o 4).neg h).sub h b.hd).sub h hx).mul h hv)
  have hw' := ((((Near.num o 2).mul h (hw.euler h)).add h (hu.mul h b.hf)).add h
    (hv.mul h b.hs)).add h (((((Near.num o 8).neg h).sub h b.hd).sub h hx).mul h hw)
  obtain ⟨hz,hm⟩ := p.two h b (by convert hv' using 1; ring)
    (by convert hw' using 1; linear_combination -2304*b.sq) (p.third hr)
  rw [hz,hm,mul_zero,mul_zero,add_zero,add_zero] at hr
  exact ⟨(mul_eq_zero.mp hr).resolve_left (hu.unit h (by norm_num)).1,hz,hm⟩

theorem four (hy : Near o y (128*T)) (hu : Near o u 128) (hv : Near o v (-16*T))
    (hw : Near o w 144) (hr : y*l+u*a+v*z+w*m = 0) :
    l = 0 ∧ a = 0 ∧ z = 0 ∧ m = 0 := by
  have hn : 128*T ≠ 0 := by
    intro he
    have hT := (mul_eq_zero.mp he).resolve_left (by norm_num)
    have ht := b.sq
    rw [hT] at ht
    norm_num at ht
  have he := h.log y
  rw [hy.exp_zero h hn] at he
  have hx := (Near.num o 2).mul h he
  have hu' := ((Near.num o 2).mul h (hu.euler h)).add h ((b.hd.sub h hx).mul h hu)
  have hv' := (((Near.num o 2).mul h (hv.euler h)).add h hy).add h
    ((((Near.num o 4).neg h).sub h hx).mul h hv)
  have hw' := (((((Near.num o 2).mul h (hw.euler h)).add h (hy.mul h b.hn)).add h
    (hu.mul h b.hf)).add h (hv.mul h b.hs)).add h ((((Near.num o 8).neg h).sub h hx).mul h hw)
  obtain ⟨ha,hz,hm⟩ := p.three h b (by convert hu' using 1; norm_num)
    (by convert hv' using 1; ring) (by convert hw' using 1; linear_combination 64*b.sq) (p.second hr)
  rw [ha,hz,hm,mul_zero,mul_zero,mul_zero,add_zero,add_zero,add_zero] at hr
  exact ⟨(mul_eq_zero.mp hr).resolve_left (hy.unit h hn).1,ha,hz,hm⟩

theorem five (hx : Near o x 16) (hy : Near o y (-64*T)) (hu : Near o u 32)
    (hv : Near o v 0) (hw : Near o w (-68)) (hr : x*q+y*l+u*a+v*z+w*m = 0) :
    q = 0 ∧ l = 0 ∧ a = 0 ∧ z = 0 ∧ m = 0 := by
  have he := h.log x
  rw [hx.exp_zero h (by norm_num)] at he
  have ht := (Near.num o 2).mul h he
  have hy' := (((Near.num o 2).mul h (hy.euler h)).add h (hx.mul h b.hg)).sub h (ht.mul h hy)
  have hu' := (((Near.num o 2).mul h (hu.euler h)).add h (hx.mul h b.hi)).add h
    ((b.hd.sub h ht).mul h hu)
  have hv' := ((((Near.num o 2).mul h (hv.euler h)).add h (hx.mul h b.hj)).add h hy).add h
    ((((Near.num o 4).neg h).sub h ht).mul h hv)
  have hw' := ((((((Near.num o 2).mul h (hw.euler h)).add h (hx.mul h b.hk)).add h
    (hy.mul h b.hn)).add h (hu.mul h b.hf)).add h (hv.mul h b.hs)).add h
    ((((Near.num o 8).neg h).sub h ht).mul h hw)
  obtain ⟨hl,ha,hz,hm⟩ := p.four h b (by convert hy' using 1; ring)
    (by convert hu' using 1; norm_num) (by convert hv' using 1; ring)
    (by convert hw' using 1; linear_combination 64*b.sq) (p.first hr)
  simp only [hl,ha,hz,hm,mul_zero,add_zero] at hr
  exact ⟨(mul_eq_zero.mp hr).resolve_left (hx.unit h (by norm_num)).1,hl,ha,hz,hm⟩

end Triangular
end QS.IndependentClock.Direction
