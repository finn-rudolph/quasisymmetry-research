module

public import QS.Lib.PositionField
import QS.Lib.ChartVelocityField
import QS.Lib.DerivationTrdeg
import QS.Proofs.PlaceInduced
import Mathlib.FieldTheory.AlgebraicClosure
import Mathlib.Algebra.CharP.IntermediateField
import Mathlib.RingTheory.AlgebraicIndependent.Transcendental

/-! X88 §5. The position velocities belong to the tangent space of the position image.
In field terms their field over the positions has at most one generator for each
member of a transcendence basis. The remaining coordinate eta is algebraic. -/

public section
namespace QS.TStar

open IntermediateField

/-- The whole function field is algebraic over any field containing the positions and
their derivatives. Row zero supplies the remaining coordinate eta. -/
theorem functionField_algebraic_of_position_derivatives (k : Constants ℂ) (I : Ideal ChartRing) [I.IsPrime]
    (hrow : row k 0 ∈ I) (M : IntermediateField (positionField I) (FunctionField I))
    (hm : ∀ j, toFF I (D k (coord (position j))) ∈ M) : Algebra.IsAlgebraic M (FunctionField I) := by
  let E := FunctionField I
  let B := positionField I
  let N := M.restrictScalars ℂ
  have hp (j : Fin 3) : positionImage I j ∈ N :=
    M.algebraMap_mem (⟨_, positionImage_mem I j⟩ : B)
  have hv (j : Fin 3) : toFF I (D k (coord (position j))) ∈ N := hm j
  have hcoords := velocities_mem_of_position_derivatives k I N hp hv
  have heta := isAlgebraic_eta_of_row_zero k I N hcoords hrow
  let L := algebraicClosure N E
  have hL : L.restrictScalars ℂ = ⊤ := by
    apply field_eq_top_of_coords_mem
    intro j
    change toFF I (coord j) ∈ algebraicClosure N E
    rw [mem_algebraicClosure_iff]
    by_cases hj : j = .eta
    · exact hj ▸ heta
    · exact isAlgebraic_algebraMap (⟨_, hcoords j hj⟩ : N)
  exact (algebraicClosure.eq_top_iff N E).mp ((restrictScalars_eq_top_iff (K := ℂ)).mp hL)

theorem trdegMod_le_twice_position_of_row_zero (k : Constants ℂ) (I : Ideal ChartRing)
    [hI : I.IsPrime] (hs : IsDStable k I) (hrow : row k 0 ∈ I) :
    trdegMod I ≤ 2 * Algebra.trdeg ℂ (positionField I) := by
  let E := FunctionField I
  let B := positionField I
  obtain ⟨δ, hδ, _⟩ := PlaceInduced.proof k I hI hs E
  have hδ' (f : ChartRing) : δ (toFF I f) = toFF I (D k f) := by
    simpa [toExt, E] using hδ f
  obtain ⟨M, hM, hdeg⟩ := exists_field_containing_derivatives (δ.compAlgebraMap B)
  let N := M.restrictScalars ℂ
  have hv (j : Fin 3) : toFF I (D k (coord (position j))) ∈ N := by
    rw [← hδ']
    exact hM (⟨_, positionImage_mem I j⟩ : B)
  let _ : Algebra.IsAlgebraic N E := functionField_algebraic_of_position_derivatives k I hrow M hv
  have ht := trdeg_add_eq ℂ N (A := E)
  rw [trdeg_eq_zero (R := N) (A := E), add_zero] at ht
  change Algebra.trdeg ℂ E ≤ 2 * Algebra.trdeg ℂ B
  rw [← ht, ← trdeg_add_eq ℂ B (A := N), two_mul]
  exact add_le_add_right hdeg _

/-- In the four-dimensional equality case, the derivatives of any two-element
transcendence basis of the position field are algebraically independent. -/
theorem independent_derivatives_of_position_basis (k : Constants ℂ) (I : Ideal ChartRing) [I.IsPrime]
    (hrow : row k 0 ∈ I) (hb : Algebra.trdeg ℂ (positionField I) = 2) (h4 : trdegMod I = 4)
    (b : Fin 2 → positionField I) (hbase : IsTranscendenceBasis ℂ b)
    (δ : Derivation ℂ (FunctionField I) (FunctionField I))
    (hδ : ∀ f, δ (toFF I f) = toFF I (D k f)) :
    AlgebraicIndependent (positionField I) (fun i => δ (b i : FunctionField I)) := by
  let E := FunctionField I
  let B := positionField I
  let y := fun i : Fin 2 => δ (b i : E)
  let M := IntermediateField.adjoin B (Set.range y)
  have hspan : Submodule.span B (Set.range y) ≤ M.toSubalgebra.toSubmodule := by
    apply Submodule.span_le.mpr
    rintro _ ⟨i,rfl⟩
    exact IntermediateField.subset_adjoin B _ ⟨i,rfl⟩
  have hm (j : Fin 3) : toFF I (D k (coord (position j))) ∈ M := by
    rw [← hδ]
    exact hspan (derivation_mem_span_of_transcendenceBasis b hbase (δ.compAlgebraMap B)
      (⟨_,positionImage_mem I j⟩ : B))
  let _ : Algebra.IsAlgebraic M E := functionField_algebraic_of_position_derivatives k I hrow M hm
  apply algebraicIndependent_of_card_le_trdeg_adjoin
  let N := M.restrictScalars ℂ
  letI : Algebra.IsAlgebraic N E := functionField_algebraic_of_position_derivatives k I hrow M hm
  have ht := trdeg_add_eq ℂ N (A := E)
  rw [trdeg_eq_zero (R := N) (A := E), add_zero, ← trdeg_add_eq ℂ B (A := N), hb] at ht
  change Algebra.trdeg ℂ E = 4 at h4
  rw [h4] at ht
  change Cardinal.mk (Fin 2) ≤ Algebra.trdeg B M
  rw [Cardinal.mk_fin]
  by_contra! h
  have h1 : Algebra.trdeg B M ≤ 1 :=
    (Cardinal.lt_natCast_add_one_iff (n := 1)).mp (by rwa [← Nat.cast_succ])
  exact (show ¬(4 : Cardinal) ≤ 2+1 by norm_cast) (ht ▸ add_le_add_right h1 2)

theorem trdegMod_le_twice_position_of_nineRows (k : Constants ℂ) (I : Ideal ChartRing)
    [I.IsPrime] (hs : IsDStable k I) (hrows : nineRowIdeal k ≤ I) :
    trdegMod I ≤ 2 * Algebra.trdeg ℂ (positionField I) :=
  trdegMod_le_twice_position_of_row_zero k I hs
    (hrows (Ideal.subset_span (show chargedRow k 0 ∈ Set.range (chargedRow k) from ⟨0, rfl⟩)))

end QS.TStar
