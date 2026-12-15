module

public import QS.Proofs.MixedArcMassNorm
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

/-! R31 controls the drift of f uniformly across the mass interval. -/

@[expose] public section

namespace QS.RankMixed.MixedArc

open QS.RankOne QS.MomentField QS.MixedArc

noncomputable section

variable {K : Type*} [Field K] [CharZero K] [Algebra ℝ K]
variable {v : Place K} {I w iw m f x y : K} {D : K → K} {c : Profile}
variable {F : IntermediateField ℝ K} {d : ℚ}


namespace MassFiber

variable (s : MassFiber v I c w iw m f x y F d)

include s

theorem mass_order : v.Exact m (d-1) := s.hm.of_mul s.z.hw

theorem drift_bound {t : ℚ} (lo : -2 ≤ d) (dt : d ≤ t) (nt : t ≤ 0) :
    v.Bound (algebraMap ℝ K c.e*f-4*algebraMap ℝ K (c.higher 0 4)*m^3) (3*d-2) := by
  let q : MassScale K := ⟨v,d,t,lo,s.hd,dt,nt⟩
  have hd : d < 0 := by linarith [s.hd]
  obtain ⟨T,J,ht⟩ := s.z.sys.flow
  have hT := s.z.mass_turn hd s.hm s.hx ht
  have hy := s.z.yb hd.le s.hx
  have hg := s.z.hg
  let G := x^2+y^2
  let k := v.D (fS v.D w x y)/G
  have hs : v.Bound (fS v.D w x y) d := by
    rw [ht.S]
    exact ((hg.bound.mul hT).mono (by linarith)).add
      (((s.z.hw.bound.mul hy).div (v.num 2)).mono (by linarith))
  have hk : v.Bound k (2*d) :=
    ((s.z.shift s.hx s.hm.bound s.z.field.mS hs).div hg).mono (by linarith)
  have r : Pull.State v.D I c w iw m f x y T J (w*G⁻¹) G G⁻¹ k :=
    ⟨s.z.sys,ht,rfl,mul_inv_cancel₀ hg.ne,by rw [mul_assoc,inv_mul_cancel₀ hg.ne,mul_one],
      div_mul_cancel₀ _ hg.ne⟩
  have hF : v.Bound (Pull.F c (w*G⁻¹) G G⁻¹ m x y T k) (3*d) := by
    apply q.normF
    all_goals apply MassScale.same
    all_goals norm_num [q,MassScale.degree]
    · exact (s.z.hw.bound.mul hg.inv.bound).mono (by norm_num)
    · exact hg.bound
    · exact hg.inv.bound.mono (by norm_num)
    · exact s.mass_order.bound
    · exact s.hx
    · exact hy
    · exact hT
    · exact hk
  have hb := hg.bound.mul hF
  rw [← r.solve] at hb
  have hu := (hb.cancel ((v.num 6).mul (s.z.hw.pow 2))).mono (q := 3*d-2)
    (by push_cast; linarith)
  unfold drift at hu
  have hh := hu.add ((((v.num 3).bound.mul (v.real (c.higher 1 3))).mul (s.mass_order.bound.pow 2)).mono
    (by push_cast; linarith))
  rwa [sub_add_cancel] at hh

theorem f_order (lo : -2 ≤ d) : v.Exact f (3*d-3) := by
  have h0 := s.drift_bound (t := 0) lo (by linarith [s.hd]) le_rfl
  have hv := v.real_ne s.z.sys.hv.ne'
  have h3 : v.Exact (4*algebraMap ℝ K (c.higher 0 4)*m^3) (3*d-3) := by
    convert ((v.num 4).mul hv).mul (s.mass_order.pow 3) using 1
    push_cast
    ring
  have hh := (h3.of_diff (h0.small (by linarith))).of_mul (v.real_ne s.z.sys.he)
  rwa [sub_zero] at hh

end MassFiber

end
end QS.RankMixed.MixedArc
