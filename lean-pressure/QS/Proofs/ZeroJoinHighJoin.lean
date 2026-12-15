module

public import QS.Proofs.ZeroJoinHighUniform
public import QS.Proofs.ZeroJoinStrain
public import QS.Proofs.ZeroJoinFacts

/-! The actual geometry used by the two coefficient tests. It no longer
contains the family of shrinking slabs or any assertions about modes. -/

@[expose] public section

namespace QS.Meridian.High

open Set Filter Topology
open scoped ContDiff
noncomputable section

structure Join where
  V : Set E3
  B : E3 → E3
  p : E3 → ℝ
  s : E3 → ℝ
  I : Set ℝ
  Φ : ℝ → E3 → E3
  K : E3 → E3
  Ψ : E3 → ℝ
  A : ℝ → ℝ
  a : ℝ → ℝ
  o : E3
  e : E3
  t : ℝ
  c : ℝ
  α : ℝ → ℝ
  U : Set E3
  setting : ZeroJoinSetting V B p s I Φ K Ψ A a o e t
  hc : ∀ x ∈ leaf V s t, Ψ x = c
  ha : α c = 0
  adapted : (reference o e Ψ α).Adapted U V Ψ s A
  inside : leaf V s t ⊆ U
  jets : ∀ x ∈ leaf V s t, ∀ i : ℕ,
    iteratedFDeriv ℝ i Ψ x = iteratedFDeriv ℝ i (orbitMean o e Ψ) x ∧
    iteratedFDeriv ℝ i B x = iteratedFDeriv ℝ i (reference o e Ψ α).star x

namespace Join

variable (b : Join)

abbrev f := reference b.o b.e b.Ψ b.α
abbrev S := leaf b.V b.s b.t
theorem reg : b.f.Regular b.U := b.adapted.regular
theorem compact : IsCompact b.S := b.setting.band.label.compact b.t b.setting.mem
theorem rotates : ∀ x ∈ b.S, ∀ φ, rotatePoint b.o b.e φ x ∈ b.S := b.setting.leaf_rotates

variable {b} {x : E3}

theorem flux (hx : x ∈ b.S) : b.f.ψ x = b.c := by
  have h := congrArg (fun u => u 0) (b.jets x hx 0).1
  simp only [iteratedFDeriv_zero_apply] at h
  exact h.symm.trans (b.hc x hx)

theorem pair (hx : x ∈ b.S) : b.f.A x = 0 := by
  rw [Meridian.A, flux hx]
  exact b.ha

theorem field (hx : x ∈ b.S) : b.B x = b.f.b x • b.f.T x := by
  have he := congrArg (fun u => u 0) (b.jets x hx 0).2
  simp only [iteratedFDeriv_zero_apply] at he
  rw [he,star,P,pitch_eq,pair hx,zero_mul,zero_smul,add_zero]

theorem strength (hx : x ∈ b.S) : ‖b.B x‖ = b.f.b x := by
  rw [field hx,norm_smul,b.reg.norm_T (b.inside hx),mul_one,Real.norm_eq_abs,
    abs_of_pos (b.reg.b_pos (b.inside hx))]

end Join
end
end QS.Meridian.High
