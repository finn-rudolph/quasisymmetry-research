module

public import QS.Proofs.MixedArcLog
public import QS.Proofs.MixedArcProjection
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

/-! At the independent surface take w of order one over the field of the norm G. -/

@[expose] public section

namespace QS.RankMixed.MixedArc

open QS.RankOne QS.MomentField QS.MixedArc

noncomputable section

variable {K : Type*} [Field K] [CharZero K] [Algebra ℝ K]

open QS.MomentField.Puiseux

structure ZeroPlace (v : Place K) (I : K) (c : Profile) (w iw m f x y : K)
    (F : IntermediateField ℝ K) : Prop where
  sys : System v.D I c w iw m f x y
  field : ClosedArc v.D I w m f x y F
  place : PairPlace v I (x^2+y^2) iw
  alg : ∀ a ∈ F, IsAlgebraic (pairBase I (x^2+y^2) iw) a

variable {v : Place K} {I w iw m f x y : K} {D : K → K} {c : Profile}
variable {F : IntermediateField ℝ K} {d : ℚ}


theorem at_zero (s : System D I c w iw m f x y) (h : ClosedArc D I w m f x y F)
    (ha : ∀ a ∈ F, IsAlgebraic (base I w (x^2+y^2)) a) :
    ∃ v : Place K, v.D = D ∧ ZeroPlace v I c w iw m f x y F := by
  let G := x^2+y^2
  have hg : G ∉ acl {w,I} := by
    rw [Set.pair_comm]
    exact fun he => s.norm_trans ((mem_acl _ _).mp he)
  have ht : Transcendental (IntermediateField.adjoin ℝ ({I} : Set K)) G :=
    fun he => hg (acl_mono (by simp) ((mem_acl _ _).mpr he))
  have hw : w ∉ acl {G,I} := outside (fun he => s.trans_w ((mem_acl _ _).mp he)) hg
  have hwi : iw⁻¹=w := (eq_inv_of_mul_eq_one_right (by rw [mul_comm];exact s.arc.inv : iw*w=1)).symm
  have hiw : Transcendental (unitBase I G) iw := by
    intro he
    apply hw
    rw [← hwi]
    exact (mem_acl _ _).mpr (in_closure.mp (inv_mem (in_closure.mpr he)))
  obtain ⟨o,ho,hk,hi⟩ := exists_order_pole hiw
  have hI : IntermediateField.adjoin ℝ ({I} : Set K) ≤ unitBase I G := by
    apply IntermediateField.adjoin.mono
    simp
  let v := constantsPlace s.hC.deriv s.hC.deriv_I o ho (fun a ha => hk a (hI ha))
  refine ⟨v,rfl,s,h,⟨s.hC.deriv_I,ht,hiw,hk,hiw.ne_zero,hi⟩,?_⟩
  have hle : base I w G ≤ pairBase I G iw := by
    apply IntermediateField.adjoin_le_iff.mpr
    intro a ham
    simp only [Set.mem_insert_iff,Set.mem_singleton_iff] at ham
    rcases ham with h1|h1|h1 <;> rw [h1]
    · exact unit_sub (IntermediateField.subset_adjoin ℝ _ (by simp))
    · rw [← hwi]; exact inv_mem (IntermediateField.subset_adjoin ℝ _ (by simp))
    · exact unit_sub (IntermediateField.subset_adjoin ℝ _ (by simp))
  intro a ham
  exact (mem_acl _ _).mp (acl_subset_of_subset
    (fun b hb => adjoin_subset_acl _ (hle (IntermediateField.subset_adjoin ℝ _ hb)))
    ((mem_acl _ _).mpr (ha a ham)))

namespace ZeroPlace

variable (s : ZeroPlace v I c w iw m f x y F)

include s


theorem hw : v.Exact w 1 := by
  have hh := s.place.pole.inv
  rw [show iw⁻¹=w from (eq_inv_of_mul_eq_one_right
    (by rw [mul_comm];exact s.sys.arc.inv : iw*w=1)).symm] at hh
  simpa using hh

theorem hg : v.Exact (x^2+y^2) 0 :=
  ⟨s.sys.hG,s.place.unit _ (IntermediateField.subset_adjoin ℝ _ (by simp)) s.sys.hG⟩

theorem mg : x^2+y^2 ∈ F := add_mem (pow_mem s.field.mx 2) (pow_mem s.field.my 2)

theorem dp : v.D (w*m) = 2*x*(w*m)+w+2*y := by
  rw [v.hd.mul,s.sys.arc.dw,s.sys.arc.dm]
  linear_combination 2*y*s.sys.arc.inv

theorem dg : v.D (x^2+y^2) = -(w*x+algebraMap ℝ K c.e*(w*m))/2 := by
  rw [norm_deriv v.hd s.sys.arc]; ring

theorem shift (hx : v.Bound x d) (hp : v.Bound (w*m) d) {a : K} {r : ℚ}
    (ma : a ∈ F) (ha : v.Bound a r) : v.Bound (v.D a) (r+d) := by
  have hz : v.D iw = (-2*x)*iw := by
    rw [eq_inv_of_mul_eq_one_right s.sys.arc.inv,v.hd.inv s.sys.hw,s.sys.arc.dw]
    have := s.sys.hw
    field_simp
  apply s.place.rate (s.alg _ ma) hz _ (((v.num 2).bound.neg.mul hx).mono (by linarith)) ha
  rw [s.dg]
  have hb := ((s.hw.bound.mul hx).mono (q := d) (by linarith)).add
    (((v.real c.e).mul hp).mono (by linarith))
  exact (hb.neg.div (v.num 2)).mono (by linarith)

end ZeroPlace

end
end QS.RankMixed.MixedArc
