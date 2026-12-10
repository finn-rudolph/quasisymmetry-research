module

public import QS.Defs.Places
public import Mathlib.RingTheory.EssentialFiniteness
import QS.Lib.ParameterValuation
import QS.Lib.ResidueParameters
import Mathlib.RingTheory.AlgebraicIndependent.TranscendenceBasis
import Mathlib.RingTheory.AlgebraicIndependent.AlgebraicClosure
import Mathlib.Logic.Equiv.Fin.Basic
import Mathlib.Tactic.FinCases

namespace QS.TStar

open scoped IntermediateField

/-- Over two independent parameters in a function field of transcendence degree two,
there is a divisorial valuation above the zero of the first, generic in the second. -/
public theorem exists_generic_parameter_place {F : Type} [Field F] [Algebra ℂ F] [Algebra.EssFiniteType ℂ F]
    (t x : F) (hi : AlgebraicIndependent ℂ ![t, x]) (hdim : Algebra.trdeg ℂ F = 2) :
    ∃ ν : AddValuation F (WithTop ℤ), IsPlace ν ∧ 0 < ν t ∧ ResidueIndep ν ![x] := by
  let xs : Fin 1 → F := ![x]
  let B := IntermediateField.adjoin ℂ (Set.range xs)
  let L := IntermediateField.adjoin B {t}
  have hopt : AlgebraicIndependent ℂ (fun o : Option (Fin 1) => o.elim t xs) := by
    convert hi.comp (finSuccEquiv 1).symm (finSuccEquiv 1).symm.injective using 1
    funext o
    cases o with
    | none => rfl
    | some i => fin_cases i; rfl
  have hxs := (AlgebraicIndependent.option_iff.mp hopt).1
  have htrans : Transcendental B t :=
    IntermediateField.transcendental_adjoin_iff.mpr (AlgebraicIndependent.option_iff.mp hopt).2
  have basis := hi.isTranscendenceBasis_of_trdeg_le_of_finite (by simp [hdim])
  have hxB : x ∈ B := IntermediateField.subset_adjoin ℂ _ ⟨0, rfl⟩
  have hle : Algebra.adjoin ℂ (Set.range ![t, x]) ≤ L.toSubalgebra.restrictScalars ℂ := by
    apply Algebra.adjoin_le
    rintro _ ⟨i, rfl⟩
    fin_cases i
    · exact IntermediateField.subset_adjoin B _ (Set.mem_singleton t)
    · exact L.algebraMap_mem (⟨x, hxB⟩ : B)
  let : Algebra.IsAlgebraic L F := ⟨fun y =>
    (basis.isAlgebraic.1 y).tower_top_of_subalgebra_le hle⟩
  let : Algebra.EssFiniteType B F := Algebra.EssFiniteType.of_comp ℂ B F
  let : Algebra.EssFiniteType L F := Algebra.EssFiniteType.of_comp B L F
  let : CharZero B := charZero_of_injective_algebraMap (algebraMap ℂ B).injective
  let : FiniteDimensional L F := Algebra.finite_of_essFiniteType_of_isAlgebraic
  obtain ⟨ν, ht, hB, hp⟩ := exists_parameter_valuation t htrans
  have triv (c : ℂ) (hc : c ≠ 0) : ν (algebraMap ℂ F c) = 0 := by
    rw [IsScalarTower.algebraMap_apply ℂ B F]
    exact hB _ ((map_ne_zero _).mpr hc)
  have hx' : ResidueIndep ν xs := by
    have he (P : MvPolynomial (Fin 1) ℂ) (hne : P ≠ 0) : ν (MvPolynomial.aeval xs P) = 0 := by
      have hval : MvPolynomial.aeval xs P ∈ B :=
        IntermediateField.algebra_adjoin_le_adjoin ℂ _ ((Algebra.adjoin_range_eq_range_aeval ℂ xs).symm ▸ ⟨P, rfl⟩)
      exact hB ⟨_, hval⟩ (fun hz => hne (hxs.eq_zero_of_aeval_eq_zero _ (congrArg Subtype.val hz)))
    refine ⟨fun i => ?_, he⟩
    simpa using (he (MvPolynomial.X i) (MvPolynomial.X_ne_zero i)).ge
  refine ⟨ν, ⟨triv, hp, 1, by rw [hdim]; norm_num, ⟨xs, hx'⟩, ?_⟩, ht, hx'⟩
  rintro ⟨y, hy⟩
  have hbig := (hy.independent_with_parameter ht htrans.ne_zero).cardinalMk_le_trdeg
  simp [hdim] at hbig
  have bad : (3 : ℕ) ≤ 2 := by exact_mod_cast hbig
  omega

end QS.TStar
