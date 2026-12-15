module

public import QS.Proofs.TransverseAlgCoeff
public import QS.Proofs.TransverseAlgForced
public import QS.Proofs.TransverseInvFalling
import QS.Lib.MomentFieldPowerPlace
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! Companion 13. X199/signed at K infinity. Apply the power rule on a
finite subextension only. This is before algebraicity of the tilt. -/

@[expose] public section

namespace QS.RankTransverse.V

open QS.MomentField Polynomial

noncomputable section

variable {F : Type*} [Field F] [CharZero F] [Algebra ℝ F]

namespace Tilt

variable {z : Jet F} {J : F} {o : F → ℚ}

theorem log_rule (h : Flow z) (hk : z.D z.K ≠ 0) (hj : J^2 = -1)
    (v : Over o) (pole : o z.K = -1)
    {f : F} (hf : f ∈ coeff z J) (nf : f ≠ 0) :
    Higher o (z.euler f/f + 2*(o f:F)) 0 := by
  let L := IntermediateField.adjoin ℝ ({J,z.K,f} : Set F)
  have sub : L ≤ coeff z J := by
    apply IntermediateField.adjoin_le_iff.mpr
    intro a ha
    simp only [Set.mem_insert_iff,Set.mem_singleton_iff] at ha
    rcases ha with rfl|rfl|rfl
    · exact base_sub (IntermediateField.subset_adjoin ℝ _ (by simp))
    · exact coeffK
    · exact hf
  have k : z.K ∈ L := IntermediateField.subset_adjoin ℝ _ (by simp)
  have i : J ∈ L := IntermediateField.subset_adjoin ℝ _ (by simp)
  have x : f ∈ L := IntermediateField.subset_adjoin ℝ _ (by simp)
  have nk := left_ne_zero_of_mul_eq_one h.unit
  have nr : z.euler z.K ≠ 0 := by rw [h.eulerK hk]; exact mul_ne_zero two_ne_zero nk
  obtain ⟨u,θ,σ,ps,nu,ou,rule⟩ := exists_power_rule_data h.euler hj
    (h.euler.deriv_eq_zero_of_sq_eq_neg_one hj) i
    ⟨{J,z.K,f},by simp,rfl⟩ k nr (fun _ ha => mem.mp (sub ha)) v.toIsOrder
    (v.complex hj) ⟨z.K,k,nk,by rw [pole]; norm_num⟩
  have t := rule z.K k nk
  rw [h.eulerK hk,pole,Rat.cast_neg,Rat.cast_one,neg_one_mul] at t
  have hr := v.add_exact (mul_ne_zero (neg_ne_zero.mpr nu) nk)
    (show o (-u*z.K) = -1-θ by
      rw [v.mul _ _ (neg_ne_zero.mpr nu) nk,v.neg nu,ou,pole]
      ring) t (by linarith)
  rw [add_sub_cancel,v.mul _ _ two_ne_zero nk,v.numOrd 2,pole] at hr
  have th : θ = 0 := by linarith [hr.2]
  subst θ
  have b : OrdGe o (2+u) σ := by
    have a := v.ge_div t nk
    rw [show (2*z.K - -u*z.K)/z.K = 2+u by field_simp; ring,pole] at a
    exact a.mono (by linarith)
  have a := v.ge_div (rule f x nf) nf
  rw [show (z.euler f - (o f:F)*u*f)/f = z.euler f/f - (o f:F)*u by
    rw [sub_div,mul_div_cancel_right₀ _ nf]] at a
  have c : OrdGe o ((o f:F)*(2+u)) σ := (v.ge_mul (v.rational _) b).mono (by linarith)
  refine ⟨σ,ps,?_⟩
  rw [show z.euler f/f+2*(o f:F) = z.euler f/f - (o f:F)*u + (o f:F)*(2+u) by ring]
  exact v.ge_add (a.mono (by linarith)) c

def excess (z : Jet F) := offset z / z.K
def radialRate (z : Jet F) := 4*z.euler (excess z) + 8*excess z

theorem excess_mem (hg : z.G ∈ coeff z J) : excess z ∈ coeff z J :=
  div_mem (add_mem hg (div_mem coeffK (ofNat_mem _ 4))) coeffK

theorem radial_zero (h : Flow z) (hk : z.D z.K ≠ 0) (hb : radialRate z = 0) :
    z.D (offset z) = 0 := by
  have nk := left_ne_zero_of_mul_eq_one h.unit
  have a := congrArg z.euler (div_mul_cancel₀ (offset z) nk)
  rw [h.euler.mul,h.eulerK hk] at a
  have ho : z.euler (offset z) = 0 := by
    unfold radialRate excess at hb
    linear_combination z.K/4*hb - a
  exact (div_eq_zero_iff.mp ho).resolve_right (fun e => hk (by rw [h.dK,e,mul_zero]))

/-- On the signed boundary X/p=0, Q gives the exact differential
identity in the algebraic field if the rate is nonzero. Only the sign
of the rational limit of w is used. -/
structure Signed (z : Jet F) (o : F → ℚ) : Prop where
  limit : Higher o (excess z) 0
  rate : ∃ (w : F) (q : ℚ), q ≤ 0 ∧ Higher o (w - (q:F)) 0 ∧
    z.euler (radialRate z) = -w * radialRate z

theorem Signed.force (h : Flow z) (hk : z.D z.K ≠ 0) (hj : J^2 = -1)
    (hg : z.G ∈ coeff z J) (v : Over o) (pole : o z.K = -1) (s : Signed z o) :
    z.D (offset z) = 0 := by
  apply radial_zero h hk
  have f := excess_mem hg
  by_cases ne : excess z = 0
  ·
    simp only [radialRate,ne,h.euler.zero,mul_zero,add_zero]
  have l := log_rule h hk hj v pole f ne
  have a : OrdGe o (z.euler (excess z) / excess z) 0 := by
    have t := v.ge_sub l.ge ((v.ge_mul (v.num 2) (v.rational (o (excess z)))).mono (by norm_num))
    rwa [add_sub_cancel_right] at t
  have b : Higher o (z.euler (excess z)) 0 := by
    have t := s.limit.mul v a
    rwa [add_zero,mul_div_cancel₀ _ ne] at t
  have g : Higher o (radialRate z) 0 := by
    have t := (b.mul v (v.num 4)).add v (s.limit.mul v (v.num 8))
    rwa [add_zero,mul_comm _ (4:F),mul_comm _ (8:F)] at t
  have m : radialRate z ∈ coeff z J :=
    add_mem (mul_mem (ofNat_mem _ 4) (closed h hk hj _ f)) (mul_mem (ofNat_mem _ 8) f)
  by_contra hn
  obtain ⟨w,q,hq,hw,r⟩ := s.rate
  have c := log_rule h hk hj v pole m hn
  rw [r,mul_div_cancel_right₀ _ hn] at c
  have t := c.add v hw
  let u := 2*o (radialRate z)-q
  have nu : u ≠ 0 := by unfold u; linarith [g.lt hn]
  rw [show -w+2*(o (radialRate z):F)+(w-(q:F)) = (u:F) by unfold u; push_cast; ring] at t
  exact (t.lt (Rat.cast_ne_zero.mpr nu)).ne
    (IsPowerRule.ord_ratCast (v.complex hj) nu).2.symm

end Tilt

end

end QS.RankTransverse.V
