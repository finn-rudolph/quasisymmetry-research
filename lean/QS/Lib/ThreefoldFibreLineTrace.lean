module

public import QS.Lib.ThreefoldFibreTrace
import Mathlib.LinearAlgebra.Basis.VectorSpace
import Mathlib.Algebra.Polynomial.Coeff
import Mathlib.Tactic.LinearCombination

/-! Coefficients of the velocity trace on an isolated affine line.
The coefficient of a in the derivative of cd times the intercept sum
has constant homogeneous part -1/2. -/

@[expose] public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading TStar.RegularChartPoint Polynomial
noncomputable section

structure LineTrace (R : Type) where
  t : R
  c : R
  d : R
  dl : R
  h : R
  hff : R
  κ : R
  g : R
  u : R
  v : R

namespace LineTrace
variable {R : Type} [Field R]
variable (r : LineTrace R)

abbrev p := r.c*r.d
abbrev Y := r.κ/(r.t*r.p)
abbrev H := r.u+r.v
abbrev σ := r.dl*r.t+2*(r.c-r.d)
abbrev τ := 2*(r.c+r.d)-r.dl*r.t
abbrev A := r.h-2*r.dl*r.t*r.c
abbrev n (s : Bool) := if s then r.c else r.d
abbrev u₁ (s : Bool) := if s then 0 else r.Y
abbrev v₁ (s : Bool) := if s then r.Y else 0

def row0 (w : R) := velocityRow r.t r.c r.d (r.dl/2*r.t) (-(r.dl/2)) (r.u+r.σ) (r.v-r.σ)
  w r.h r.hff (12*r.κ+4) r.g

def constantRate := r.row0 0/(8*r.p*r.t)-r.Y*r.A

def force (s : Bool) :=
  (r.p+3/(8*r.t))*(r.c+r.d)+r.dl*r.g/4*(r.d-r.c)+r.h*r.g/(4*r.t)+
    r.κ/(8*r.t^2*r.n s)+(if s then r.κ*r.dl/2 else 0)

def linearRate (s : Bool) := (r.force s)/r.p-(1/2+r.Y)*r.H

def map {S : Type} [Field S] (f : R →+* S) : LineTrace S :=
  ⟨f r.t,f r.c,f r.d,f r.dl,f r.h,f r.hff,f r.κ,f r.g,f r.u,f r.v⟩

theorem map_constantRate {S : Type} [Field S] (f : R →+* S) : f r.constantRate = (r.map f).constantRate := by
  simp only [constantRate,row0,map,velocityRow,p,Y,A,H,σ,map_div₀,map_pow,map_add,map_neg,map_sub,map_mul,map_ofNat,map_zero]

theorem map_linearRate {S : Type} [Field S] (f : R →+* S) (s : Bool) : f (r.linearRate s) = (r.map f).linearRate s := by
  cases s <;> simp only [linearRate,force,p,n,Y,H,map,Bool.false_eq_true,ite_true,ite_false,map_div₀,map_pow,
      map_add,map_neg,map_sub,map_mul,map_ofNat,map_one,map_zero]

variable [CharZero R]

theorem constant_trace (hn : r.p ≠ 0) (ht : r.t ≠ 0) :
    r.row0 (r.Y*r.A+r.constantRate) = 0 := by
  have hh (w : R) : r.row0 w=r.row0 0-8*r.p*r.t*w := by unfold row0 velocityRow p; ring
  rw [hh,constantRate,add_sub_cancel]
  generalize r.p = p at hn ⊢
  field_simp <;> ring

-- The five velocity-degree terms of the frozen trace cancel after substituting the isolated direction.
set_option maxHeartbeats 1400000 in
theorem rate (s : Bool) (a z : R) (ht : r.t ≠ 0) (hc : r.c ≠ 0) (hd : r.d ≠ 0)
    (H : velocityRow r.t r.c r.d (a+r.dl/2*r.t) (-(r.dl/2))
      (r.u₁ s*a+r.u+r.σ) (r.v₁ s*a+r.v-r.σ)
      (-r.Y*(r.τ-2*a+(r.Y*a+r.H))*a+r.Y*(r.A-a^2)+z)
      r.h r.hff (12*r.κ+4) r.g = 0) :
    z = r.linearRate s*a+r.constantRate := by
  have he : -8*r.p*r.t*(z-(r.linearRate s*a+r.constantRate)) =
      velocityRow r.t r.c r.d (a+r.dl/2*r.t) (-(r.dl/2))
      (r.u₁ s*a+r.u+r.σ) (r.v₁ s*a+r.v-r.σ)
      (-r.Y*(r.τ-2*a+(r.Y*a+r.H))*a+r.Y*(r.A-a^2)+z)
      r.h r.hff (12*r.κ+4) r.g := by
    cases s <;> simp only [u₁,v₁,n,Bool.false_eq_true,ite_false,ite_true,linearRate,constantRate,force,row0,
      velocityRow,p,Y,τ,σ,A,LineTrace.H] <;> field_simp [ht,hc,hd] <;> ring
  exact sub_eq_zero.mp ((mul_eq_zero.mp (he.trans H)).resolve_left
    (mul_ne_zero (mul_ne_zero (by norm_num) (mul_ne_zero hc hd)) ht))

end LineTrace

/-- Linear extraction of the constant and linear coefficient is defined on the entire ambient field.
Only its values on the polynomial subalgebra are prescribed. -/
theorem line_projections {L E : Type} [Field L] [Field E] [Algebra L E] (a : E) (ha : Transcendental L a) :
    ∃ f₀ f₁ : E →ₗ[L] L, ∀ b c : L, f₀ (algebraMap L E b*a+algebraMap L E c)=c ∧
      f₁ (algebraMap L E b*a+algebraMap L E c)=b := by
  let ι := (aeval (R := L) a).toLinearMap
  obtain ⟨g,hg⟩ := ι.exists_leftInverse_of_injective (LinearMap.ker_eq_bot.mpr (transcendental_iff_injective.mp ha))
  refine ⟨(lcoeff L 0).comp g,(lcoeff L 1).comp g,?_⟩
  intro b c
  let p : L[X] := C b*X+C c
  have H : g (algebraMap L E b*a+algebraMap L E c)=p := by
    have e := LinearMap.congr_fun hg p
    simpa only [ι,p,LinearMap.comp_apply,LinearMap.id_apply,AlgHom.toLinearMap_apply,map_add,map_mul,aeval_C,aeval_X] using e
  simp [H,p,coeff_C_mul_X,coeff_C]

end
end QS.ThreefoldFibreProof
