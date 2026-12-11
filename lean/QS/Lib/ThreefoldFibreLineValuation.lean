module

public import QS.Lib.ThreefoldFibreLineInvariant
import Mathlib.RingTheory.LocalRing.ResidueField.Basic
import Mathlib.Tactic.LinearCombination

/-! Scaling the constant coefficient of the velocity trace at t=∞.
If both logarithmic velocities are o(t) and their derivative sum is
o(t²), the surviving coefficient is 4δ²cd. -/

@[expose] public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading TStar.RegularChartPoint
noncomputable section

namespace AtInfinity
variable {L : Type} [Field L] (V : ValuationSubring L)

theorem small_mul {a b : L} (ha : a ∈ V.nonunits) (hb : b ∈ V) : a*b ∈ V.nonunits := by
  apply V.mem_nonunits_iff.mpr
  rw [map_mul]
  have H := mul_le_mul_of_nonneg_left ((V.valuation_le_one_iff _).mpr hb) (show 0 ≤ V.valuation a from zero_le)
  rw [mul_one] at H
  exact H.trans_lt (V.mem_nonunits_iff.mp ha)

theorem mul_small {a b : L} (ha : a ∈ V) (hb : b ∈ V.nonunits) : a*b ∈ V.nonunits :=
  mul_comm b a ▸ small_mul V hb ha

theorem inv_regular {a : L} (ha : a ∉ V.nonunits) : a⁻¹ ∈ V :=
  by_contra fun h => ha (V.mem_nonunits_iff_or.mpr (Or.inr h))

theorem unit_not_small {a : L} (ha : a ≠ 0) (hi : a⁻¹ ∈ V) : a ∉ V.nonunits := by
  rw [V.mem_nonunits_iff_or]; exact not_or.mpr ⟨ha,not_not.mpr hi⟩

theorem fourth_small {a : L} (h4 : a^4 ∈ V.nonunits) : a ∈ V.nonunits := by
  by_contra h
  have hi := inv_regular V h
  have hn : a ≠ 0 := fun e => h (e ▸ V.nonunits.zero_mem)
  have H := small_mul V h4 (V.pow_mem hi 3)
  apply h
  convert H using 1
  field_simp

/-- Scaled logarithmic velocities and scaled sum acceleration are U,V,W.
X and b are the scaled mean velocity and its constant coefficient. -/
def trace {R : Type} [CommRing R] (w c d X b U V W h f o g : R) :=
  let S := c+d
  let Y := c-d
  let H := U+V
  w^2*(c*U+d*V+3*S*X+2*h*g*X)+w^3*(f-5*h)+w*(o-4)*X^2+
    w*b^2*(4-o-4*S*g)+w*b*Y*(w*(4*o-18)+4*g*X)+
    c*d*(-8*H^2+4*H*b-16*H*S*w-4*H*X-8*V*b-8*W+16*b^2-24*b*Y*w+8*S*X*w+4*h*w^2)

theorem map_trace {A B : Type} [CommRing A] [CommRing B] (i : A →+* B) (w c d X b U V W h f o g : A) :
    i (trace w c d X b U V W h f o g)=trace (i w) (i c) (i d) (i X) (i b) (i U) (i V) (i W)
      (i h) (i f) (i o) (i g) := by simp only [trace,map_mul,map_sub,map_pow,map_add,map_neg,map_ofNat]

theorem trace_scale (t c d X b U V W h f o g : L) (ht : t ≠ 0) :
    trace t⁻¹ c d X b (t⁻¹*U) (t⁻¹*V) (t⁻¹^2*W) h f o g =
      t⁻¹^3*velocityRow t c d (t*X) b U V W h f o g := by
  unfold trace velocityRow
  field_simp [ht]; ring

theorem trace_impossible [CharZero (IsLocalRing.ResidueField V)] (t c d X b U W Z h f o g : L)
    (ht : t ≠ 0) (hrow : velocityRow t c d (t*X) b U W Z h f o g=0)
    (wt : t⁻¹ ∈ V.nonunits) (hc : c ∈ V) (hd : d ∈ V) (hP : c*d ∉ V.nonunits)
    (hX : X ∈ V) (hb : b ∈ V) (bn : b ∉ V.nonunits)
    (hU : t⁻¹*U ∈ V.nonunits) (hW : t⁻¹*W ∈ V.nonunits) (hZ : t⁻¹^2*Z ∈ V.nonunits)
    (hh : h ∈ V) (hf : f ∈ V) (ho : o ∈ V) (hg : g ∈ V) : False := by
  let w' : V := ⟨_,V.nonunits_subset wt⟩
  let c' : V := ⟨c,hc⟩
  let d' : V := ⟨d,hd⟩
  let b' : V := ⟨b,hb⟩
  let u' : V := ⟨_,V.nonunits_subset hU⟩
  let v' : V := ⟨_,V.nonunits_subset hW⟩
  let z' : V := ⟨_,V.nonunits_subset hZ⟩
  let ρ := IsLocalRing.residue V
  have zero (x : V) : ρ x=0 ↔ (x:L) ∈ V.nonunits := (IsLocalRing.residue_eq_zero_iff _).trans V.coe_mem_nonunits_iff.symm
  have H : trace w' c' d' ⟨X,hX⟩ b' u' v' z' ⟨h,hh⟩ ⟨f,hf⟩ ⟨o,ho⟩ ⟨g,hg⟩=0 := by
    apply V.subtype_injective
    rw [map_trace,map_zero]
    exact (trace_scale t c d X b U W Z h f o g ht).trans (by rw [hrow,mul_zero])
  have H' := congrArg ρ H
  rw [map_trace,map_zero,(zero w').mpr wt,(zero u').mpr hU,(zero v').mpr hW,(zero z').mpr hZ] at H'
  norm_num [trace] at H'
  have p' : ρ c'*ρ d' ≠ 0 := by rw [← map_mul]; exact fun h => hP ((zero _).mp h)
  have bn' : ρ b' ≠ 0 := fun h => bn ((zero _).mp h)
  rcases H' with (h | h) | h
  · exact p' (by rw [h,zero_mul])
  · exact p' (by rw [h,mul_zero])
  · exact bn' h

end AtInfinity
end
end QS.ThreefoldFibreProof
