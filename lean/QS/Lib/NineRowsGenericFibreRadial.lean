module

public import QS.Lib.AdjoinTrdeg
public import QS.Defs.TStarGradings
public import Mathlib.RingTheory.MvPowerSeries.NoZeroDivisors
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp

/-! The radial change of position variables preserves algebraic independence.
An arbitrary order of contact with the selected rational direction is allowed. -/

public section
namespace QS.NineRowsGenericFibreProof
open TStar.Grading MvPolynomial
noncomputable section

@[expose] def radialPosition {F : Type} [Field F] [Algebra ℂ F] (x : Fin 3 → F) (c d : ℂ) (M : ℕ) : Fin 3 → F :=
  ![(x 0)⁻¹,(algebraMap ℂ F c+x 1*x 0^M)/x 0,(algebraMap ℂ F d+x 2*x 0^M)/x 0]

theorem radial_independent {F : Type} [Field F] [Algebra ℂ F] (x : Fin 3 → F)
    (hx : AlgebraicIndependent ℂ x) (c d : ℂ) (M : ℕ) :
    AlgebraicIndependent ℂ (radialPosition x c d M) := by
  let y := radialPosition x c d M
  let B := IntermediateField.adjoin ℂ (Set.range y)
  have hy (i : Fin 3) : y i ∈ B := IntermediateField.subset_adjoin ℂ _ ⟨i,rfl⟩
  have h0 : x 0 ≠ 0 := by
    intro h
    apply X_ne_zero (R := ℂ) (0 : Fin 3)
    apply hx
    simpa only [aeval_X,map_zero] using h
  have hz : x 0 ∈ B := by simpa only [y,radialPosition,Matrix.cons_val_zero,inv_inv] using B.inv_mem (hy 0)
  have hrest (j : Fin 3) (s : ℂ) (i : Fin 3) (he : y j = (algebraMap ℂ F s+x i*x 0^M)/x 0) : x i ∈ B := by
    have h := B.div_mem (B.sub_mem (B.mul_mem (hy j) hz) (B.algebraMap_mem s)) (show x 0 ^ M ∈ B from pow_mem hz M)
    rwa [he,div_mul_cancel₀ _ h0,add_sub_cancel_left, mul_div_cancel_right₀ _ (pow_ne_zero M h0)] at h
  have hall (i : Fin 3) : x i ∈ B := by
    fin_cases i
    · exact hz
    · exact hrest 1 c 1 rfl
    · exact hrest 2 d 2 rfl
  let u (i : Fin 3) : B := ⟨x i,hall i⟩
  have hu : AlgebraicIndependent ℂ u := AlgebraicIndependent.of_comp B.val hx
  exact algebraicIndependent_of_card_le_trdeg_adjoin y hu.cardinalMk_le_trdeg

/-- The source's three-variable complete local base, with z in the first slot. -/
abbrev RadialBase := MvPowerSeries (Fin 3) ℂ
abbrev RadialK := FractionRing RadialBase

@[expose] def radialParameter (i : Fin 3) : RadialK := algebraMap RadialBase RadialK (MvPowerSeries.X i)

private theorem radial_parameter_independent : AlgebraicIndependent ℂ radialParameter := by
  let φ := (IsScalarTower.toAlgHom ℂ RadialBase RadialK).comp (MvPolynomial.coeToMvPowerSeries.algHom ℂ)
  have hi : Function.Injective φ := (IsFractionRing.injective RadialBase RadialK).comp (MvPolynomial.coe_injective _ _)
  have he : φ ∘ (X : Fin 3 → MvPolynomial (Fin 3) ℂ) = radialParameter :=
    funext fun i => congrArg (algebraMap RadialBase RadialK) (MvPolynomial.coe_X i)
  exact he ▸ (algebraicIndependent_X (Fin 3) ℂ).map' (f := φ) hi

def radialEmbedding (c d : ℂ) (M : ℕ) : PositionK →+* RadialK :=
  IsFractionRing.lift (g := (aeval (R := ℂ) (radialPosition radialParameter c d M)).toRingHom)
    (radial_independent radialParameter radial_parameter_independent c d M)

theorem radialEmbedding_X (c d : ℂ) (M : ℕ) (i : Fin 3) :
    radialEmbedding c d M (algebraMap (MvPolynomial (Fin 3) ℂ) PositionK (X i)) =
      radialPosition radialParameter c d M i := by
  exact (IsFractionRing.lift_algebraMap (g := (aeval (R := ℂ) (radialPosition radialParameter c d M)).toRingHom)
    (radial_independent radialParameter radial_parameter_independent c d M) (X i)).trans (aeval_X ..)

theorem radialEmbedding_C (c d : ℂ) (M : ℕ) (r : ℂ) :
    radialEmbedding c d M (algebraMap ℂ PositionK r) = algebraMap ℂ RadialK r := by
  rw [IsScalarTower.algebraMap_apply ℂ (MvPolynomial (Fin 3) ℂ) PositionK]
  exact (IsFractionRing.lift_algebraMap (g := (aeval (R := ℂ) (radialPosition radialParameter c d M)).toRingHom)
    (radial_independent radialParameter radial_parameter_independent c d M) _).trans ((aeval _).commutes r)

end
end QS.NineRowsGenericFibreProof
