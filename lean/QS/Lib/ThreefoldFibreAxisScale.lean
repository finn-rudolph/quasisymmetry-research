module

public import QS.Lib.ThreefoldFibreAxisCurve
import Mathlib.Tactic.FieldSimp

/-! At a polar axis both x=1/v and q=a/v specialize to zero.
The square root of x compares q² and x without a discreteness assumption. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading
noncomputable section
variable {I : Ideal ChartRing} [I.IsPrime]

theorem axis_scale (P : InfinityPlace I) (s : Bool)
    (H : if s then ConicCentre P 1 0 else ConicCentre P 0 1) :
    ∃ x q : P.ring, P.residue x = 0 ∧ P.residue q = 0 ∧
      (q:Closure I)=(x:Closure I)*velocity I 0 ∧ (x:Closure I)*velocity I (freeIndex s)=1 := by
  have chart : ∃ (h : P.ring) (w : Fin 3 → P.ring), P.residue h=0 ∧
      (∀ i, (w i:Closure I)=(h:Closure I)*velocity I i) ∧ P.residue (w 0)=0 ∧
        P.residue (w (freeIndex s))=1 := by
    cases s
    · obtain ⟨h,w,hh,hw,hw0,_,hv⟩ := H.1
      exact ⟨h,w,hh,hw,hw0,by simpa [freeIndex] using hv⟩
    · obtain ⟨h,w,hh,hw,hw0,hv,_⟩ := H.1
      exact ⟨h,w,hh,hw,hw0,by simpa [freeIndex] using hv⟩
  obtain ⟨h,w,hh,hw,hw0,hv⟩ := chart
  obtain ⟨u,hu⟩ := (IsLocalRing.residue_ne_zero_iff_isUnit _).mp (hv ▸ one_ne_zero)
  let b : P.ring := ↑u⁻¹
  have hb : b*w (freeIndex s)=1 := by rw [← hu]; exact u.inv_mul
  refine ⟨b*h,b*w 0,by rw [map_mul,hh,mul_zero],by rw [map_mul,hw0,mul_zero],?_,?_⟩
  · change (b:Closure I)*(w 0:Closure I) = ((b:Closure I)*h)*_
    rw [hw,mul_assoc]
  · change ((b:Closure I)*h)*_ = 1
    rw [mul_assoc,← hw]; exact congrArg Subtype.val hb

theorem axis_compare (P : InfinityPlace I) (x q : P.ring) (hx : x ≠ 0) (h0 : P.residue x=0) :
    (∃ e b : P.ring, e ≠ 0 ∧ P.residue e=0 ∧ P.residue b=0 ∧ e*b=q ∧ e*e=x) ∨
    (q ≠ 0 ∧ ∃ W : P.ring, q*q*W=x) := by
  obtain ⟨z,hz⟩ := IsAlgClosed.exists_pow_nat_eq (x:Closure I) (by decide : 0<2)
  have hx' : (x:Closure I) ≠ 0 := fun h => hx (Subtype.ext h)
  have hz' : z ≠ 0 := fun h => hx' (by rw [← hz,h,zero_pow (by decide : 2 ≠ 0)])
  have hreg : z ∈ P.ring := by
    apply (P.ring.valuation_le_one_iff _).mp
    by_contra! h
    have ha := (P.ring.valuation_le_one_iff _).mpr x.property
    rw [← hz,map_pow] at ha
    exact (one_lt_pow₀ h (by decide : 2 ≠ 0)).not_ge ha
  let e : P.ring := ⟨z,hreg⟩
  have he : e*e=x := Subtype.ext (by change z*z = _; simpa only [sq] using hz)
  have he0 : P.residue e=0 := by
    rw [← he,map_mul,mul_self_eq_zero] at h0
    exact h0
  let b : Closure I := (q:Closure I)/z
  by_cases hn : b ∈ P.ring.nonunits
  · let B : P.ring := ⟨b,P.ring.nonunits_subset hn⟩
    exact Or.inl ⟨e,B,fun h => hz' (congrArg Subtype.val h),he0,
      (IsLocalRing.residue_eq_zero_iff _).mpr (P.ring.coe_mem_nonunits_iff.mp hn),
      Subtype.ext (by change z*((q:Closure I)/z) = _; field_simp),he⟩
  · have h := mt (P.ring.inv_mem_nonunits_iff (x := b⁻¹)).mpr (by simpa only [inv_inv] using hn)
    push_neg at h
    obtain ⟨hb,hi⟩ := h
    have hq : (q:Closure I) ≠ 0 := fun H => hb (by simp [b,H])
    refine Or.inr ⟨fun H => hq (congrArg Subtype.val H),(⟨_,hi⟩ : P.ring)^2,Subtype.ext ?_⟩
    change (q:Closure I)*q*((((q:Closure I)/z)⁻¹)^2) = _
    rw [← hz]
    field_simp

end
end QS.ThreefoldFibreProof
