module

public import QS.Lib.ThreefoldFibreChartTop
public import QS.Lib.ThreefoldFibreDifferential
import QS.Proofs.PlaceInduced
import QS.Lib.EtaleDerivation
import Mathlib.RingTheory.Etale.Field
import Mathlib.FieldTheory.Perfect
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Tactic.FinCases

/-! The chart evaluation sends rescaled coordinates to the valuation ring.
Its specialization to the residue field acquires the induced derivation. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading
noncomputable section
variable {I : Ideal ChartRing} [I.IsPrime]

theorem chart_eval_integral (P : InfinityPlace I) (h : P.ring) (x : Fin 3 → P.ring) (e : P.ring)
    (hx : ∀ j, (x j : Closure I) = (h : Closure I)*velocity I j)
    (he : (e : Closure I) = (h : Closure I)^2*chartCoord I .eta) :
    ∀ s ∈ chartAlgebra I (h : Closure I), s ∈ P.ring := by
  intro s hs
  induction hs using Algebra.adjoin_induction with
  | mem s hs =>
    rcases hs with rfl | ⟨j,rfl⟩
    · exact h.property
    cases j with
    | t =>
      rw [scaledCoord,show coordVelocityWeight .t = 0 from rfl,pow_zero,one_mul]
      exact P.base (positionParam I 0)
    | c =>
      rw [scaledCoord,show coordVelocityWeight .c = 0 from rfl,pow_zero,one_mul]
      exact P.base (positionParam I 1)
    | d =>
      rw [scaledCoord,show coordVelocityWeight .d = 0 from rfl,pow_zero,one_mul]
      exact P.base (positionParam I 2)
    | a => simpa only [scaledCoord,coordVelocityWeight,pow_one] using hx 0 ▸ (x 0).property
    | u => simpa only [scaledCoord,coordVelocityWeight,pow_one] using hx 1 ▸ (x 1).property
    | v => simpa only [scaledCoord,coordVelocityWeight,pow_one] using hx 2 ▸ (x 2).property
    | eta => change (h : Closure I)^2*chartCoord I .eta ∈ _; rw [← he]; exact e.property
  | algebraMap b => exact P.base b
  | add _ _ _ _ hx hy => exact P.ring.toSubring.add_mem hx hy
  | mul _ _ _ _ hx hy => exact P.ring.toSubring.mul_mem hx hy

private def restrict_chart {B F : Type} [Field B] [Field F] [Algebra ℂ B] [Algebra B F] [Algebra ℂ F]
    [IsScalarTower ℂ B F] (S : Subalgebra B F) (D' : Derivation ℂ F F)
    (hs : ∀ a ∈ S, D' a ∈ S) : Derivation ℂ S S where
  toFun a := ⟨D' (a : F),hs _ a.property⟩
  map_add' x y := Subtype.ext (map_add D' _ _)
  map_smul' c y := Subtype.ext (D'.map_smul c (y : F))
  map_one_eq_zero' := Subtype.ext D'.map_one_eq_zero
  leibniz' x y := Subtype.ext (D'.leibniz _ _)

@[expose] def chartResidue (P : InfinityPlace I) (h : P.ring)
    (hr : ∀ s ∈ chartAlgebra I (h : Closure I), s ∈ P.ring) :
    chartAlgebra I (h : Closure I) →+* IsLocalRing.ResidueField P.ring :=
  P.residue.comp ((chartAlgebra I (h : Closure I)).val.toRingHom.codRestrict P.ring.toSubring (fun s => hr _ s.property))

/-- Residue dynamics on all rescaled chart functions. The ambient
derivation is the one induced by D-invariance of the original prime. -/
theorem exists_chart_derivation (k : Constants ℂ) (hs : IsDStable k I)
    (hd : Algebra.trdeg (positionField I) (FunctionField I) = 1)
    (P : InfinityPlace I) (h : P.ring) (x : Fin 3 → P.ring) (e : P.ring)
    (hh : P.residue h = 0) (hx : ∀ j, (x j : Closure I) = (h : Closure I)*velocity I j)
    (he : (e : Closure I) = (h : Closure I)^2*chartCoord I .eta) (j : Fin 3) (hj : x j = 1) :
    let := (P.residueBase.comp (algebraMap ℂ (positionField I))).toAlgebra
    let φ := chartResidue P h (chart_eval_integral P h x e hx he)
    ∃ (D' : Derivation ℂ (Closure I) (Closure I)) (d : Derivation ℂ (IsLocalRing.ResidueField P.ring)
      (IsLocalRing.ResidueField P.ring)), (∀ i, D' (chartCoord I i) = chartValue I (D k (coord i))) ∧
      ∀ y z : chartAlgebra I (h : Closure I), (z : Closure I) = (h : Closure I)*D' (y : Closure I) →
        d (φ y) = φ z := by
  let B := positionField I
  let L := IsLocalRing.ResidueField P.ring
  let H : Closure I := h
  let S := chartAlgebra I H
  letI : Algebra B L := P.residueBase.toAlgebra
  letI : Algebra ℂ L := (P.residueBase.comp (algebraMap ℂ B)).toAlgebra
  letI : IsScalarTower ℂ B L := .of_algebraMap_eq (fun _ => rfl)
  letI : CharZero B := Algebra.charZero_of_charZero ℂ _
  letI : CharZero L := Algebra.charZero_of_charZero B _
  letI : Algebra.IsAlgebraic B L := P.residue_algebraic hd
  let hr := chart_eval_integral P h x e hx he
  let φ : S →ₐ[B] L := ⟨chartResidue P h hr,fun _ => rfl⟩
  have hdS : Algebra.trdeg B S ≤ 1 :=
    (trdeg_le_of_injective S.val Subtype.val_injective).trans (closure_dimension hd).le
  obtain ⟨D₀,h₀,_⟩ := QS.PlaceInduced.proof k I inferInstance hs (FunctionField I)
  letI : CharZero (FunctionField I) := Algebra.charZero_of_charZero ℂ _
  letI : Algebra.FormallyEtale (FunctionField I) (Closure I) :=
    Algebra.FormallyEtale.of_isSeparable _ _
  obtain ⟨D',hD,_⟩ := ((Algebra.linearMap (FunctionField I) (Closure I)).compDer D₀).existsUnique_extend_of_formallyEtale
  have hc (i : Coord) : D' (chartCoord I i) = chartValue I (D k (coord i)) := by
    have eq : D₀ (toFF I (coord i)) = toFF I (D k (coord i)) := by simpa [toExt] using h₀ (coord i)
    exact (hD (toFF I (coord i))).trans (congrArg (incl I) eq)
  have h1 : H*velocity I j = 1 := (hx j).symm.trans (congrArg Subtype.val hj)
  obtain ⟨⟨l,hl,ht⟩,hS⟩ := chart_stable k D' hc H j h1
  let δ := restrict_chart S (H • D') hS
  let a := chartH I H
  have hne : a ≠ 0 := by
    intro ez
    have H0 := congrArg Subtype.val ez
    change H = 0 at H0
    rw [H0,zero_mul] at h1
    exact zero_ne_one h1
  have hdiv : a ∣ δ a := ⟨⟨l,hl⟩,Subtype.ext ht⟩
  obtain ⟨d,hd'⟩ := extend_boundary_derivation δ φ hdS hne hh hdiv
  refine ⟨D',d,hc,fun y z hz => (hd' y).trans (congrArg φ (Subtype.ext hz.symm))⟩

end
end QS.ThreefoldFibreProof
