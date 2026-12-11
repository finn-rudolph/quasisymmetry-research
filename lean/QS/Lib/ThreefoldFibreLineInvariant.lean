module

public import QS.Lib.ThreefoldFibreLineMotion
import Mathlib.Tactic.LinearCombination

/-! The leading field fixes z=cd-κ/(2t). Multiplying the intercept sum by
cd gives a scalar equation with homogeneous exponent 1/4. -/

@[expose] public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading
noncomputable section
variable {L : Type} [Field L] [CharZero L] [Algebra ℂ L] {s : Bool} {r : LineTrace L}

abbrev LineTrace.w (r : LineTrace L) := r.t⁻¹
abbrev LineTrace.z (r : LineTrace L) := r.p-r.κ/2*r.w
abbrev LineTrace.pol (r : LineTrace L) (s : Bool) := if s then r.d else r.c

namespace LineMotion
variable (M : LineMotion r s)

theorem ξn : M.ξ (r.n s)=0 := by cases s <;> first | simpa [LineTrace.n,LineTrace.v₁] using M.ξd | simpa [LineTrace.n,LineTrace.u₁] using M.ξc

theorem ξp : M.ξ r.p=r.p*r.Y := by
  rw [LineTrace.p,M.ξ.leibniz,smul_eq_mul,smul_eq_mul,M.ξc,M.ξd]
  cases s <;> simp only [LineTrace.u₁,LineTrace.v₁,Bool.false_eq_true,ite_false,ite_true,LineTrace.p] <;> ring

theorem ζp : M.ζ r.p = r.p*r.H := by
  rw [LineTrace.p,M.ζ.leibniz,smul_eq_mul,smul_eq_mul,M.ζc,M.ζd]
  unfold LineTrace.H
  ring

theorem ξw (ht : r.t ≠ 0) : M.ξ r.w=2*r.w := by
  rw [LineTrace.w,M.ξ.leibniz_inv,smul_eq_mul,M.ξt]
  field_simp <;> ring

theorem ζw (ht : r.t ≠ 0) : M.ζ r.w= -r.w*r.τ := by
  rw [LineTrace.w,M.ζ.leibniz_inv,smul_eq_mul,M.ζt]
  field_simp

private theorem half_product_rate (D : Derivation ℂ L L) (κ w : L) (hκ : D κ=0) :
    D (κ/2*w)=κ/2*D w := by
  rw [D.leibniz,smul_eq_mul,smul_eq_mul,Derivation.leibniz_div_const _ _ _ (show D 2=0 from D.map_natCast 2),hκ]
  simp

theorem ξz (hk : M.ξ r.κ=0) (ht : r.t ≠ 0) (hp : r.p ≠ 0) : M.ξ r.z=0 := by
  rw [LineTrace.z,map_sub,M.ξp,half_product_rate _ _ _ hk,M.ξw ht]
  unfold LineTrace.Y LineTrace.w
  generalize r.p=p at hp ⊢
  field_simp <;> ring

theorem ζz (hk : M.ζ r.κ=0) (ht : r.t ≠ 0) : M.ζ r.z=r.p*r.H+r.κ/2*r.w*r.τ := by
  rw [LineTrace.z,map_sub,M.ζp,half_product_rate _ _ _ hk,M.ζw ht]; ring

theorem sum_equation (hp : r.p ≠ 0) : M.ξ (r.p*r.H)= -(r.p*r.H)/2+r.force s := by
  rw [M.ξ.leibniz,smul_eq_mul,smul_eq_mul,M.ξp,M.ξH,LineTrace.linearRate]
  generalize r.p=p at hp ⊢
  field_simp <;> ring

theorem ξτ (hd : M.ξ r.dl=0) : M.ξ r.τ=2*r.Y*r.pol s+2*r.dl*r.t := by
  rw [LineTrace.τ,map_sub,M.ξ.leibniz,M.ξ.leibniz,map_add,show M.ξ 2=0 from M.ξ.map_natCast 2,hd,M.ξt,M.ξc,M.ξd]
  cases s <;> simp only [smul_eq_mul,LineTrace.pol,LineTrace.u₁,LineTrace.v₁,Bool.false_eq_true,ite_false,ite_true] <;> ring

theorem constant_surface_equation (hk : M.ξ r.κ=0) (hk' : M.ζ r.κ=0) (hd : M.ξ r.dl=0)
    (ht : r.t ≠ 0) (hp : r.p ≠ 0) (hz : M.ζ r.z=0) :
    r.force s+5*r.κ/(4*r.t)*r.τ+r.κ/r.t*(r.Y*r.pol s+r.dl*r.t)=0 := by
  have H := M.ζz hk' ht
  rw [hz] at H
  have m : r.p*r.H= -(r.κ/2*r.w*r.τ) := by linear_combination -H
  have D := M.sum_equation hp
  rw [m,map_neg,M.ξ.leibniz,smul_eq_mul,smul_eq_mul,half_product_rate _ _ _ hk,M.ξw ht,M.ξτ hd] at D
  unfold LineTrace.w at D
  field_simp [ht] at D ⊢
  linear_combination -D

end LineMotion
end
end QS.ThreefoldFibreProof
