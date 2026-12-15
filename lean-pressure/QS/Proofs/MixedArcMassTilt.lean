module

public import QS.Proofs.MixedArcMassRow
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

/-! Separate the isotropic leading part of the angular jets uniformly in d. -/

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

theorem tilt :
    ∃ (t : ℚ) (i : K), d ≤ t ∧ t ≤ 0 ∧ v.Bound x t ∧ v.Bound y t ∧
      v.Bound (y-i*x) (-t) ∧ (i=I ∨ i= -I) ∧ i^2 = -1 := by
  have hi : v.Exact I 0 := by
    have hn : I ≠ 0 := by
      intro he; have h := s.z.sys.hC.I_sq; rw [he] at h; norm_num at h
    exact ⟨hn,s.z.place.unit I (IntermediateField.subset_adjoin ℝ _ (by simp)) hn⟩
  rcases v.cases_bound x 0 with hx|⟨t,hx,ht⟩
  · have hy := s.z.yb le_rfl hx
    have hm := (hi.bound.mul hx).mono (q := 0) (by linarith)
    exact ⟨0,I,by linarith [s.hd],le_rfl,hx,hy,by simpa using hy.sub hm,.inl rfl,s.z.sys.hC.I_sq⟩
  have hy := s.z.yb ht.le hx.bound
  have h1 := (hi.mul hx)
  rw [zero_add] at h1
  have hg : v.Exact ((y+I*x)*(y-I*x)) 0 := by
    convert s.z.hg using 1
    linear_combination -x^2*s.z.sys.hC.I_sq
  rcases (hy.add h1.bound).cases with ha|ha
  · have hb : v.Exact (y-I*x) t := by
      have hh := (v.num 2).neg.mul h1
      rw [zero_add] at hh
      apply hh.of_diff
      convert ha using 1
      ring
    exact ⟨t,-I,hx.le s.hx,ht.le,hx.bound,hy,by simpa using (hg.of_mul_right hb).bound,
      .inr rfl,by rw [neg_sq,s.z.sys.hC.I_sq]⟩
  exact ⟨t,I,hx.le s.hx,ht.le,hx.bound,hy,by simpa using (hg.of_mul ha).bound,
    .inl rfl,s.z.sys.hC.I_sq⟩

theorem jets (a : K) (ma : a ∈ F) {t : ℚ} (ha : v.Bound a t) (n : ℕ) :
    v.Bound (v.D^[n] a) (n*d+t) := by
  have hh (j : ℕ) : v.D^[j] a ∈ F := by
    induction j with
    | zero => exact ma
    | succ j ih => rw [Function.iterate_succ_apply']; exact s.z.field.deriv _ ih
  induction n with
  | zero => simpa using ha
  | succ n ih =>
    rw [Function.iterate_succ_apply']
    exact (s.z.shift s.hx s.hm.bound (hh n) ih).mono (by push_cast; linarith)

end MassFiber

end
end QS.RankMixed.MixedArc
