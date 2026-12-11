module

public import QS.Proofs.NineRowsGenericFibreC8
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.LinearCombination

/-! The remaining two face guards in M165 C8. The rational coefficients
of the quadratic and linear pair come from X89's collision_certificate.txt.
At g=k=0 the constant coefficient of the divided minor is -5670. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert TStar.Grading Polynomial
noncomputable section

def kFaceP {K : Type} [Field K] (y : K) :=
  42245543994977157120*y^2/49+1058599010304*y/245+81/16
def kFaceQ {K : Type} [Field K] (y : K) :=
  -(533313500219965440*y/7)-14487026688/35

theorem kface_no_common {K : Type} [Field K] [CharZero K] (y : K) :
    ¬(kFaceP y = 0 ∧ kFaceQ y = 0) := by
  rintro ⟨hp,hq⟩
  unfold kFaceQ at hq
  field_simp at hq
  have hy : y = -(14487026688 : K)/(5*533313500219965440) := by
    field_simp
    linear_combination -(1 / 7 : K)*hq
  rw [hy] at hp
  norm_num [kFaceP] at hp

theorem axial_guard {K : Type} [Field K] [CharZero K] :
    Cert.eval (fun _ => (0 : K)) (Direction.d135.eliminant.g.headD []) = -5670 ∧
    ∀ y : K, ¬((upolyOver (fun _ => (0:K)) Direction.d135.eliminant.f).eval y = 0 ∧
      (upolyOver (fun _ => (0:K)) Direction.d135.eliminant.g).eval y = 0) := by
  let τ := Int.castRingHom K
  have hc : Cert.eval (fun _ => (0:ℤ)) (Direction.d135.eliminant.g.headD []) = -5670 := by decide +kernel
  have hm (p : CPoly) : τ (Cert.eval (fun _ => (0:ℤ)) p) = Cert.eval (fun _ => (0:K)) p := by
    simp [Cert.eval,mono,map_list_sum,List.map_map,Function.comp_def,τ]
  constructor
  · rw [← hm,hc]; simp [τ]
  · apply no_common_face_root
    have H : elimEval (fun _ => (0:ℤ)) Direction.d135.eliminant.elim ≠ 0 := by decide +kernel
    have he := (map_ne_zero_iff τ Int.cast_injective).mpr H
    simpa only [map_elim,map_zero] using he

/-- The choice is made over the complex profile field before building the
radial model. Its guard survives every extension of that field. -/
def Direction.admissible (d : Direction) (k : TStar.Constants ℂ) : Prop :=
  if profileK k ≠ 0 then d = .d135 else if profileG k = 0 then d = .d135 else
    elimEval (fun _ => profileG k) d.guard ≠ 0

theorem exists_admissible (k : TStar.Constants ℂ) : ∃ d : Direction, d.admissible k := by
  by_cases hk : profileK k ≠ 0
  · exact ⟨.d135,by simp [Direction.admissible,hk]⟩
  by_cases hg : profileG k = 0
  · exact ⟨.d135,by simp [Direction.admissible,hk,hg]⟩
  obtain ⟨d,hd⟩ := choose_direction _ hg
  exact ⟨d,by simpa only [Direction.admissible,if_neg hk,if_neg hg] using hd⟩

end
end QS.NineRowsGenericFibreProof
