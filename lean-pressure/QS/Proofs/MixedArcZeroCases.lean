module

public import QS.Proofs.MixedArcZeroSimple
public import QS.Proofs.MixedArcZeroRegular
public import QS.Proofs.MixedArcZeroShear
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

/-! Surface alternatives at the zero of w. Only a simple pole with bounded regular parts or a dominant pole of wm remains. -/

@[expose] public section

namespace QS.RankMixed.MixedArc

open QS.RankOne QS.MomentField QS.MixedArc

noncomputable section

variable {K : Type*} [Field K] [CharZero K] [Algebra ℝ K]

variable {v : Place K} {I w iw m f x y : K} {D : K → K} {c : Profile}
variable {F : IntermediateField ℝ K} {d : ℚ}


structure SimpleFiber (v : Place K) (I : K) (c : Profile) (w iw m f x y : K)
    (F : IntermediateField ℝ K) (i T J G g k : K) : Prop where
  pole : SpinPole v I c w iw m f x y F (-1) T J G g k
  sign : i=I ∨ i= -I
  sq : i^2 = -1
  error : v.Exact (y-i*x) 1
  mpart : v.Bound (m+i*iw) 0
  angular : v.Bound T 0
  momentum : v.Bound (v.D (fS v.D w x y)) 0

structure MassFiber (v : Place K) (I : K) (c : Profile) (w iw m f x y : K)
    (F : IntermediateField ℝ K) (d : ℚ) : Prop where
  z : ZeroPlace v I c w iw m f x y F
  hm : v.Exact (w*m) d
  hx : v.Bound x d
  hd : d ≤ -1

namespace ZeroPlace

variable (s : ZeroPlace v I c w iw m f x y F)

include s


theorem simple_fiber (hp : v.Bound (w*m) 0) :
    ∃ i T J G g k, SimpleFiber v I c w iw m f x y F i T J G g k := by
  rcases v.cases_bound x 0 with hb|⟨q,hx,hd⟩
  · exact (s.bounded_false hb hp).elim
  obtain ⟨T,J,ht⟩ := s.sys.flow
  let G := x^2+y^2
  let k := v.D (fS v.D w x y)/G
  have hg : G ≠ 0 := s.hg.ne
  have st : SpinPole v I c w iw m f x y F q T J G G⁻¹ k :=
    ⟨s,hd,hx,hp,s.sys,ht,rfl,mul_inv_cancel₀ hg,by rw [mul_assoc,inv_mul_cancel₀ hg,mul_one],
      div_mul_cancel₀ _ hg⟩
  have eq := st.simple
  subst q
  obtain ⟨i,hi,hs,hy⟩ := st.sign
  exact ⟨i,T,J,G,G⁻¹,k,st,hi,hs,by simpa using st.small_part hi hs hy,
    (st.regular_mass hi hs hy rfl).bd,st.bounded_T hi hs hy rfl,st.bounded_A hi hs hy rfl⟩

theorem cases :
    (∃ i T J G g k, SimpleFiber v I c w iw m f x y F i T J G g k) ∨
      ∃ d, MassFiber v I c w iw m f x y F d := by
  rcases v.cases_bound (w*m) 0 with hp|⟨q,hq,hd⟩
  · exact .inl (s.simple_fiber hp)
  rcases v.cases_bound x q with hx|⟨d,hx,hdx⟩
  · exact .inr ⟨q,s,hq,hx,s.high_mass hd hq hx⟩
  exact .inl (s.simple_fiber (s.mass hx (hq.bound.small hdx) (hdx.trans hd)))

end ZeroPlace

end
end QS.RankMixed.MixedArc
