module

public import QS.Proofs.MixedArcZeroSpin
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

/-! At a pole above w zero the normalized components have rational logarithmic rates. -/

@[expose] public section

namespace QS.RankMixed.MixedArc

open QS.RankOne QS.MomentField QS.MixedArc

noncomputable section

variable {K : Type*} [Field K] [CharZero K] [Algebra ℝ K]

variable {v : Place K} {I w iw m f x y : K} {D : K → K} {c : Profile}
variable {F : IntermediateField ℝ K} {d : ℚ}
variable {T J G g k : K}

namespace SpinPole

variable (s : SpinPole v I c w iw m f x y F d T J G g k)

include s

theorem rx : s.p.Van (v.D x*(x⁻¹)^2-2*(d:K)) := by
  convert s.eu.slope s.hx s.z.field.mx using 1
  change _ = v.D x/x/x-_
  ring

theorem yy : s.p.Van ((y*x⁻¹)^2+1) := by
  convert (s.ht.prod s.ht.term).prod s.rg using 1
  rw [← s.state.norm]
  have := s.hx.ne
  field_simp <;> ring

theorem mass : s.p.Van (w*m+y*x⁻¹) := by
  have hm := s.eu.quiet _ s.hm
  change s.p.Van (v.D (w*m)/x) at hm
  rw [s.z.dp] at hm
  convert (hm.sub (s.hw.prod s.ht.term)).prod (regular_frac s.p 2) using 1
  have := s.hx.ne
  field_simp <;> ring

theorem turn : s.p.Van (T*x⁻¹-(2+2*(d:K))*(y*x⁻¹)) := by
  have hv : s.p.Van ((2*(y*x⁻¹)-T*x⁻¹)*(y*x⁻¹)-2*(d:K)) := by
    have hv := s.rx
    rw [s.state.dx,s.state.scale] at hv
    have hh := (s.hw.prod (s.ht.term.power 2)).prod (regular_frac s.p 4)
    convert (hv.add hh).sub (s.ht.smul s.hβ) using 1
    have := s.hx.ne
    field_simp <;> ring
  convert (hv.prod s.hy).sub (s.yy.smul (((s.p.num 2).prod s.hy).sub s.rT)) using 1
  ring

theorem torque : s.p.Van (k*(x⁻¹)^2-2*(d:K)*(T*x⁻¹)) := by
  have hh := s.eu.quiet _ s.rT
  change s.p.Van (v.D (T*x⁻¹)/x) at hh
  rw [v.hd.mul,v.hd.inv s.hx.ne,s.state.dt] at hh
  have he := ((s.p.num 2).prod s.rT).add
    (((s.hw.term.prod s.ig).prod s.hy).prod (regular_frac s.p 2))
  convert (hh.add (s.rx.prod s.rT)).add (s.ht.prod (s.hβ.prod he)) using 1
  ring

theorem acceleration : s.p.Van (v.D (fa v.D c w m x y)*(x⁻¹)^3-
    4*(d:K)*G*(k*(x⁻¹)^2)) := by
  have hh := s.eu.quiet _ s.ra
  change s.p.Van (v.D (fa v.D c w m x y*(x⁻¹)^2)/x) at hh
  rw [v.hd.mul,v.hd.sq,v.hd.inv s.hx.ne] at hh
  have hv : s.p.Van (fa v.D c w m x y*(x⁻¹)^2-G*(k*(x⁻¹)^2)) := by
    unfold fa
    rw [← s.state.rate]
    have hz := (s.hm.prod s.hy).sub s.p.one
    convert s.ht.prod ((s.p.real (3*c.e/2)).prod hz) using 1
    have := s.hx.ne
    field_simp <;> ring
  convert (hh.add (s.rx.prod ((s.p.num 2).prod s.ra))).add
    (hv.prod ((s.p.num 4).prod (s.p.rat d))) using 1
  ring

end SpinPole

end
end QS.RankMixed.MixedArc
