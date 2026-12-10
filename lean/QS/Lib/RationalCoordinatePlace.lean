module

public import QS.Lib.DivisorialPlaceConstruction
public import Mathlib.FieldTheory.RatFunc.AsPolynomial
public import Mathlib.RingTheory.HahnSeries.Valuation
public import Mathlib.RingTheory.LaurentSeries
import Mathlib.RingTheory.AlgebraicIndependent.TranscendenceBasis
import Mathlib.Data.Fin.Tuple.Basic

/-! The coordinate divisor of a purely transcendental field and its coefficient field. -/

public section

namespace QS.TStar

open scoped RatFunc

variable {F : Type} [Field F] [Algebra ℂ F] {r : ℕ}

noncomputable abbrev parameterConstants (y : Fin (r+1) → F) :=
  IntermediateField.adjoin ℂ (Set.range (Fin.tail y))

open scoped IntermediateField.algebraAdjoinAdjoin in
theorem transcendenceBasis_of_field_generators {ι : Type} {y : ι → F}
    (hy : AlgebraicIndependent ℂ y) (hgen : IntermediateField.adjoin ℂ (Set.range y) = ⊤) :
    IsTranscendenceBasis ℂ y := by
  apply hy.isTranscendenceBasis_iff_isAlgebraic.mpr
  let A := Algebra.adjoin ℂ (Set.range y)
  let : IsFractionRing A F := .of_field _ _ fun x => by
    have hx : x ∈ IntermediateField.adjoin ℂ (Set.range y) := hgen ▸ IntermediateField.mem_top
    obtain ⟨a,ha,b,hb,he⟩ := IntermediateField.mem_adjoin_iff_div.mp hx
    exact ⟨⟨a,ha⟩,⟨b,hb⟩,he⟩
  exact IsLocalization.isAlgebraic F (nonZeroDivisors A)

omit [Algebra ℂ F] in
/-- An embedding sending a transcendental generator to X and constants to constant series. -/
theorem exists_parameter_embedding {k : Type} [Field k] [Algebra k F] {p : F}
    (ht : Transcendental k p) (hg : IntermediateField.adjoin k {p} = ⊤) :
    ∃ φ : F →+* LaurentSeries k, φ p = HahnSeries.single 1 1 ∧
      ∀ c : k, φ (algebraMap k F c) = HahnSeries.C c := by
  let E := ((RatFunc.algEquivOfTranscendental p ht).trans (IntermediateField.equivOfEq hg)).trans
    IntermediateField.topEquiv
  let φ := (algebraMap (RatFunc k) (LaurentSeries k)).comp E.symm.toRingHom
  have hX : E RatFunc.X = p := RatFunc.algEquivOfTranscendental_X p ht
  refine ⟨φ, ?_, fun c => ?_⟩
  · change algebraMap _ _ (E.symm p) = _
    rw [← hX, E.symm_apply_apply]
    exact RatFunc.coe_X
  · change algebraMap _ _ (E.symm (algebraMap k F c)) = _
    rw [E.symm.commutes]
    change algebraMap _ _ (algebraMap (Polynomial k) (RatFunc k) (Polynomial.C c)) = _
    rw [← IsScalarTower.algebraMap_apply]
    simp

open scoped IntermediateField.algebraAdjoinAdjoin in
theorem rational_coordinate_place {y : Fin (r+1) → F} (hy : AlgebraicIndependent ℂ y)
    (hgen : IntermediateField.adjoin ℂ (Set.range y) = ⊤) :
    ∃ ν : AddValuation F (WithTop ℤ), IsPlace ν ∧ ν (y 0) = 1 ∧
      (∀ c : parameterConstants y, c ≠ 0 → ν (c : F) = 0) ∧
      ∀ x : F, 0 ≤ ν x → ∃ c : parameterConstants y, 0 < ν (x - (c : F)) := by
  let k := parameterConstants y
  have he : y '' ({0}ᶜ : Set (Fin (r+1))) = Set.range (Fin.tail y) := by
    rw [← Fin.range_succ, ← Set.range_comp]; rfl
  have ht := hy.transcendental_adjoin (s := {0}ᶜ) (i := 0) (by simp)
  rw [he] at ht
  have htk : Transcendental k (y 0) := ht.extendScalars k
  have hg : IntermediateField.adjoin k {y 0} = ⊤ := by
    apply IntermediateField.restrictScalars_injective ℂ
    rw [IntermediateField.adjoin_adjoin_left, Set.union_singleton, ← Fin.range_fin_succ, hgen]
    rfl
  obtain ⟨φ,hp,hc⟩ := exists_parameter_embedding htk hg
  let ν := (HahnSeries.addVal ℤ k).comap φ
  have hcoeff (c : k) : φ (c : F) = HahnSeries.C c := hc c
  have hν (x : F) : ν x = (φ x).orderTop := rfl
  have hz : ν (y 0) = 1 := by rw [hν,hp,HahnSeries.orderTop_single one_ne_zero]; rfl
  have hconst (c : k) (hn : c ≠ 0) : ν (c : F) = 0 := by
    rw [hν, hcoeff c, HahnSeries.C_apply, HahnSeries.orderTop_single hn]; rfl
  let b (i : Fin r) : k := ⟨Fin.tail y i, IntermediateField.subset_adjoin _ _ ⟨i,rfl⟩⟩
  have hb : AlgebraicIndependent ℂ b := (k.val.algebraicIndependent_iff k.val.injective).mp
    (hy.comp _ (Fin.succ_injective _))
  have hres : ResidueIndep ν (Fin.tail y) := by
    refine ⟨fun i => (hconst (b i) ?_).ge, fun q hn => ?_⟩
    · exact hb.ne_zero i
    · have hn' : MvPolynomial.aeval b q ≠ 0 := fun he => hn (hb.eq_zero_of_aeval_eq_zero _ he)
      exact (MvPolynomial.comp_aeval_apply b k.val q) ▸ hconst (MvPolynomial.aeval b q) hn'
  have hdim := (transcendenceBasis_of_field_generators hy hgen).cardinalMk_eq_trdeg
  have hplace := isPlace_of_residueIndep hres (by simpa using hdim.symm.le) hz (fun c hc =>
    hconst (algebraMap ℂ k c) (by simpa using (algebraMap ℂ k).injective.ne hc))
  refine ⟨ν,hplace,hz,hconst,fun x hx => ⟨(φ x).coeff 0,?_⟩⟩
  rw [hν,map_sub,hcoeff]
  apply lt_of_lt_of_le (show (0 : WithTop ℤ) < (1 : ℤ) by decide)
  apply HahnSeries.le_orderTop_iff_forall.mpr
  intro j hj
  have hj' : j < 1 := WithTop.coe_lt_coe.mp hj
  rw [HahnSeries.coeff_sub,sub_eq_zero,HahnSeries.C_apply,HahnSeries.coeff_single]
  by_cases he : j = 0
  · simp [he]
  · simp only [he, ↓reduceIte]
    exact HahnSeries.coeff_eq_zero_of_lt_orderTop ((WithTop.coe_lt_coe.mpr (show j < 0 by omega)).trans_le hx)

end QS.TStar
