module

public import QS.Proofs.MixedArcZeroEuler
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

/-! When the pole of wm dominates x, the mass term in Da forces a pole of m of degree at least two. -/

@[expose] public section

namespace QS.RankMixed.MixedArc

open QS.RankOne QS.MomentField QS.MixedArc

noncomputable section

variable {K : Type*} [Field K] [CharZero K] [Algebra ℝ K]

variable {v : Place K} {I w iw m f x y : K} {D : K → K} {c : Profile}
variable {F : IntermediateField ℝ K} {d : ℚ}

namespace ZeroPlace

variable (s : ZeroPlace v I c w iw m f x y F)

include s

theorem mass_turn (hd : d < 0) (hm : v.Exact (w*m) d) (hx : v.Bound x d)
    {T J : K} (ht : SixStateFlow v.D c w iw m x y T J) : v.Bound T d := by
  have hy := s.yb hd.le hx
  have hw := s.hw.bound
  have hj : v.Bound J d := by
    rw [ht.J_def,mul_assoc (algebraMap ℝ K c.e)]
    exact (((v.real c.e).mul hm.bound).neg.div (v.num 4)).mono (by linarith)
  by_cases hb : v.Small x 0
  · have he' : v.Exact (y^2) 0 := by
      apply s.hg.of_diff
      rw [show y^2-(x^2+y^2)= -(x*x) by ring]
      simpa only [zero_add] using (hb.mul hb.bound).neg
    have hy' : v.Exact y 0 := by
      have hy0 : y ≠ 0 := fun he => he'.ne (by rw [he];norm_num)
      have heq := ((v.exact_ord hy0).pow 2).eq he'
      push_cast at heq
      exact ⟨hy0,by linarith⟩
    have hdx : v.Bound (v.D x) d :=
      (s.shift hx hm.bound s.field.mx hb.bound).mono (by linarith)
    have h2' := ((hj.mul hb.bound).div s.hg).mono (q := d) (by linarith)
    rw [ht.dx] at hdx
    have hf := (hdx.sub h2').add ((hw.div (v.num 4)).mono (q := d) (by linarith))
    rw [add_sub_cancel_right,sub_add_cancel,mul_comm] at hf
    have he0 := (((v.num 2).bound.mul hy).mono (q := d) (by linarith)).sub
      ((hf.cancel hy').mono (by linarith))
    rwa [sub_sub_cancel] at he0
  · obtain ⟨q,hq,hq0⟩ := (v.cases_small x 0).resolve_left hb
    have hyq : v.Bound y q := s.yb hq0 hq.bound
    have dyq := s.shift hx hm.bound s.field.my hyq
    have h1' := ((hj.mul hyq).div s.hg).mono (q := q+d) (by linarith)
    rw [ht.dy] at dyq
    have he := dyq.sub h1'
    rw [add_sub_cancel_right,mul_comm] at he
    have he' := ((he.cancel hq).mono (q := d) (by linarith)).add
      (((v.num 2).bound.mul hy).mono (by linarith))
    rwa [sub_add_cancel] at he'

theorem high_mass (hd : d < 0) (hm : v.Exact (w*m) d) (hx : v.Bound x d) : d ≤ -1 := by
  have hy := s.yb hd.le hx
  have hw := s.hw.bound
  have hg := s.hg.bound
  -- Bound S using the shifted angular rate, so its degree is at most that of wm.
  obtain ⟨T,J,ht⟩ := s.sys.flow
  have hT := s.mass_turn hd hm hx ht
  have hS : v.Bound (fS v.D w x y) d := by
    rw [ht.S]
    exact ((hg.mul hT).mono (by linarith)).add (((hw.mul hy).div (v.num 2)).mono (by linarith))
  have hA : v.Bound (fa v.D c w m x y) (d+d) :=
    (s.shift hx hm.bound s.field.mS hS).add
      (((v.real _).mul ((hm.bound.mul hy).sub (hx.mono (by linarith)))).mono (by linarith))
  have ha := s.shift hx hm.bound (s.field.mA c) hA
  rw [s.sys.arc.da] at ha
  by_contra! he
  have h1 := (hw.mul ha).small (q := 2*d) (by linarith)
  have h2 := (((hw.pow 2).mul (v.real (c.higher 2 2/2))).small
    (q := 2*d) (by push_cast; linarith))
  have h3 := ((((hw.mul (v.real (3*c.higher 1 3))).mul hm.bound).mul (v.real (2:ℝ)⁻¹)).small
    (q := 2*d) (by linarith))
  have h4 := (v.real (3*c.higher 0 4)).small (q := 2*d) (by linarith)
  have h5 := (((((v.num 2).bound.mul hw).mul hy).mono (q := d) (by linarith)).add
    ((hw.mul (v.real (2*c.I+c.P/2-1/2))).mono (by linarith))).sub
      ((v.real (c.I^2)).mono (by linarith))
  have h6 := (((hw.mul (v.real c.e)).mul (h5.add (hg.mono hd.le))).mul
    (v.real (4:ℝ)⁻¹)).small (q := 2*d) (by linarith)
  have h7 : v.Small (algebraMap ℝ K (3*c.higher 0 4)*(w*m)^2) (2*d) := by
    convert (((h1.sub h2).sub h3).sub h4).sub h6 using 1
    unfold fφ fG
    linear_combination -(algebraMap ℝ K (3*c.higher 0 4))*s.sys.arc.inv
  have hv := v.real_ne (mul_ne_zero (by norm_num : (3:ℝ) ≠ 0) s.sys.hv.ne')
  exact (hv.mul (hm.pow 2)).absurd (by push_cast; simpa using h7)

end ZeroPlace

end
end QS.RankMixed.MixedArc
