module

public import QS.Proofs.MixedArcZeroBounded
public import QS.Proofs.MixedArcDependentSetup
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

/-! When x has a larger pole than wm, D/x kills residues and the mass wm is bounded. -/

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

theorem yb (hd : d ≤ 0) (hx : v.Bound x d) : v.Bound y d := by
  apply bound_sq
  have hh := (s.hg.bound.mono (q := 2*d) (by linarith)).sub
    ((hx.pow 2).mono (by push_cast;linarith))
  rw [add_sub_cancel_left] at hh
  exact hh

theorem base_sub : unitBase I (x^2+y^2) ≤ F := by
  apply IntermediateField.adjoin_le_iff.mpr
  intro u hu
  simp only [Set.mem_insert_iff,Set.mem_singleton_iff] at hu
  rcases hu with h|h <;> rw [h]
  exacts [s.mg,s.field.mi]

variable (hx : v.Exact x d) (hp : v.Small (w*m) d)

def localTime (s : ZeroPlace v I c w iw m f x y F) (hx : v.Exact x d)
    (hp : v.Small (w*m) d) : Germ K where
  v := v
  F := F
  D := radial v.D x
  hd := radial_deriv v.hd x
  closed := fun _ ma => div_mem (s.field.deriv _ ma) s.field.mx
  preserve := fun ma ha => ((s.shift hx.bound hp.bound ma ha).div hx).mono (by linarith)

include hx hp

theorem slow_norm : (s.localTime hx hp).Van (radial v.D x (x^2+y^2)) := by
  refine ⟨div_mem (s.field.deriv _ s.mg) s.field.mx,?_⟩
  change v.Small (v.D _ / x) _
  rw [s.dg]
  have h1 := (s.hw.bound.mul hx.bound).small (q := d) (by linarith)
  have h2 := hp.mul (v.real c.e)
  rw [mul_comm,add_zero] at h2
  exact (((h1.add h2).neg.div (v.num 2)).div hx).mono (by linarith)

theorem quiet : Quiet (s.localTime hx hp) (unitBase I (x^2+y^2)) := by
  let p := s.localTime hx hp
  have hr {a : K} (ha : a ∈ unitBase I (x^2+y^2)) : p.Reg a := by
    refine ⟨s.base_sub ha,?_⟩
    by_cases h : a = 0
    · exact Or.inl h
    · exact Or.inr (s.place.unit _ ha h).ge
  refine ⟨s.base_sub,s.place.unit,?_⟩
  intro a ha
  change p.Van (p.D a)
  induction ha using IntermediateField.adjoin_induction with
  | mem a ha =>
    simp only [Set.mem_insert_iff,Set.mem_singleton_iff] at ha
    rcases ha with h|h <;> rw [h]
    · exact s.slow_norm hx hp
    · change p.Van (v.D I/x)
      rw [s.sys.hC.deriv_I,zero_div]; exact p.zero _
  | algebraMap r => rw [p.hd.const]; exact p.zero _
  | add a b _ _ a1 b1 => rw [p.hd.add]; exact a1.add b1
  | mul a b ha hb a1 b1 =>
    rw [p.hd.mul]
    exact (a1.prod (hr hb)).add (b1.smul (hr ha))
  | inv a ha a1 =>
    by_cases h0 : a = 0
    · rw [h0,inv_zero,p.hd.zero]; exact p.zero _
    rw [p.hd.inv h0]
    exact a1.neg.prod ((hr (inv_mem ha)).power 2)

theorem euler : Euler (s.localTime hx hp) w := by
  refine ⟨s.field.mw,s.hw,?_,?_⟩
  · change v.D w/x = 2*w
    rw [s.sys.arc.dw,mul_div_cancel_right₀ _ hx.ne]
  · intro a ha
    exact (s.quiet hx hp).on_curve ha s.place.pole (s.alg _ ha.mem)

theorem mass (hd : d < 0) : v.Bound (w*m) 0 := by
  have hy := s.yb hd.le hx.bound
  have hm : v.Bound (v.D m/x) (-1) := by
    rw [s.sys.arc.dm]
    have ht := (((v.num 2).bound.mul hy).mul s.place.pole.bound).mono (q := d-1) (by linarith)
    exact (((v.one.bound.mono (q := d-1) (by linarith)).add ht).div hx).mono (by linarith)
  have hr := (s.euler hx hp).primitive s.field.mm hm (by norm_num)
  exact (s.hw.bound.mul hr.bd).mono (by norm_num)

end ZeroPlace

end
end QS.RankMixed.MixedArc
