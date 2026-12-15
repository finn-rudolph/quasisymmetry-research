module

public import QS.Proofs.MixedArcZeroEuler
public import QS.Proofs.MixedArcPull
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

/-! A normalized angular rate at a pole of x over w zero. -/

@[expose] public section

namespace QS.RankMixed.MixedArc

open QS.RankOne QS.MomentField QS.MixedArc

noncomputable section

variable {K : Type*} [Field K] [CharZero K] [Algebra ℝ K]

structure SpinPole (v : Place K) (I : K) (c : Profile) (w iw m f x y : K)
    (F : IntermediateField ℝ K) (d : ℚ) (T J G g k : K) : Prop where
  z : ZeroPlace v I c w iw m f x y F
  hd : d < 0
  hx : v.Exact x d
  hp : v.Bound (w*m) 0
  state : Pull.State v.D I c w iw m f x y T J (w*g) G g k

variable {v : Place K} {I w iw m f x y : K} {D : K → K} {c : Profile}
variable {F : IntermediateField ℝ K} {d : ℚ}
variable {T J G g k : K}

namespace SpinPole

variable (s : SpinPole v I c w iw m f x y F d T J G g k)

include s


abbrev p (s : SpinPole v I c w iw m f x y F d T J G g k) : Germ K :=
  s.z.localTime s.hx (s.hp.small s.hd)

theorem eu : Euler s.p w := s.z.euler s.hx (s.hp.small s.hd)

theorem hw : s.p.Van w := ⟨s.z.field.mw,s.z.hw.bound.small (by norm_num)⟩
theorem hm : s.p.Reg (w*m) := ⟨mul_mem s.z.field.mw s.z.field.mm,s.hp⟩
theorem hG : v.Exact G 0 := by rw [← s.state.norm]; exact s.z.hg
theorem mG : G ∈ F := by rw [← s.state.norm]; exact s.z.mg
theorem rg : s.p.Reg G := ⟨s.mG,s.hG.bound⟩
theorem ig : s.p.Reg g := by
  have hh : s.p.Reg G⁻¹ := ⟨inv_mem s.mG,s.hG.inv.bound.mono (by norm_num)⟩
  rwa [← eq_inv_of_mul_eq_one_right s.state.heq] at hh

theorem ht : s.p.Van x⁻¹ := ⟨inv_mem s.z.field.mx,s.hx.inv.bound.small (by linarith [s.hd])⟩

theorem hy : s.p.Reg (y*x⁻¹) :=
  ⟨mul_mem s.z.field.my s.ht.mem,
    ((s.z.yb s.hd.le s.hx.bound).mul s.hx.inv.bound).mono (by linarith)⟩

theorem hβ : s.p.Reg (J/G) := by
  rw [s.state.beta]
  convert ((((s.p.real c.e).prod s.ig).prod s.hm).neg.prod (regular_frac s.p 4)) using 1; ring

theorem bT : v.Bound T d := by
  have hy0 := s.z.yb s.hd.le s.hx.bound
  have dy := s.z.shift s.hx.bound (s.hp.mono s.hd.le) s.z.field.my hy0
  rw [s.state.dy] at dy
  have hj : v.Bound (J/G*y) (d+d) := (s.hβ.bd.mul hy0).mono (by linarith [s.hd])
  have ht := dy.sub hj
  rw [add_sub_cancel_right,mul_comm] at ht
  have h := ((ht.cancel s.hx).mono (q := d) (by linarith)).add
      (((v.num 2).bound.mul hy0).mono (by linarith))
  rwa [sub_add_cancel] at h

theorem mT : T ∈ F := s.z.field.mT s.state.flow

theorem rT : s.p.Reg (T*x⁻¹) := ⟨mul_mem s.mT s.ht.mem,
  (s.bT.mul s.hx.inv.bound).mono (by linarith)⟩

theorem mk' : k ∈ F := by
  rw [(eq_div_iff s.hG.ne).mpr s.state.rate]
  exact div_mem (s.z.field.deriv _ s.z.field.mS) s.mG

theorem bk : v.Bound k (2*d) := by
  have hs : v.Bound (fS v.D w x y) d := by
    rw [s.state.flow.S,s.state.norm]
    have hy0 := s.z.yb s.hd.le s.hx.bound
    exact ((s.hG.bound.mul s.bT).mono (by linarith)).add
      (((s.z.hw.bound.mul hy0).div (v.num 2)).mono (by linarith))
  have hh := s.z.shift s.hx.bound (s.hp.mono s.hd.le) s.z.field.mS hs
  rw [← s.state.rate,mul_comm] at hh
  exact (hh.cancel s.hG).mono (by linarith)

theorem rk : s.p.Reg (k*(x⁻¹)^2) := ⟨mul_mem s.mk' (pow_mem s.ht.mem _),
  (s.bk.mul (s.hx.inv.bound.pow 2)).mono (by push_cast;linarith)⟩

theorem ra : s.p.Reg (fa v.D c w m x y*(x⁻¹)^2) := by
  unfold fa
  rw [← s.state.rate]
  have hv := s.rk.prod s.rg
  have hz := ((s.hm.prod s.hy).sub s.p.one).prod s.ht.term
  convert hv.add ((s.p.real (3*c.e/2)).prod hz) using 1
  have := s.hx.ne
  field_simp <;> ring

end SpinPole

end
end QS.RankMixed.MixedArc
