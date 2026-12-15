module

public import QS.Proofs.ZeroJoinHighCurve
import Mathlib.Tactic.LinearCombination

/-! The first two pivot tests, including at points of inflection. -/

public section

namespace QS.Meridian.High.Join

variable {b : Join} {x : E3}

theorem eta_zero (hx : x ∈ b.S) : b.f.η x = 0 := by
  simp only [η,L,pair hx,zero_div,zero_mul]

theorem beta_eq (hx : x ∈ b.S) : (terms b.f).β x = b.f.k x := by
  simp only [terms,Pi.sub_apply,Pi.mul_apply,eta_zero hx,zero_mul,sub_zero]

theorem J_eq (hx : x ∈ b.S) : (terms b.f).J x = b.f.k x := by
  rw [Data.J,Pi.mul_apply,Pi.mul_apply,beta_eq hx]
  simp only [terms,Pi.neg_apply,Pi.mul_apply,Pi.add_apply,Pi.one_apply,eta_zero hx,add_zero]
  linear_combination b.f.k x * b.reg.ell_mul_b_rho (b.inside hx)

theorem delta_eq (hx : x ∈ b.S) : (terms b.f).Δ x = b.f.k x * b.f.k x := by
  simp only [Data.Δ,Data.γ,Pi.sub_apply,Pi.mul_apply,J_eq hx,beta_eq hx]
  simp only [terms,pair hx,zero_mul,sub_zero]

theorem trace_J (b : Join) : b.Trace (terms b.f).J :=
  have h := invariants b.reg
  b.trace_k.congr ((h.ci.mul h.β).mul h.f₀) fun _ hy => (J_eq hy).symm

theorem trace_delta (b : Join) : b.Trace (terms b.f).Δ := by
  have h := invariants b.reg
  have hγ := (h.A.mul h.H).mul h.c
  exact (b.trace_k.mul b.trace_k).congr ((h.β.mul b.trace_J.toInv).sub
    ((hγ.mul hγ).mul h.B)) fun _ hy => (delta_eq hy).symm

theorem J_visible (hx : x ∈ b.S) : Visible b.f x (terms b.f).J := by
  refine visible b.trace_J hx fun hz => b.curved hx ?_
  exact fun _ hy => (J_eq hy).symm.trans (hz hy)

theorem delta_visible (hx : x ∈ b.S) : Visible b.f x (terms b.f).Δ := by
  refine visible b.trace_delta hx fun hz => b.curved hx ?_
  intro y hy
  have h : b.f.k y * b.f.k y = 0 := (delta_eq hy).symm.trans (hz hy)
  exact mul_self_eq_zero.mp h

end QS.Meridian.High.Join
