module

public import QS.Proofs.MixedArcMassTilt
public import QS.Proofs.MixedArcMassDrift
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

/-! The uncancelled term −72 v w m f in row 42 forces ord m ≤ −3. -/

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

theorem estimate (lo : -2 ≤ d) :
    v.Bound (72*algebraMap ℝ K (c.higher 0 4)*w*m*f) (5*d-1) := by
  obtain ⟨t,i,dt,nt,hx,hy,he,hi,hs⟩ := s.tilt
  let q : MassScale K := ⟨v,d,t,lo,s.hd,dt,nt⟩
  have hi' : i ∈ F := by
    rcases hi with h|h <;> rw [h]
    exacts [s.z.field.mi, neg_mem s.z.field.mi]
  have di : v.D i = 0 := by
    rcases hi with h|h <;> rw [h]
    · exact s.z.sys.hC.deriv_I
    · rw [v.hd.neg,s.z.sys.hC.deriv_I,neg_zero]
  have he' (n : ℕ) : v.D^[n] (y-i*x) = v.D^[n] y - i*v.D^[n] x := by
    induction n with
    | zero => rfl
    | succ n ih =>
      simp only [Function.iterate_succ_apply',ih,v.hd.sub,v.hd.mul,di,zero_mul,zero_add]
  have hh : MassInputs q w iw m f i (fun n => v.D^[n] x) (fun n => v.D^[n] y) := by
    refine ⟨MassScale.same ?_,MassScale.same ?_,MassScale.same ?_,MassScale.same ?_,
      fun n => MassScale.same ?_,fun n => ?_, hs⟩
    · simpa [q,MassScale.degree] using s.z.hw.bound
    · simpa [q,MassScale.degree] using s.z.place.pole.bound
    · simpa [q,MassScale.degree] using s.mass_order.bound
    · simpa [q,MassScale.degree] using (s.f_order lo).bound
    · simpa [q,MassScale.degree] using s.jets x s.z.field.mx hx n
    · have hh := s.jets _ (sub_mem s.z.field.my (mul_mem hi' s.z.field.mx)) he n
      rw [he'] at hh
      have hb := s.jets y s.z.field.my hy n
      refine ⟨?_,?_,?_⟩
      · simpa [q,MassScale.degree] using hb
      · have h1 := hb.sub (hh.mono (by linarith))
        rw [sub_sub_cancel] at h1
        simpa [q,MassScale.degree] using h1
      · apply hh.mono
        simp [q,MassScale.degree]
        linarith
  have hu := hh.rem42 c
  unfold MassScale.Rem at hu
  rw [s.z.sys.arc.r42] at hu
  have h1 := (s.z.shift s.hx s.hm.bound s.z.field.my (s.z.yb (by linarith [s.hd]) s.hx)).add
    ((((v.num 2).bound.mul s.hx).mul (s.z.yb (by linarith [s.hd]) s.hx)).mono (by linarith))
  have h2 := ((((v.num 21).bound.mul s.z.hw.bound).mul h1).mul
    (s.drift_bound lo dt nt)).mono (q := 5*d-1) (by linarith)
  convert h2.add hu using 1
  simp only [Function.iterate_one, Function.iterate_zero_apply]
  ring

theorem high : d ≤ -2 := by
  by_contra! hl
  have h := ((((v.num 72).mul (v.real_ne s.z.sys.hv.ne')).mul s.z.hw).mul
    s.mass_order).mul (s.f_order hl.le)
  linarith [h.le (s.estimate hl.le)]

end MassFiber

end
end QS.RankMixed.MixedArc
