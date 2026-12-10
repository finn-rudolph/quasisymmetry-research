module

public import QS.Lib.RationalCoordinatePlace
public import QS.Proofs.TStarChartDomain
import QS.Lib.CertChart
import Mathlib.Tactic.FinCases

/-! The divisor defined by a single independent coordinate in the chart function field. -/

-- The chart domain is supplied by a theorem, so the zero ideal proof is carried explicitly.
set_option linter.concreteInstances false

public section
namespace QS.TStar

abbrev ChartField := FunctionField (⊥ : Ideal ChartRing)

@[expose] noncomputable def fieldCoord (i : Coord) : ChartField := toFF ⊥ (coord i)

theorem fieldCoord_independent [(⊥ : Ideal ChartRing).IsPrime] : AlgebraicIndependent ℂ fieldCoord := by
  let m := IsScalarTower.toAlgHom ℂ ChartRing ChartField
  have hm : Function.Injective m :=
    (IsFractionRing.injective (ChartRing ⧸ (⊥ : Ideal ChartRing)) ChartField).comp
      (RingEquiv.quotientBot ChartRing).symm.injective
  exact algebraicIndependent_coord.map' (f := m) hm

theorem fieldCoord_adjoin [(⊥ : Ideal ChartRing).IsPrime] :
    IntermediateField.adjoin ℂ (Set.range fieldCoord) = ⊤ := by
  let K := IntermediateField.adjoin ℂ (Set.range fieldCoord)
  have hx (i : Coord) : fieldCoord i ∈ K := IntermediateField.subset_adjoin _ _ ⟨i,rfl⟩
  have hinv (j : Fin 3) : toFF ⊥ (proj (xi j)) ∈ K := by
    have he : fieldCoord (position j) * toFF ⊥ (proj (xi j)) = 1 := by
      change toFF ⊥ _ * toFF ⊥ _ = 1
      rw [← map_mul,Cert.coord_mul_inv,map_one]
    rw [← inv_eq_of_mul_eq_one_right he]
    exact K.inv_mem (hx _)
  have hchart (f : ChartRing) : toFF ⊥ f ∈ K := by
    obtain ⟨P,rfl⟩ := Ideal.Quotient.mkₐ_surjective ℂ relations f
    induction P using MvPolynomial.induction_on with
    | C a => exact K.algebraMap_mem a
    | add u v hu hv => simpa only [map_add] using K.add_mem hu hv
    | mul_X u j hu =>
      rw [map_mul,map_mul]
      exact K.mul_mem hu (by cases j with | inl i => exact hx i | inr j => exact hinv j)
  apply top_unique
  intro f _
  obtain ⟨a,b,_,rfl⟩ := IsFractionRing.div_surjective (ChartRing ⧸ (⊥ : Ideal ChartRing)) f
  obtain ⟨p,rfl⟩ := Ideal.Quotient.mk_surjective a
  obtain ⟨q,rfl⟩ := Ideal.Quotient.mk_surjective b
  exact K.div_mem (hchart p) (hchart q)

@[expose] def coordEnumeration : Fin 7 ≃ Coord where
  toFun := ![.t,.c,.d,.a,.u,.v,.eta]
  invFun
    | .t => 0 | .c => 1 | .d => 2 | .a => 3 | .u => 4 | .v => 5 | .eta => 6
  left_inv i := by fin_cases i <;> rfl
  right_inv i := by cases i <;> rfl

noncomputable abbrev otherCoordinateField [(⊥ : Ideal ChartRing).IsPrime] (i : Coord) :=
  IntermediateField.adjoin ℂ (fieldCoord '' ({i}ᶜ : Set Coord))

theorem otherCoordinate_mem [(⊥ : Ideal ChartRing).IsPrime] {j i : Coord} (h : j ≠ i) :
    fieldCoord j ∈ otherCoordinateField i := IntermediateField.subset_adjoin _ _ ⟨j,h,rfl⟩

theorem chart_coordinate_place [(⊥ : Ideal ChartRing).IsPrime] (i : Coord) :
    ∃ ν : AddValuation ChartField (WithTop ℤ), IsPlace ν ∧ ν (fieldCoord i) = 1 ∧
      (∀ c : otherCoordinateField i, c ≠ 0 → ν (c : ChartField) = 0) ∧
      ∀ x : ChartField, 0 ≤ ν x → ∃ c : otherCoordinateField i, 0 < ν (x - (c : ChartField)) := by
  let e := coordEnumeration.trans (Equiv.swap .t i)
  let y := fieldCoord ∘ e
  have h0 : e 0 = i := by change Equiv.swap Coord.t i Coord.t = i; exact Equiv.swap_apply_left _ _
  have hy := fieldCoord_independent.comp e e.injective
  have hg : IntermediateField.adjoin ℂ (Set.range y) = ⊤ := by
    rw [show Set.range y = Set.range fieldCoord from e.surjective.range_comp _,fieldCoord_adjoin]
  have hk : parameterConstants y = otherCoordinateField i := by
    apply congrArg (IntermediateField.adjoin ℂ)
    ext a
    constructor
    · rintro ⟨j,rfl⟩
      exact ⟨e j.succ, fun he => Fin.succ_ne_zero j (e.injective (he.trans h0.symm)), rfl⟩
    · rintro ⟨j,hj,rfl⟩
      obtain ⟨n,rfl⟩ := e.surjective j
      cases n using Fin.cases with
      | zero => exact (hj h0).elim
      | succ n => exact ⟨n,rfl⟩
  obtain ⟨ν,hp,hz,hc,ha⟩ := rational_coordinate_place hy hg
  refine ⟨ν,hp,?_,?_,?_⟩
  · simpa only [y,Function.comp_apply,h0] using hz
  · rwa [← hk]
  · rwa [← hk]

end QS.TStar
