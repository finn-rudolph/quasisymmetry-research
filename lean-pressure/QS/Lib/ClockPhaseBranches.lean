module

public import QS.Lib.ClockPhaseGlobal
public import QS.Lib.ClockPhaseZero
public import QS.Lib.ClockPhaseUnit
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Two uses of the same pole count. In the Laurent case poles must
be over K=0. In the other case all poles have the same unit value. -/

@[expose] public section

namespace QS.ClockCurve.Curve.PhaseTest

open TaylorField LaurentSeries ActiveClock MomentField IntermediateField Ramification Branch
open scoped ComplexConjugate

noncomputable section

variable {u : Curve} {v w : Place} {a b d j r L : ℂ} {f g t : Ser}

theorem laurent_regular (ht : u.LaurentA r L) (hv : v.o u.z = 0) : u.A ∈ v.reg := by
  have hp (w : Place) (hw : w.o u.z = 0) : u.topA r L ∈ w.reg :=
    w.reg.mul_mem (w.reg.neg_mem (w.const _)) (w.reg.sub_mem
      (w.reg.add_mem (w.reg.mul_mem (w.const _) (w.reg.pow_mem (Or.inr hw.ge) _))
        (w.reg.mul_mem (w.const _) (Or.inr hw.ge)))
      (w.reg.mul_mem (w.const _) (Or.inr hw.ge)))
  have hb : laurentConj (u.topA r L) ∈ v.reg := by
    rw [← v.bar_mem]
    apply hp
    rw [u.phase.flip,hv,neg_zero]
  obtain ⟨a,_,he⟩ := ht
  have hh := v.reg.add_mem (v.reg.add_mem (v.const a) (hp v hv)) hb
  rw [← he,scaledA] at hh
  simpa only [inv_pow,inv_mul_cancel_left₀ (pow_ne_zero 2 u.cn)] using
    v.reg.mul_mem (v.reg.pow_mem (v.inv_const u.n) 2) hh

theorem bad_zero (h : Frame u r L) (hp : Bad u v) (ha : u.A ∈ v.reg) : v.small u.K := by
  by_contra hn
  have hu := le_of_not_gt (fun e => hn (Or.inr e))
  have hr := v.div_mem (v.reg.add_mem (v.reg.add_mem
    (v.reg.pow_mem (h.ordinary hp.1).1 2) (v.reg.pow_mem ha 2)) v.reg.one_mem) hu
  apply hp.2
  rw [← u.F_id,mul_right_comm,mul_div_cancel_right₀ _ u.nK] at hr
  simpa only [map_ofNat,mul_div_cancel_left₀ _ two_ne] using v.div_const hr 2

theorem Frame.multiple (h : Frame u r L) (hp : Bad u v) (ht : u.LaurentA r L) : False := by
  apply exclude h hp (k := 0)
  refine ⟨map_zero _,fun _ hb => Near.zero.mpr (bad_zero h hb (laurent_regular ht hb.1)),?_⟩
  intro w hw
  have ha := laurent_regular ht hw.1
  have hz := bad_zero h hw ha
  obtain ⟨j,hj⟩ := h.zero_signed hw hz ha
  refine ⟨j,hj,?_⟩
  by_cases hd : w.small (derivative ℂ u.K)
  · exact Or.inl ⟨hd,hz⟩
  obtain ⟨hg,hq,_⟩ := zero_test h hw hj ⟨hz,hd⟩ ha (u.real_g.mp h.real)
  exact Or.inr ⟨hg,hq⟩

theorem Frame.residue (h : Frame u r L) (hp : Bad u v) (hd : u.d₀ = 3)
    (hu : ∀ w, Bad u w → w.o u.K = 0) : False := by
  apply exclude h hp (k := 4*(u.d.profiles.I₂:ℂ)^2)
  refine ⟨by rw [map_mul,map_ofNat,map_pow,Complex.conj_ofReal],?_,?_⟩
  · intro w hw
    obtain ⟨j,hj⟩ := h.unit_signed hw (hu w hw)
    exact (unit_test h hw (hu w hw) hj (u.real_g.mp h.real) hd).1
  intro w hw
  obtain ⟨j,hj⟩ := h.unit_signed hw (hu w hw)
  exact ⟨j,hj,Or.inr (unit_test h hw (hu w hw) hj (u.real_g.mp h.real) hd).2⟩

end
end QS.ClockCurve.Curve.PhaseTest
