module

public import QS.Lib.ThreefoldFibreSpecialization
public import QS.Lib.EtaleDerivation
import QS.Lib.DerivationTrdeg
import Mathlib.FieldTheory.IntermediateField.Adjoin.Algebra
import Mathlib.RingTheory.Adjoin.Polynomial.Basic
import Mathlib.Algebra.Polynomial.Derivation
import Mathlib.RingTheory.Adjoin.Polynomial.Transcendental
import Mathlib.FieldTheory.Perfect

/-! Differentiate along a nonconstant time parameter, keeping the
remaining algebraic curve coordinates. This definition also works on a
fibre where the ambient vector field happens to annihilate time. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading Polynomial IntermediateField
open scoped IntermediateField algebraAdjoinAdjoin
noncomputable section

abbrev ParameterCurve {B : Type} [Field B] [Algebra ℂ B] (t : B) := algebraicClosure ℂ⟮t⟯ B
abbrev curveTime {B : Type} [Field B] [Algebra ℂ B] (t : B) : ParameterCurve t :=
  algebraMap ℂ⟮t⟯ (ParameterCurve t) (AdjoinSimple.gen ℂ t)

theorem curve_euler {B : Type} [Field B] [Algebra ℂ B] (t : B) (ht : Transcendental ℂ t) :
    ∃ d : Derivation ℂ (ParameterCurve t) (ParameterCurve t), d (curveTime t) = curveTime t := by
  let A := Algebra.adjoin ℂ ({t} : Set B)
  let T := ℂ⟮t⟯
  let F := ParameterCurve t
  let e := Polynomial.algEquivOfTranscendental ℂ t ht
  let δ : Derivation ℂ ℂ[X] ℂ[X] := (X : ℂ[X]) • (derivative' : Derivation ℂ ℂ[X] ℂ[X])
  have hk (a : ℂ[X]) (ha : e a = 0) : e (δ a) = 0 := by rw [e.map_eq_zero_iff.mp ha,map_zero,map_zero]
  let d := Derivation.liftOfSurjective e.surjective hk
  letI : CharZero T := Algebra.charZero_of_charZero ℂ _
  obtain ⟨D,hD,_⟩ := Derivation.existsUnique_extend_fraction_separable T F d
  refine ⟨D,?_⟩
  have h := hD (e X)
  rw [show d (e X) = _ from Derivation.liftOfSurjective_apply e.surjective hk X] at h
  have hX : δ X = X := by simp [δ,smul_eq_mul,derivative']
  rw [hX] at h
  rw [show e X = _ from Polynomial.algEquivOfTranscendental_apply_X t ht] at h
  exact h

private theorem on_curve_of_trdeg {F E : Type} [Field F] [Field E] [Algebra ℂ F] [Algebra F E]
    [Algebra ℂ E] [IsScalarTower ℂ F E] {t : F} (ht : Transcendental ℂ t) (hle : Algebra.trdeg ℂ F ≤ 1)
    (D : Derivation ℂ E E) (d : Derivation ℂ F F) (hd : d t = t) (τ : E)
    (htau : D (algebraMap F E t) = τ*algebraMap F E t) (y : F) :
    D (algebraMap F E y) = τ*algebraMap F E (d y) := by
  let Δ := D.compAlgebraMap F - τ • (Algebra.linearMap F E).compDer d
  have hi : AlgebraicIndependent ℂ (fun _ : Unit => t) := algebraicIndependent_unique_type_iff.mpr ht
  have hb := hi.isTranscendenceBasis_of_trdeg_le_of_finite (by rw [Cardinal.mk_unit]; exact hle)
  have hz : Δ t = 0 := by
    change D (algebraMap F E t) - τ*algebraMap F E (d t) = 0
    rw [hd,htau,sub_self]
  letI : CharZero F := Algebra.charZero_of_charZero ℂ _
  have H := QS.derivation_mem_span_of_transcendenceBasis _ hb Δ y
  simp only [hz,Set.range_const,Submodule.span_zero_singleton,Submodule.mem_bot] at H
  exact sub_eq_zero.mp H

theorem parameter_curve_dimension {B : Type} [Field B] [Algebra ℂ B] (t : B) :
    Algebra.trdeg ℂ (ParameterCurve t) ≤ 1 := by
  have hle := QS.trdeg_adjoin_range_le (K := ℂ) (fun _ : Unit => t)
  rw [Set.range_const,Cardinal.mk_unit] at hle
  have he := trdeg_add_eq ℂ ℂ⟮t⟯ (A := ParameterCurve t)
  rw [trdeg_eq_zero (R := ℂ⟮t⟯) (A := ParameterCurve t),add_zero] at he
  exact he ▸ hle

/-- The restriction of an arbitrary derivation to the relative algebraic
curve is a scalar multiple of its Euler field; the scalar may be zero. -/
theorem on_parameter_curve {B E : Type} [Field B] [Field E] [Algebra ℂ B]
    [Algebra B E] [Algebra ℂ E] [IsScalarTower ℂ B E] (t : B) (ht : Transcendental ℂ t)
    (D : Derivation ℂ E E) (d : Derivation ℂ (ParameterCurve t) (ParameterCurve t))
    (hd : d (curveTime t) = curveTime t) (τ : E)
    (htau : D (algebraMap B E t) = τ*algebraMap B E t) (y : ParameterCurve t) :
    D (algebraMap B E (y : B)) = τ*algebraMap B E (d y : B) := by
  let F := ParameterCurve t
  let T := ℂ⟮t⟯
  let f := (IsScalarTower.toAlgHom ℂ B E).comp (F.val.restrictScalars ℂ)
  letI : Algebra F E := f.toRingHom.toAlgebra
  exact @on_curve_of_trdeg F E _ _ _ _ _ (IsScalarTower.of_algebraMap_eq (fun c => (f.commutes c).symm))
    (curveTime t) (fun ha => ht (ha.algHom (F.val.restrictScalars ℂ))) (parameter_curve_dimension t)
    D d hd τ htau y

end
end QS.ThreefoldFibreProof
