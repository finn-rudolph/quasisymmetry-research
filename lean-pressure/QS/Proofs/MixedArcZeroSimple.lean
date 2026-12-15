module

public import QS.Proofs.MixedArcZeroLimits
public import QS.Proofs.MixedArcZeroSolve
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

/-! The mass-corrected row forces order minus one whenever x is the dominant pole. -/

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

theorem fsmall : s.p.Van ((x⁻¹)^3*w^2*f) := by
  have hr : s.p.Reg ((x⁻¹)^3*(w^2*v.D f)) := by
    rw [s.state.zero_rate (inv_mul_cancel₀ s.hx.ne)]
    exact Pull.mass_rate_reg (s.p.real _) (s.p.real _) (s.p.real _) (s.p.real _)
      (s.p.real _) (s.p.real _) (s.p.real _) (s.p.real _) s.rg s.ig s.hm s.hy s.rT s.rk s.ht s.hw
  have hh : v.Exact ((x⁻¹)^3*w^2) (-3*d+2) := by
    convert (s.hx.inv.pow 3).mul (s.z.hw.pow 2) using 1
    push_cast
    ring
  have hdf : v.Bound (v.D f) (3*d-2) := by
    have hb : v.Bound ((x⁻¹)^3*(w^2*v.D f)) 0 := hr.bd
    rw [← mul_assoc] at hb
    exact (hb.cancel hh).mono (by linarith)
  have hf := s.eu.primitive s.z.field.mf
    ((hdf.div s.hx).mono (q := 2*d-2) (by linarith)) (by linarith [s.hd])
  exact ⟨mul_mem (mul_mem (pow_mem s.ht.mem 3) (pow_mem s.hw.mem 2)) s.z.field.mf,
    (hh.bound.mul hf.bd).small (by linarith [s.hd])⟩

theorem solve : s.p.Van (-(T*x⁻¹)^2+(T*x⁻¹+y*x⁻¹)*(k*(x⁻¹)^2)+
    2*(d:K)*(w*m)*(k*(x⁻¹)^2)) := by
  have hc : s.p.Van ((x⁻¹)^3*(6*w^2*algebraMap ℝ K c.e*f-8*(w*m)*v.D (fa v.D c w m x y))-
      16*G*(-(T*x⁻¹)^2+(T*x⁻¹+y*x⁻¹)*(k*(x⁻¹)^2))) := by
    rw [s.state.zero_solve (inv_mul_cancel₀ s.hx.ne)]
    exact Pull.mass_row_van (s.p.real _) (s.p.real _) (s.p.real _) (s.p.real _)
      (s.p.real _) (s.p.real _) (s.p.real _) (s.p.real _) s.rg s.ig s.hm s.hy s.rT s.rk s.ht s.hw
  have hf := s.fsmall.prod ((s.p.num 6).prod (s.p.real c.e))
  have hs := s.acceleration.prod ((s.p.num 8).prod s.hm)
  have he : v.Exact (16*G) 0 := by
    simpa only [zero_add] using (v.num 16).mul s.hG
  have hm := ((s.rT.power 2).neg.add ((s.rT.add s.hy).prod s.rk)).add
    ((((s.p.num 2).prod (s.p.rat d)).prod s.hm).prod s.rk)
  apply Germ.prod_eq _ he hm.mem
  convert (hf.sub hc).sub hs using 1
  ring

omit s in
private theorem obstruction {p : Germ K} {V Y B M q : K} (hV : p.Reg V)
    (hY : p.Reg Y) (hB : p.Reg B) (hq : p.Reg q)
    (hy : p.Van (Y^2+1)) (hm : p.Van (M+Y)) (ht : p.Van (V-(2+2*q)*Y))
    (hb : p.Van (B-2*q*V)) (he : p.Van (-V^2+(V+Y)*B+2*q*M*B)) :
    p.Van ((2+2*q)*(2-4*q)) := by
  have h2 := p.num 2
  have h3 := p.num 3
  have hu := h2.add (h2.prod hq)
  have hr := h2.sub ((p.num 4).prod hq)
  have h1 := he.sub ((ht.add (hm.prod (h2.prod hq))).prod hB)
  have h4 := h1.sub (hb.prod (h3.prod hY))
  have h5 := ht.prod ((hV.add (hu.prod hY)).sub (((p.num 6).prod hq).prod hY))
  convert (h4.add h5).add (hy.prod (hu.prod hr)) using 1
  ring

theorem simple : d = -1 := by
  have hh := obstruction s.rT s.hy s.rk (s.p.rat d) s.yy s.mass s.turn s.torque s.solve
  by_contra hn
  have h1 : (2+2*d)*(2-4*d) ≠ 0 :=
    mul_ne_zero (by intro h; apply hn; linarith) (by linarith [s.hd])
  have h2 := rat_order v h1
  push_cast at h2
  exact h2.absurd hh.sm

end SpinPole

end
end QS.RankMixed.MixedArc
