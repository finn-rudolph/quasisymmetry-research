module

public import QS.Proofs.NineRowsGenericFibrePivotOrigin
public import QS.Proofs.CertDet_witness_accept
public import QS.Proofs.CertDetSound
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! The actual C1 pivot determinant is a unit at the residue point. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert TStar TStar.Grading
noncomputable section

def pivotDen (d : Direction) (j : Fin 3) : ℚ :=
  let i := pivotRowId j
  storedDen i * ((dirNat d 1:ℚ)*(dirNat d 2:ℚ))^(positionBias i+1)

def originMatrix (d : Direction) := PivotTrace.jacobian (fun j => originRow d (pivotRowId j))

def c6Matrix : Matrix (Fin 3) (Fin 3) ℤ := detMat Data.C6.c6

set_option maxRecDepth 12000 in
-- The closed terms of each C1 pivot row are evaluated with their original
-- integer numerator and the common position factor still present.
set_option maxHeartbeats 1800000 in
theorem origin_entry (d : Direction) (i j : Fin 3) :
    originMatrix d i j = pivotDen d i*(c6Matrix i j : ℚ) := by
  cases d <;> fin_cases i <;> fin_cases j <;> decide +kernel

theorem origin_det_nonzero (d : Direction) : (originMatrix d).det ≠ 0 := by
  have hM : originMatrix d = Matrix.diagonal (pivotDen d) * (c6Matrix.map (Int.castRingHom ℚ)) := by
    ext i j; rw [Matrix.diagonal_mul]; exact origin_entry d i j
  have h := QS.CertDetSound.proof Data.C6.c6 QS.CertDet_witness_accept.proof
  have hdet : c6Matrix.det = -90720 := h
  have hp (j : Fin 3) : pivotDen d j ≠ 0 := by cases d <;> fin_cases j <;> decide +kernel
  have hmap : (c6Matrix.map (Int.castRingHom ℚ)).det = Int.castRingHom ℚ c6Matrix.det := ((Int.castRingHom ℚ).map_det _).symm
  rw [hM,Matrix.det_mul,Matrix.det_diagonal,hmap,hdet]
  exact mul_ne_zero (Finset.prod_ne_zero_iff.mpr (fun i _ => hp i)) (by norm_num)

theorem actual_pivot_unit {R : Type} [CommRing R] [IsLocalRing R] [Algebra ℚ R]
    [Algebra ℚ (IsLocalRing.ResidueField R)] [CharZero (IsLocalRing.ResidueField R)]
    (p : QuadPivot R) (y : ℕ → R) (z h : R) (d : Direction)
    (hp : p.map (IsLocalRing.residue R)=originPivot _)
    (hy : ∀ j<7, IsLocalRing.residue R (y j)=originLetters d j)
    (hz : IsLocalRing.residue R z=0) (hh : IsLocalRing.residue R h=0) :
    IsUnit (PivotTrace.jacobian (fun j => traceRow p y z h (pivotRowId j))).det := by
  let ρ := IsLocalRing.residue R
  let K := IsLocalRing.ResidueField R
  have he (i : Fin 9) : PivotTrace.map ρ (traceRow p y z h i)=PivotTrace.map (algebraMap ℚ K) (originRow d i) := by
    rw [PivotTrace.map_row,hp,hz,hh]
    exact trace_at_origin (ρ ∘ y) d hy i
  have hM : (PivotTrace.jacobian (fun j => traceRow p y z h (pivotRowId j))).map ρ =
      (originMatrix d).map (algebraMap ℚ K) := by
    ext i j
    fin_cases j
    · exact congrArg PivotTrace.dv (he (pivotRowId i))
    · exact congrArg PivotTrace.de (he (pivotRowId i))
    · exact congrArg PivotTrace.ds (he (pivotRowId i))
  apply (IsLocalRing.residue_ne_zero_iff_isUnit _).mp
  change ρ _ ≠ 0
  rw [RingHom.map_det]
  change ((PivotTrace.jacobian (fun j => traceRow p y z h (pivotRowId j))).map ρ).det ≠ 0
  rw [hM]
  change ((algebraMap ℚ K).mapMatrix (originMatrix d)).det ≠ 0
  rw [← RingHom.map_det]
  exact (map_ne_zero _).mpr (origin_det_nonzero d)

end
end QS.NineRowsGenericFibreProof
