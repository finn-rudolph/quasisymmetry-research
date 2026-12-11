module

public import QS.Lib.ThreefoldFibreNormal
public import Mathlib.RingTheory.Derivation.Basic
import QS.Lib.ThreefoldFibreLogarithmic
import Mathlib.FieldTheory.Perfect
import Mathlib.RingTheory.AlgebraicIndependent.AlgebraicClosure
import Mathlib.RingTheory.AlgebraicIndependent.TranscendenceBasis
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

/-! The conic field at a=0 in M148 Prop. 1. On either open conic chart,
c (or d) is an eigenfunction and the derivative of 1/(1+v/u) is one.
These two equations would require two independent functions over the
constant parameter field. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading Polynomial
open scoped IntermediateField

theorem algebraic_conic_orbit {K F : Type} [Field K] [CharZero K] [Field F] [Algebra K F]
    (D : Derivation K F F) (c r : F) (hc : c ≠ 0) (hDc : D c = c)
    (hr : D r = -(1+r)^2) (hdim : Algebra.trdeg K F ≤ 1) : r = -1 := by
  by_contra h
  have hn : 1+r ≠ 0 := fun e => h (eq_neg_of_add_eq_zero_left (add_comm 1 r ▸ e))
  let w := (1+r)⁻¹
  have hw : D w = 1 := by
    rw [show w = (1+r)⁻¹ from rfl,Derivation.leibniz_inv,map_add,D.map_one_eq_zero,zero_add,hr,smul_eq_mul]
    field_simp
  have ht : Transcendental K w := by
    intro ha
    have d := D.map_aeval (minpoly K w) w
    rw [minpoly.aeval,map_zero,hw,smul_eq_mul,mul_one] at d
    exact (PerfectField.separable_of_irreducible (minpoly.irreducible ha.isIntegral)).aeval_derivative_ne_zero
      (minpoly.aeval K w) d.symm
  have hb := (algebraicIndependent_iff_transcendental.mpr ht).isTranscendenceBasis_of_trdeg_le_of_finite
    (by simpa only [Cardinal.mk_fin,Nat.cast_one] using hdim)
  let : Algebra.IsAlgebraic (IntermediateField.adjoin K (Set.range ![w])) F :=
    IntermediateField.isAlgebraic_adjoin_iff_top.mpr hb.isAlgebraic
  have ha : IsAlgebraic (IntermediateField.adjoin K (Set.range ![w])) c := Algebra.IsAlgebraic.isAlgebraic c
  rw [show Set.range ![w] = {w} by ext x; simp [Matrix.range_cons]] at ha
  exact no_exponential_pair D w c hw hDc hc ht ha

/-- In a chart where one of u,v is one, the first conic gives
D r=-(1+r)^2. On the other conic exchange the coordinates by using
r⁻¹ and the rescaled derivation r⁻¹ D. -/
theorem conic_chart_slopes {K F : Type} [Field K] [CharZero K] [Field F] [Algebra K F]
    (D : Derivation K F F) (c d r : F) (hc : c ≠ 0) (hd : d ≠ 0)
    (hDc : D c = c) (hDd : D d = r*d)
    (hr : D r = -(1+r)^2 ∨ D r = r*(1+r)^2)
    (hdim : Algebra.trdeg K F ≤ 1) : r = 0 ∨ r = -1 := by
  rcases hr with h | h
  · exact Or.inr (algebraic_conic_orbit D c r hc hDc h hdim)
  by_cases hz : r = 0
  · exact Or.inl hz
  let D' := r⁻¹ • D
  have hd' : D' d = d := by
    change r⁻¹ * D d = d
    rw [hDd,← mul_assoc,inv_mul_cancel₀ hz,one_mul]
  have hr' : D' r⁻¹ = -(1+r⁻¹)^2 := by
    change r⁻¹ * D r⁻¹ = _
    rw [Derivation.leibniz_inv,smul_eq_mul,h]
    field_simp
    ring
  have he := algebraic_conic_orbit D' d r⁻¹ hd hd' hr' hdim
  exact Or.inr (by rw [← inv_inv r,he]; simp)

variable {I : Ideal ChartRing} [I.IsPrime]

/-- The velocity centre and the induced tangent direction on the position
surface. The integer pair is (1,-1), (0,1), or (1,0) in the three cases. -/
@[expose] def ConicCentre (P : InfinityPlace I) (u v : ℤ) : Prop :=
  (∃ (h : P.ring) (x : Fin 3 → P.ring), P.residue h = 0 ∧
    (∀ j, (x j : Closure I) = (h : Closure I)*velocity I j) ∧
    P.residue (x 0) = 0 ∧ P.residue (x 1) = u ∧ P.residue (x 2) = v) ∧
  ∃ D : Derivation ℂ (positionField I) (positionField I), D (positionParam I 0) = 0 ∧
    D (positionParam I 1) = u*positionParam I 1 ∧ D (positionParam I 2) = v*positionParam I 2

/-- At the antidiagonal centre the two position coordinates cannot sum to
zero. Apply the boundary derivation to the alleged relation. -/
theorem antidiagonal_sum_ne_zero (P : InfinityPlace I) (h : ConicCentre P 1 (-1)) :
    positionParam I 1 + positionParam I 2 ≠ 0 := by
  obtain ⟨D,_,hc,hd⟩ := h.2
  intro hs
  have H := congrArg D hs
  rw [map_add,map_zero,hc,hd] at H
  have hc0 : positionParam I 1 ≠ 0 := fun e => positionImage_ne_zero I 1 (congrArg Subtype.val e)
  letI : CharZero (positionField I) := Algebra.charZero_of_charZero ℂ _
  apply hc0
  push_cast at H
  linear_combination (hs + H)/2

end QS.ThreefoldFibreProof
