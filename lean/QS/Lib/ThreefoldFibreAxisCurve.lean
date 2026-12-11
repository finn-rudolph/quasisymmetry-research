module

public import QS.Lib.ThreefoldFibreSurface
import QS.Lib.ThreefoldFibreLine
import QS.Lib.DerivationTrdeg
import Mathlib.RingTheory.AlgebraicIndependent.Transcendental
import Mathlib.RingTheory.AlgebraicIndependent.AlgebraicClosure
import Mathlib.Analysis.Complex.Polynomial.Basic
import QS.Proofs.SurfaceParameters
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination

/-! On an axis the nonpolar position lies on the algebraic time curve.
The normal forms are affine for its velocity and quadratic for its
acceleration. The free position supplies the only polar velocity term. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading
open scoped IntermediateField
noncomputable section
variable {I : Ideal ChartRing} [I.IsPrime]

abbrev axisIndex (mirror : Bool) : Fin 3 := if mirror then 2 else 1
abbrev freeIndex (mirror : Bool) : Fin 3 := if mirror then 1 else 2

theorem axis_algebraic_coordinate (P : InfinityPlace I) (mirror : Bool)
    (H : if mirror then ConicCentre P 1 0 else ConicCentre P 0 1)
    (ht : ¬ ConstMod I (coord .t)) (hb : Algebra.trdeg ℂ (positionField I) = 2) :
    IsAlgebraic (TimeField I) (positionParam I (axisIndex mirror)) := by
  cases mirror
  · apply conic_algebraic_coordinate P 0 1 H ht hb (Or.inr one_ne_zero)
    intro d h1 _
    exact h1.trans (by simp)
  · apply conic_algebraic_coordinate P 1 0 H ht hb (Or.inl one_ne_zero)
    intro d _ h2
    exact h2.trans (by simp)

theorem axis_polar_velocity (P : InfinityPlace I) (mirror : Bool)
    (H : if mirror then ConicCentre P 1 0 else ConicCentre P 0 1) :
    velocity I (freeIndex mirror) ∉ P.ring := by
  have pole (h : P.ring) (x : Fin 3 → P.ring) (j : Fin 3) (hh : P.residue h = 0)
      (hx : (x j : Closure I) = (h : Closure I)*velocity I j) (hy : P.residue (x j) = 1) :
      velocity I j ∉ P.ring := by
    intro hr
    let v : P.ring := ⟨_,hr⟩
    have he : x j = h*v := Subtype.ext hx
    rw [he,map_mul,hh,zero_mul] at hy
    exact zero_ne_one hy
  cases mirror
  · change ConicCentre P 0 1 at H
    obtain ⟨h,x,hh,hx,_,_,h2⟩ := H.1
    exact pole h x 2 hh (hx 2) (by simpa using h2)
  · change ConicCentre P 1 0 at H
    obtain ⟨h,x,hh,hx,_,h1,_⟩ := H.1
    exact pole h x 1 hh (hx 1) (by simpa using h1)

theorem axis_polar_transcendental (P : InfinityPlace I) (mirror : Bool)
    (H : if mirror then ConicCentre P 1 0 else ConicCentre P 0 1) :
    Transcendental (positionField I) (planeVelocity I (freeIndex mirror)) := by
  intro ha
  exact axis_polar_velocity P mirror H (algebraic_mem_valuation P.ring P.base
    ((ha.isIntegral.map (IsScalarTower.toAlgHom (positionField I) (FunctionField I) (Closure I))).isAlgebraic))

theorem euler_constants {F : Type} [Field F] [Algebra ℂ F] (D : Derivation ℂ F F)
    (hd : Algebra.trdeg ℂ F ≤ 1) {t x : F} (ht : D t ≠ 0) (hx : D x = 0) :
    ∃ z : ℂ, algebraMap ℂ F z = x := by
  have hA : IsAlgebraic ℂ x := by
    by_contra h
    have hi : AlgebraicIndependent ℂ (fun _ : Unit => x) := algebraicIndependent_unique_type_iff.mpr h
    have hb := hi.isTranscendenceBasis_of_trdeg_le_of_finite (by rw [Cardinal.mk_unit]; exact hd)
    letI : CharZero F := Algebra.charZero_of_charZero ℂ _
    have H := QS.derivation_mem_span_of_transcendenceBasis _ hb D t
    simp only [hx,Set.range_const,Submodule.span_zero_singleton,Submodule.mem_bot] at H
    exact ht H
  have hm := mem_algebraicClosure_iff.mpr hA
  rw [IntermediateField.eq_bot_of_isAlgClosed_of_isAlgebraic (algebraicClosure ℂ F)] at hm
  exact IntermediateField.mem_bot.mp hm

/-- At slope 1 the nonpolar position satisfies the exact exceptional equation. -/
theorem exceptional_of_axis_slope {B : Type} [Field B] [Algebra ℂ B] (t b : B)
    (ht : Transcendental ℂ t) (c : ParameterCurve t) (hc : (c:B) = b) (hn : c ≠ 0)
    (D : Derivation ℂ (ParameterCurve t) (ParameterCurve t)) (hD : D (curveTime t) = curveTime t)
    (hs : -2*(D c/c) = 1) : ∃ z : ℂ, algebraMap ℂ B z = t*b^2 := by
  let F := ParameterCurve t
  let T : F := curveTime t
  letI : CharZero F := Algebra.charZero_of_charZero ℂ _
  have htn : T ≠ 0 := fun h => ht.ne_zero (congrArg Subtype.val h)
  have H : D (T*c^2) = 0 := by
    rw [pow_two,Derivation.leibniz,Derivation.leibniz]
    simp only [smul_eq_mul,show D T=T from hD]
    field_simp at hs
    linear_combination -T*c*hs
  obtain ⟨q,hq⟩ := euler_constants D (parameter_curve_dimension t) (t := T) (by rw [show D T=T from hD]; exact htn) H
  exact ⟨q,hc ▸ congrArg Subtype.val hq⟩

/-- In a dimension-two field, two independent elements whose derivatives
belong to the field force all its derivatives to belong to the field. -/
theorem algebraic_axis_acceleration {L E : Type} [Field L] [Field E] [Algebra ℂ L]
    [Algebra L E] [Algebra ℂ E] [IsScalarTower ℂ L E] (δ : Derivation ℂ E E)
    (t a b : L) (ht : Transcendental ℂ t) (hd : Algebra.trdeg ℂ L ≤ 2)
    (h1 : ∃ x, algebraMap L E x = δ (algebraMap L E t))
    (h2 : ∃ x, algebraMap L E x = δ (algebraMap L E a))
    (h3 : ¬ ∃ x, algebraMap L E x = δ (algebraMap L E b)) : IsAlgebraic ℂ⟮t⟯ a := by
  by_contra h
  have hi := independent_pair_of_transcendental a t ht h
  have hb := hi.isTranscendenceBasis_of_trdeg_le_of_finite (by rw [Cardinal.mk_fin]; exact hd)
  letI : CharZero L := Algebra.charZero_of_charZero ℂ _
  let M := LinearMap.range (Algebra.linearMap L E)
  apply h3
  change δ (algebraMap L E b) ∈ M
  apply Submodule.span_le.mpr _ (QS.derivation_mem_span_of_transcendenceBasis _ hb (δ.compAlgebraMap L) b)
  rintro _ ⟨i,rfl⟩
  fin_cases i
  · exact h2
  · exact h1

end
end QS.ThreefoldFibreProof
