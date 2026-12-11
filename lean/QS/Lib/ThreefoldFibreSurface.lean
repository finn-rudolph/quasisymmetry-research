module

public import QS.Lib.ThreefoldFibreEuler
import QS.Lib.DerivationTrdeg
import QS.Proofs.SurfaceParameters
import QS.Proofs.PlaceInduced
import QS.Proofs.Places
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! The position equations of M148. The tangent field on a conic centre
makes either cd, c or d algebraic over time. Restricting the original
derivation to that algebraic curve gives its logarithmic velocity. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading
open scoped IntermediateField
noncomputable section
variable {I : Ideal ChartRing} [I.IsPrime]

theorem first_integral_algebraic {B : Type} [Field B] [Algebra ℂ B] (D : Derivation ℂ B B)
    {t b z : B} (ht : Transcendental ℂ t) (hd : Algebra.trdeg ℂ B ≤ 2)
    (hDt : D t = 0) (hDb : D b = 0) (hz : D z ≠ 0) : IsAlgebraic ℂ⟮t⟯ b := by
  by_contra h
  have hi := independent_pair_of_transcendental b t ht h
  have hb := hi.isTranscendenceBasis_of_trdeg_le_of_finite (by rw [Cardinal.mk_fin]; exact hd)
  letI : CharZero B := Algebra.charZero_of_charZero ℂ _
  have H := QS.derivation_mem_span_of_transcendenceBasis _ hb D z
  have he : (fun i : Fin 2 => D (![b,t] i)) = fun _ => 0 := by
    funext i
    fin_cases i
    · exact hDb
    · exact hDt
  rw [he,Set.range_const,Submodule.span_zero_singleton,Submodule.mem_bot] at H
  exact hz H

theorem position_nonzero (i : Fin 3) : positionParam I i ≠ 0 :=
  fun e => positionImage_ne_zero I i (congrArg Subtype.val e)

theorem conic_algebraic_coordinate (P : InfinityPlace I) (u v : ℤ) (H : ConicCentre P u v)
    (ht : ¬ ConstMod I (coord .t)) (hd : Algebra.trdeg ℂ (positionField I) = 2)
    (hn : u ≠ 0 ∨ v ≠ 0) {b : positionField I}
    (hb : ∀ d : Derivation ℂ (positionField I) (positionField I),
      d (positionParam I 1) = u*positionParam I 1 → d (positionParam I 2) = v*positionParam I 2 → d b = 0) :
    IsAlgebraic (TimeField I) b := by
  obtain ⟨_,D,h0,h1,h2⟩ := H
  letI : CharZero (positionField I) := Algebra.charZero_of_charZero ℂ _
  have hz : ∃ z, D z ≠ 0 := by
    rcases hn with h | h
    · exact ⟨_,h1 ▸ mul_ne_zero (Int.cast_ne_zero.mpr h) (position_nonzero 1)⟩
    · exact ⟨_,h2 ▸ mul_ne_zero (Int.cast_ne_zero.mpr h) (position_nonzero 2)⟩
  obtain ⟨z,hz⟩ := hz
  exact first_integral_algebraic D (time_transcendental ht) hd.le h0 (hb D h1 h2) hz

theorem antidiagonal_product_algebraic (P : InfinityPlace I) (H : ConicCentre P 1 (-1))
    (ht : ¬ ConstMod I (coord .t)) (hd : Algebra.trdeg ℂ (positionField I) = 2) :
    IsAlgebraic (TimeField I) (positionParam I 1*positionParam I 2) := by
  apply conic_algebraic_coordinate P 1 (-1) H ht hd (Or.inl one_ne_zero)
  intro d h1 h2
  rw [d.leibniz,h1,h2,smul_eq_mul,smul_eq_mul]
  push_cast
  ring

abbrev timeOffset (k : Constants ℂ) (I : Ideal ChartRing) [I.IsPrime] : positionField I :=
  2*(positionParam I 1 + positionParam I 2) - algebraMap ℂ _ k.dl * positionParam I 0

abbrev positionOffset (k : Constants ℂ) (I : Ideal ChartRing) [I.IsPrime] : positionField I :=
  algebraMap ℂ _ k.dl * positionParam I 0 + 2*(positionParam I 1 - positionParam I 2)

theorem position_equations (k : Constants ℂ) (δ : Derivation ℂ (FunctionField I) (FunctionField I))
    (hδ : ∀ f, δ (toFF I f) = toFF I (D k f)) :
    let p := positionImage I
    let w := planeVelocity I
    let τ := (timeOffset k I : FunctionField I)-2*w 0
    let σ := (positionOffset k I : FunctionField I)
    δ (p 0) = p 0*τ ∧ δ (p 1) = p 1*(w 1+σ) ∧ δ (p 2) = p 2*(w 2-σ) ∧
      δ (p 1*p 2) = (p 1*p 2)*(w 1+w 2) := by
  let p := positionImage I
  let w := planeVelocity I
  let σ := (positionOffset k I : FunctionField I)
  have h1 : δ (p 1) = p 1*(w 1+σ) := by
    change δ (toFF I (coord .c)) = _
    rw [hδ,D_coord_c]
    simp only [sigma,map_mul,map_add,map_sub,map_ofNat,toFF_complex,σ,positionOffset,
      IntermediateField.coe_add,IntermediateField.coe_mul]
    rfl
  have h2 : δ (p 2) = p 2*(w 2-σ) := by
    change δ (toFF I (coord .d)) = _
    rw [hδ,D_coord_d]
    simp only [sigma,map_mul,map_add,map_sub,map_ofNat,toFF_complex,σ,positionOffset,
      IntermediateField.coe_add,IntermediateField.coe_mul]
    rfl
  refine ⟨?_,h1,h2,?_⟩
  · change δ (toFF I (coord .t)) = _
    rw [hδ,D_coord_t]
    simp only [map_mul,map_sub,map_add,map_ofNat,toFF_complex,timeOffset]
    change p 0*(2*(p 1+p 2-w 0)-algebraMap ℂ _ k.dl*p 0) =
      p 0*(2*(p 1+p 2)-algebraMap ℂ _ k.dl*p 0-2*w 0)
    ring
  · change δ (p 1*p 2) = _
    rw [δ.leibniz,h1,h2,smul_eq_mul,smul_eq_mul]
    ring

end
end QS.ThreefoldFibreProof
