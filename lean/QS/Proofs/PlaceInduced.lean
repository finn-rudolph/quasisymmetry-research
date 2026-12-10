module

public import QS.Statements.PlaceInduced
import QS.Lib.EtaleDerivation
import Mathlib.FieldTheory.Perfect
import Mathlib.Algebra.CharP.Algebra

namespace QS

open TStar
open scoped nonZeroDivisors

public theorem PlaceInduced.proof : PlaceInduced := by
  intro k I hI hs L _ _ _ _ _
  let q := Ideal.Quotient.mkₐ ℂ I
  have hq (x : ChartRing) (h : q x = 0) : q (D k x) = 0 :=
    Ideal.Quotient.eq_zero_iff_mem.mpr (hs x (Ideal.Quotient.eq_zero_iff_mem.mp h))
  let d : Derivation ℂ (ChartRing ⧸ I) (ChartRing ⧸ I) :=
    Derivation.liftOfSurjective (Ideal.Quotient.mkₐ_surjective ℂ I) hq
  let : CharZero (FunctionField I) :=
    charZero_of_injective_algebraMap (algebraMap ℂ (FunctionField I)).injective
  obtain ⟨δ, hδ, hu⟩ :=
    Derivation.existsUnique_extend_fraction_separable (S := ℂ) (A := ChartRing ⧸ I) (FunctionField I) L d
  have hd (x : ChartRing) : d (q x) = q (D k x) :=
    Derivation.liftOfSurjective_apply _ hq x
  refine ⟨δ, fun x => ?_, fun δ' hδ' => hu δ' ?_⟩
  · exact (hδ (q x)).trans (congrArg (fun v => algebraMap (FunctionField I) L
        ((@algebraMap (ChartRing ⧸ I) (FunctionField I) inferInstance inferInstance inferInstance) v)) (hd x))
  · intro a
    obtain ⟨x, rfl⟩ := Ideal.Quotient.mkₐ_surjective ℂ I a
    rw [hd]
    exact hδ' x

end QS
