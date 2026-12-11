module

public import QS.Lib.NineRowsGenericFibreRadial
public import Mathlib.RingTheory.Valuation.LocalSubring
import Mathlib.RingTheory.Flat.FaithfullyFlat.Basic
public import Mathlib.RingTheory.LocalRing.ResidueField.Basic
import Mathlib.RingTheory.TensorProduct.Basic
import Mathlib.RingTheory.MvPowerSeries.Inverse
import Mathlib.FieldTheory.IsAlgClosed.AlgebraicClosure

/-! Simultaneously embed an affine solution and the radial parameter field.
A valuation subring dominating the formal base provides the projective
specialization, allowing arbitrary residue fields and value groups. -/

public section
namespace QS.NineRowsGenericFibreProof
open TStar.Grading
open scoped TensorProduct
noncomputable section

theorem field_amalgam {B F G : Type} [Field B] [Field F] [Field G]
    (κ : B →+* F) (γ : B →+* G) :
    ∃ (E : Type) (_ : Field E) (f : F →+* E) (g : G →+* E), f.comp κ = g.comp γ := by
  letI := κ.toAlgebra
  letI := γ.toAlgebra
  let T := F ⊗[B] G
  letI : Nontrivial T := (Module.FaithfullyFlat.nontrivial_tensorProduct_iff_right B F).mpr inferInstance
  obtain ⟨m,hm,_⟩ := (⊥ : Ideal T).exists_le_maximal bot_ne_top
  letI := hm
  let E := T ⧸ m
  let f := (Ideal.Quotient.mk m).comp (Algebra.TensorProduct.includeLeft : F →ₐ[B] T).toRingHom
  let g := (Ideal.Quotient.mk m).comp (Algebra.TensorProduct.includeRight : G →ₐ[B] T).toRingHom
  refine ⟨E,Ideal.Quotient.field m,f,g,?_⟩
  ext b
  exact congrArg (Ideal.Quotient.mk m) (((Algebra.TensorProduct.includeLeft : F →ₐ[B] T).commutes b).trans
    ((Algebra.TensorProduct.includeRight : G →ₐ[B] T).commutes b).symm)

theorem radial_parameter_ne (j : Fin 3) : radialParameter j ≠ 0 := by
  intro h
  change algebraMap RadialBase RadialK (MvPowerSeries.X j) = 0 at h
  have h' := IsFractionRing.injective RadialBase RadialK (h.trans (map_zero (algebraMap RadialBase RadialK)).symm)
  have hc := congrArg (MvPowerSeries.coeff (Finsupp.single j 1)) h'
  exact one_ne_zero (by simpa only [MvPowerSeries.coeff_index_single_self_X,map_zero] using hc)

theorem radial_residue_X {E : Type} [Field E] (V : ValuationSubring E) (f : RadialBase →+* V)
    [IsLocalHom f] (i : Fin 3) : IsLocalRing.residue V (f (MvPowerSeries.X i)) = 0 := by
  rw [IsLocalRing.residue_eq_zero_iff]
  apply map_nonunit f
  change ¬ IsUnit (MvPowerSeries.X i : RadialBase)
  intro h
  have h' := MvPowerSeries.isUnit_constantCoeff _ h
  simpa using h'

/-- Normalize ordinary projective coordinates in a valuation ring by a
coordinate of largest value. In particular the chosen coordinate equals one. -/
theorem valuation_normalize {F : Type} [Field F] (V : ValuationSubring F)
    (x : Fin 5 → F) (hx : x 4 = 1) :
    ∃ (H : F) (y : Fin 5 → V), H ≠ 0 ∧ (∀ j, (y j : F) = H*x j) ∧ ∃ j, y j = 1 := by
  classical
  obtain ⟨j,_,hj⟩ := Finset.exists_max_image Finset.univ (fun i => V.valuation (x i)) Finset.univ_nonempty
  have h1 := hj 4 (Finset.mem_univ _)
  rw [hx,map_one] at h1
  have h0 : x j ≠ 0 := by intro he; rw [he,map_zero] at h1; exact (not_le_of_gt zero_lt_one) h1
  let H := (x j)⁻¹
  have hy (i : Fin 5) : H*x i ∈ V := by
    rw [← V.valuation_le_one_iff,map_mul,map_inv₀]
    rw [mul_comm,← div_eq_mul_inv,div_le_one₀ (pos_iff_ne_zero.mpr ((map_ne_zero V.valuation).mpr h0))]
    exact hj _ (Finset.mem_univ _)
  exact ⟨H,fun i => ⟨H*x i,hy i⟩,inv_ne_zero h0,fun _ => rfl,j,Subtype.ext (inv_mul_cancel₀ h0)⟩

end
end QS.NineRowsGenericFibreProof
