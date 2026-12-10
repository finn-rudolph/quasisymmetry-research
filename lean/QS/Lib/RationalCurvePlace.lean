module

public import QS.Lib.RationalCoordinatePlace
import Mathlib.FieldTheory.RatFunc.IntermediateField

/-! A rational parametrization containing the parameter gives a curve function field
with an explicit normalized divisorial place. -/

public section
namespace QS.TStar

theorem exists_curve_place_of_embedding {F : Type} [Field F] [Algebra ℂ F]
    (f : F →ₐ[ℂ] RatFunc ℂ) (u : F) (hfu : f u = RatFunc.X) :
    Algebra.trdeg ℂ F = 1 ∧ ∃ ν : AddValuation F (WithTop ℤ), IsPlace ν := by
  have ht := (RatFunc.transcendental_X : Transcendental ℂ (RatFunc.X : RatFunc ℂ))
  have hx : AlgebraicIndependent ℂ (fun _ : Fin 1 => (RatFunc.X : RatFunc ℂ)) :=
    algebraicIndependent_unique_type_iff.mpr ht
  have hgen : IntermediateField.adjoin ℂ (Set.range (fun _ : Fin 1 => (RatFunc.X : RatFunc ℂ))) = ⊤ := by
    rw [Set.range_const]; exact RatFunc.adjoin_X
  have hdim : Algebra.trdeg ℂ (RatFunc ℂ) = 1 := by
    simpa using (transcendenceBasis_of_field_generators hx hgen).cardinalMk_eq_trdeg.symm
  have hle : Algebra.trdeg ℂ F ≤ 1 :=
    (trdeg_le_of_injective f f.injective).trans hdim.le
  obtain ⟨φ,hφ,hC⟩ := exists_parameter_embedding ht RatFunc.adjoin_X
  let ν := (HahnSeries.addVal ℤ ℂ).comap (φ.comp f.toRingHom)
  have hz : ν u = 1 := by
    change (φ (f u)).orderTop = 1
    rw [hfu,hφ,HahnSeries.orderTop_single one_ne_zero]; rfl
  have hc (c : ℂ) (hn : c ≠ 0) : ν (algebraMap ℂ F c) = 0 := by
    change (φ (f (algebraMap ℂ F c))).orderTop = _
    rw [f.commutes,hC,HahnSeries.C_apply,HahnSeries.orderTop_single hn]; rfl
  let v : Fin 0 → F := Fin.elim0
  have hr : ResidueIndep ν v := by
    refine ⟨fun i => i.elim0,fun P hn => ?_⟩
    obtain ⟨c,rfl⟩ := MvPolynomial.C_surjective (Fin 0) P
    rw [MvPolynomial.aeval_C]
    exact hc c (fun h => hn (by simp [h]))
  refine ⟨hle.antisymm (by simpa using hr.succ_le_trdeg hz),ν,?_⟩
  exact isPlace_of_residueIndep hr (by simpa using hle) hz hc

private theorem extend_fraction_embedding {A K L : Type} [CommRing A] [Field K] [Field L]
    [Algebra ℂ A] [Algebra ℂ K] [Algebra ℂ L] [Algebra A K] [IsFractionRing A K]
    [IsScalarTower ℂ A K] (q : A →ₐ[ℂ] L) (hq : Function.Injective q) :
    ∃ f : K →ₐ[ℂ] L, ∀ a : A, f (algebraMap A K a) = q a :=
  ⟨IsFractionRing.liftAlgHom (g := q) hq, IsFractionRing.lift_algebraMap (g := q.toRingHom) hq⟩

private theorem curve_place_on_fraction_ring {A : Type} [CommRing A] [IsDomain A] [Algebra ℂ A]
    (q : A →ₐ[ℂ] RatFunc ℂ) (hq : Function.Injective q) (a : A) (ha : q a = RatFunc.X) :
    Algebra.trdeg ℂ (FractionRing A) = 1 ∧
      ∃ ν : AddValuation (FractionRing A) (WithTop ℤ), IsPlace ν := by
  obtain ⟨f,hf⟩ := extend_fraction_embedding (A := A) (K := FractionRing A) (L := RatFunc ℂ) q hq
  exact exists_curve_place_of_embedding f _ ((hf a).trans ha)

theorem curve_place_of_rational_map (ρ : ChartRing →ₐ[ℂ] RatFunc ℂ) (u : ChartRing)
    (hu : ρ u = RatFunc.X) :
    let I := RingHom.ker ρ.toRingHom
    trdegMod I = 1 ∧ ∃ ν : AddValuation (FunctionField I) (WithTop ℤ), IsPlace ν := by
  let I := RingHom.ker ρ.toRingHom
  let : I.IsPrime := RingHom.ker_isPrime _
  let q : ChartRing ⧸ I →ₐ[ℂ] RatFunc ℂ := Ideal.kerLiftAlg ρ
  exact curve_place_on_fraction_ring q (Ideal.kerLiftAlg_injective ρ) (Ideal.Quotient.mk I u) hu

end QS.TStar
