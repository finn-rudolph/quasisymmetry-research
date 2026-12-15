module

public import QS.Proofs.TransverseInvDouble
public import QS.Proofs.TransverseInvWeightN1
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Companion 13. At a resonance a pole of G is incompatible with
the initial C and N rows at weight one. -/

@[expose] public section

namespace QS.RankTransverse.V

open QS.MomentField IsLocalRing

noncomputable section

variable {L : Type*} [Field L] [CharZero L] {f : Frame L} {θ : ℚ}

set_option maxHeartbeats 1800000 in -- weight-one C at p = X
theorem Limit.ordinaryC (h : Limit f θ 1) (z : f.Z = -(θ:L))
    (d : Params L) (c : weightC1 d f = 0) (g : f.Z^2+f.T 0^2 ≠ 0) : f.T 0 = 0 := by
  have e : -216*f.Z^2*(f.Z^2+f.T 0^2)*f.T 0 = 0 := by
    norm_num [weightC1,weightC1_0,weightC1_1,weightC1_2,weightC1_3,weightC1_4,
      h.E,h.P,h.T 1,h.T 2,h.T 3,falling,z] at c
    rw [z]
    linear_combination c
  exact (mul_eq_zero.mp e).resolve_left
    (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 2 h.nz)) g)

set_option maxRecDepth 8192 in
set_option maxHeartbeats 9000000 in -- only the homogeneous part without T survives
theorem Limit.ordinaryN (h : Limit f θ 1) (z : f.Z = -(θ:L))
    (d : Params L) (n : weightN1 d f = 0) (t : f.T 0 = 0) : False := by
  have t' : ∀ i, f.T i = 0 := fun i => (h.T i).trans (by rw [t,mul_zero])
  have e : -69120*f.Z^7 = 0 := by
    simp only [weightN1, weightNg0, weightNg0_0, weightNg0_1, weightNg0_2, weightNg0_3, weightNg0_4,
      weightNg0_5, weightNg0_6, weightNg0_7, weightNg0_8, weightNg0_9, weightNg1, weightNg1_0,
      weightNg1_1, weightNg1_2, weightNg1_3, weightNg1_4, weightNg1_5, weightNg1_6, weightNg1_7,
      weightNg1_8, weightNg1_9, weightNg1_10, weightNg1_11, weightNg1_12, weightNg1_13, weightNg2,
      weightNg2_0, weightNg2_1, weightNg2_2, weightNg2_3, weightNg2_4, weightNg2_5, weightNg2_6,
      weightNg2_7, weightNg2_8, weightNg3, weightNg3_0, weightNg3_1, weightNg3_2, weightNg3_3,
      h.E,t',zero_pow (by decide : 2 ≠ 0),zero_pow (by decide : 3 ≠ 0),
      zero_pow (by decide : 4 ≠ 0),zero_pow (by decide : 5 ≠ 0),zero_pow (by decide : 6 ≠ 0),
      zero_pow (by decide : 7 ≠ 0),zero_mul,mul_zero,zero_add,add_zero] at n
    norm_num [h.P,falling,z] at n
    rw [z]
    linear_combination n
  exact mul_ne_zero (by norm_num) (pow_ne_zero 7 h.nz) e

variable {F : Type*} [Field F] [CharZero F] [Algebra ℝ F] {o : F → ℚ}
variable {z : Jet F} {J u : F} {σ : ℚ}

theorem Resonant.regular (h : Resonant z o J u θ σ) (hq : z.Q = 0) (hc : z.C = 0)
    (hn : z.N = 0) : OrdGe o z.G 0 := by
  right
  by_contra! ng
  let v := h.over
  letI : CharZero (ResidueField v.W) := v.char
  have b := h.double hq hc
  have ig := h.indicial hq b ng
  have t := v.components ((OrdGe.of_eq ig).mono (by linarith : 2*(-θ) ≤ -(2*θ)))
    (OrdGe.of_eq h.velocity.2) le_rfl
  obtain ⟨d,hd,_⟩ := h.params h.fixed
  obtain ⟨s,hs,l⟩ := h.weighted (j := 1) (by simpa using t)
  have c : weightC1 d s = 0 := by
    apply v.W.subtype_injective
    rw [map_weightC1,hd,hs,z.weightC1_eq,hc,mul_zero,map_zero]
  have n : weightN1 d s = 0 := by
    apply v.W.subtype_injective
    rw [map_weightN1,hd,hs,z.weightN1_eq,hn,mul_zero,map_zero]
  have c0 := congrArg (residue v.W) c
  have n0 := congrArg (residue v.W) n
  rw [map_weightC1,map_zero] at c0
  rw [map_weightN1,map_zero] at n0
  have x : (s.map (residue v.W)).Z = -(θ:ResidueField v.W) := by
    have e : s.Z.val = u⁻¹*z.X := congrArg Frame.Z hs
    rw [← Rat.cast_neg]
    exact v.red_rat (e.symm ▸ (show Higher o (u⁻¹*z.X-((-θ:ℚ):F)) 0 from h.tilt_near b))
  apply l.ordinaryN x _ n0
  apply l.ordinaryC x _ c0
  have p : (s.P 0).val = u⁻¹*z.p := by simpa [Frame.map,Jet.weighted] using congrArg (fun m => Frame.P m 0) hs
  have t' : (s.T 0).val = u⁻¹*z.T := by simpa [Frame.map,Jet.weighted] using congrArg (fun m => Frame.T m 0) hs
  have m : ((s.P 0)^2+(s.T 0)^2).val = (u⁻¹)^2*z.G := by
    change (s.P 0).val^2+(s.T 0).val^2 = _
    rw [p,t',Jet.G]
    ring
  have r := pow_ne_zero 2 (inv_ne_zero h.u_ne)
  have nz : residue v.W ((s.P 0)^2+(s.T 0)^2) ≠ 0 := by
    apply v.red_unit
    · rw [m]; exact mul_ne_zero r h.spin
    · rw [m,v.mul _ _ r h.spin,v.pow (inv_ne_zero h.u_ne),h.tilt_ord,ig]
      norm_num
  have e : residue v.W (s.P 0) = residue v.W s.Z := by
    have e0 := l.P 0
    simp only [falling,Rat.cast_one,one_mul] at e0
    exact e0
  rw [map_add,map_pow,map_pow,e] at nz
  exact nz

end

end QS.RankTransverse.V
