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
  have hp (j : Fin 3) : positionImage I j ∈ N :=
    M.algebraMap_mem (⟨_, positionImage_mem I j⟩ : B)
  have hv (j : Fin 3) : toFF I (D k (coord (position j))) ∈ N := by
    rw [← hδ']
    exact hM (⟨_, positionImage_mem I j⟩ : B)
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
  let _ : Algebra.IsAlgebraic N E :=
    (algebraicClosure.eq_top_iff N E).mp ((restrictScalars_eq_top_iff (K := ℂ)).mp hL)
  have ht := trdeg_add_eq ℂ N (A := E)
  rw [trdeg_eq_zero (R := N) (A := E), add_zero] at ht
  change Algebra.trdeg ℂ E ≤ 2 * Algebra.trdeg ℂ B
  rw [← ht, ← trdeg_add_eq ℂ B (A := N), two_mul]
  exact add_le_add_right hdeg _

theorem trdegMod_le_twice_position_of_nineRows (k : Constants ℂ) (I : Ideal ChartRing)
    [I.IsPrime] (hs : IsDStable k I) (hrows : nineRowIdeal k ≤ I) :
    trdegMod I ≤ 2 * Algebra.trdeg ℂ (positionField I) :=
  trdegMod_le_twice_position_of_row_zero k I hs
    (hrows (Ideal.subset_span (show chargedRow k 0 ∈ Set.range (chargedRow k) from ⟨0, rfl⟩)))

end QS.TStar
