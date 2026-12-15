module

public import QS.Proofs.AlgFastBranchSites
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! The invariant ℓ section and the elementary differential identities
on the signed affine chart. The two polar accelerations are treated
separately. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Signed

noncomputable section

variable {w : Polar} (u : Signed w)

theorem norm₀ : u.c₀ ^ 2 = u.ℓ * (u.y₀ * (1-u.t₀^2)) := by
  apply Subtype.ext
  change w.c^2 = w.ell * (w.Y*(1-u.t^2))
  rw [t,mul_pow,u.sign,show (1:Germ)- -1*w.v^2 = 1+w.v^2 by ring]
  change w.c^2 = w.ell*w.coef
  rw [← w.coefficient u.hp,Polar.ell]
  have hk := w.hk.ne_zero
  field_simp

theorem dell (hp : w.p ≠ 0) : w.D w.ell = 2*(w.x-1)*w.ell := by
  have hi : w.D w.k⁻¹ = (w.x-1)*w.k⁻¹ := by
    have hh := inv_mul_cancel₀ w.hk.ne_zero
    have hd := congrArg w.D hh
    rw [w.D.leibniz,smul_eq_mul,smul_eq_mul,w.apply w.k,w.dk,w.D.map_one_eq_zero] at hd
    apply mul_left_cancel₀ w.hk.ne_zero
    unfold Polar.x
    linear_combination hd - w.k*w.k⁻¹*w.cp hp
  rw [Polar.ell,pow_two,w.D.leibniz,smul_eq_mul,hi]
  ring

def xRate (n : u.horizon) :=
  u.x₀^2 + u.c₀^2*(-u.ℓ^2*n^2+n^2) -
    2*u.ℓ*n*(u.c₀*algebraMap ℂ _ u.j*u.t₀) - u.rate₀*u.x₀

theorem xRate_val (n : u.horizon) (hn : n.val = w.n) : (u.xRate n).val = w.D w.x := by
  simp only [xRate,rate₀,Subalgebra.coe_sub,Subalgebra.coe_add,Subalgebra.coe_mul,
    Subalgebra.coe_neg,Subalgebra.coe_pow,hn]
  change w.x^2 + w.c^2*(-w.ell^2*w.n^2+w.n^2) - 2*w.ell*w.n*(w.c*u.J*u.t) -
    (w.a-u.b*u.t)*w.x = _
  rw [u.rate,Polar.x,w.D.leibniz,smul_eq_mul,smul_eq_mul,w.dc u.hp,w.apply w.X,w.dx,Tilt.W]
  unfold Polar.ell t Polar.v
  linear_combination -2*w.k⁻¹^2*w.n*w.c^2*w.T*u.sign

structure Regular : Prop where
  n : w.n ∈ u.horizon
  a : w.D w.a ∈ u.horizon
  s : w.D u.s ∈ u.horizon

variable {u} (h : u.Regular)

namespace Regular

include h in
theorem closed : ∀ x ∈ u.horizon, w.D x ∈ u.horizon := by
  have hl : w.a-w.B*w.v ∈ u.horizon := by
    rw [← u.rate]
    exact u.rate₀.property
  apply closedOn w (show u.horizon = Algebra.adjoin ℂ u.basic from rfl)
  intro z hz
  simp only [basic,Set.mem_insert_iff,Set.mem_singleton_iff] at hz
  rcases hz with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl
  · rw [← u.xRate_val ⟨w.n,h.n⟩ rfl]; exact (u.xRate _).property
  · rw [u.dt]; exact (u.b₀*(u.t₀^2-1)).property
  · exact h.a
  · rw [u.db]; exact (u.s₀-u.rate₀*u.b₀).property
  · exact h.s
  · rw [w.dy u.hp]; exact (2*(1-u.x₀-u.a₀)*u.y₀).property
  · rw [w.dc u.hp]; exact mul_mem (neg_mem hl) u.c₀.property
  · rw [dell u.hp]; exact (2*(u.x₀-1)*u.ℓ).property

def δ := chartD w u.horizon h.closed

theorem val (a : u.horizon) : (h.δ a).val = w.D a.val := rfl
theorem dx : h.δ u.x₀ = u.xRate ⟨w.n,h.n⟩ := Subtype.ext (u.xRate_val _ rfl).symm
theorem dt : h.δ u.t₀ = u.b₀*(u.t₀^2-1) := Subtype.ext u.dt
theorem db : h.δ u.b₀ = u.s₀-u.rate₀*u.b₀ := Subtype.ext u.db
theorem dy : h.δ u.y₀ = 2*(1-u.x₀-u.a₀)*u.y₀ := Subtype.ext (w.dy u.hp)
theorem dc : h.δ u.c₀ = -u.rate₀*u.c₀ := by
  apply Subtype.ext
  change w.D w.c = -(w.a-u.b*u.t)*w.c
  rw [u.rate,w.dc u.hp]
theorem dl : h.δ u.ℓ = 2*(u.x₀-1)*u.ℓ := Subtype.ext (dell u.hp)

end Regular

end

end QS.ParticularAlg.Fast.Branch.Signed
