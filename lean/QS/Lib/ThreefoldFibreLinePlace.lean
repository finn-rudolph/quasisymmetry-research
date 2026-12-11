module

public import QS.Lib.ThreefoldFibreLineExpansion
public import QS.Lib.ThreefoldFibreLineValuation
import Mathlib.Tactic.LinearCombination

/-! At a pole of time over the invariant z-curve, a regular coefficient
and its scaled derivative are controlled by the z-speed. The fourth-power
identity gives the derivative bound for the homogeneous summand as well. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading
noncomputable section
variable {L : Type} [Field L] [Algebra ℂ L]

structure TimePlace (r : LineTrace L) where
  ring : ValuationSubring L
  base : ∀ b : ParameterCurve r.z, (b:L) ∈ ring
  pole : r.t ∉ ring

namespace TimePlace
variable {r : LineTrace L} (P : TimePlace r)

theorem constant (x : ℂ) : algebraMap ℂ L x ∈ P.ring := P.base (algebraMap ℂ (ParameterCurve r.z) x)

theorem rational (q : ℚ) : (q:L) ∈ P.ring := by
  have H := P.base (q:ParameterCurve r.z)
  change algebraMap (ParameterCurve r.z) L (q:ParameterCurve r.z) ∈ P.ring at H
  rwa [map_ratCast] at H

theorem small_w : r.w ∈ P.ring.nonunits := P.ring.inv_mem_nonunits_iff.mpr (Or.inr P.pole)

end TimePlace

namespace AtInfinity
variable (V : ValuationSubring L) (D : Derivation ℂ L L) (w : L)

structure Mild (x : L) : Prop where
  reg : x ∈ V
  rate : w*D x ∈ V.nonunits

namespace Mild
variable {V D w} {a b : L}

theorem add (ha : Mild V D w a) (hb : Mild V D w b) : Mild V D w (a+b) :=
  ⟨V.toSubring.add_mem ha.reg hb.reg,by rw [map_add,mul_add]; exact V.nonunits.add_mem ha.rate hb.rate⟩

theorem mul (ha : Mild V D w a) (hb : Mild V D w b) : Mild V D w (a*b) := by
  refine ⟨V.toSubring.mul_mem ha.reg hb.reg,?_⟩
  have eq : w*D (a*b)=(w*D b)*a+(w*D a)*b := by rw [D.leibniz,smul_eq_mul,smul_eq_mul]; ring
  rw [eq]
  exact V.nonunits.add_mem (small_mul V hb.rate ha.reg) (small_mul V ha.rate hb.reg)

end Mild

private theorem quartic_derivative [CharZero L] (a b t τ S : L) (ht : t ≠ 0) (ha : a ≠ 0)
    (h : b^4=a*t) (hD : D a=S) (dt : D t=t*τ) : D b=b/4*(S/a+τ) := by
  have H := congrArg D h
  rw [D.leibniz,D.leibniz_pow,hD,dt,smul_eq_mul,smul_eq_mul,smul_eq_mul,nsmul_eq_mul] at H
  norm_num at H
  field_simp [ha]
  apply mul_left_cancel₀ ht
  linear_combination b*H + (4*D b)*(h.symm)

theorem small_quartic_derivative [CharZero L] (b w t τ A : L) (ht : t ≠ 0) (hA : A=b^4*w)
    (hw : w=t⁻¹) (wt : w ∈ V.nonunits) (dt : D t=t*τ) (treg : w*τ ∈ V)
    (hreg : A ∈ V) (hi : A⁻¹ ∈ V) (Ad : w*D A ∈ V.nonunits) (four : (4:L)⁻¹ ∈ V) :
    w*b ∈ V.nonunits ∧ w^2*D b ∈ V.nonunits := by
  have b4 : b^4=A*t := by rw [hA,hw,mul_assoc,inv_mul_cancel₀ ht,mul_one]
  have wb : w*b ∈ V.nonunits := by
    apply fourth_small
    have eq : (w*b)^4=w*w*w*A := by rw [hA]; ring
    rw [eq]; exact small_mul V ((V.nonunits.mul_mem (V.nonunits.mul_mem wt wt) wt)) hreg
  refine ⟨wb,?_⟩
  by_cases bn : b=0
  · simp only [bn,map_zero,mul_zero]; exact V.nonunits.zero_mem
  have an : A ≠ 0 := hA ▸ mul_ne_zero (pow_ne_zero _ bn) (hw ▸ inv_ne_zero ht)
  have eq : w^2*D b=(w*b)*((4:L)⁻¹*((w*D A)*A⁻¹+w*τ)) := by
    rw [quartic_derivative D A b t τ (D A) ht an b4 rfl dt]
    ring
  rw [eq]
  exact small_mul V wb (V.toSubring.mul_mem four (V.toSubring.add_mem (V.toSubring.mul_mem (V.nonunits_subset Ad) hi) treg))

end AtInfinity

variable {s : Bool} {r : LineTrace L}
namespace LineExpansion
variable (e : LineExpansion r s)

include e in
theorem place : Nonempty (TimePlace r) := by
  obtain ⟨V,hV,hN⟩ := exists_pole (RingHom.id L) r.t e.time
  exact ⟨⟨V,hV,hN⟩⟩

end LineExpansion
end
end QS.ThreefoldFibreProof
