module

public import QS.Statements.PlaceShift
import QS.Lib.PlaceShiftBounds
import QS.Lib.DivisorialCoefficientField
import Mathlib.RingTheory.FiniteType

namespace QS.TStar

theorem chartExtension_essFiniteType (I : Ideal ChartRing) [I.IsPrime]
    (F : Type) [Field F] [Algebra ℂ F] [Algebra (FunctionField I) F]
    [IsScalarTower ℂ (FunctionField I) F] [Module.Finite (FunctionField I) F] :
    Algebra.EssFiniteType ℂ F := by
  let e : Fin 7 → Coord := ![.t,.c,.d,.a,.u,.v,.eta]
  let : Finite Coord := Finite.of_surjective e (fun i => by
    cases i with
    | t => exact ⟨0,rfl⟩
    | c => exact ⟨1,rfl⟩
    | d => exact ⟨2,rfl⟩
    | a => exact ⟨3,rfl⟩
    | u => exact ⟨4,rfl⟩
    | v => exact ⟨5,rfl⟩
    | eta => exact ⟨6,rfl⟩)
  let : Algebra.FiniteType ℂ ChartRing :=
    Algebra.FiniteType.of_surjective (proj) (Ideal.Quotient.mkₐ_surjective ℂ relations)
  let : Algebra.FiniteType ℂ (ChartRing ⧸ I) :=
    Algebra.FiniteType.of_surjective _ (Ideal.Quotient.mkₐ_surjective ℂ I)
  let : Algebra.EssFiniteType (ChartRing ⧸ I) (FunctionField I) :=
    .of_isLocalization (FunctionField I) (nonZeroDivisors (ChartRing ⧸ I))
  let : Algebra.EssFiniteType ℂ (FunctionField I) := .comp _ (ChartRing ⧸ I) _
  exact .comp _ (FunctionField I) _

end QS.TStar

open QS.TStar in
public theorem QS.PlaceShift.proof : QS.PlaceShift := by
  intro k I hI _ F _ _ _ _ _ δ _ ν hp
  let : Algebra.EssFiniteType ℂ F := chartExtension_essFiniteType I F
  let := (placeConstants hp).toAlgebra
  let : IsScalarTower ℂ (valRing ν) F := .of_algebraMap_eq fun _ => rfl
  let : Algebra.EssFiniteType ℂ (valRing ν) := hp.essFiniteType_constants
  obtain ⟨z,hz⟩ := hp.normalized
  have h := exists_hasShift_of_essFiniteType δ hz
  refine ⟨h, ?_, isDRegular_iff_hasShift_zero hz δ⟩
  intro hne
  obtain ⟨s,hs⟩ := exists_exactShift_of_hasShift δ h hne
  exact ⟨s,hs,exactShift_types δ hp hs⟩
