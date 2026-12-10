module

public import Mathlib.RingTheory.Etale.Kaehler
public import Mathlib.RingTheory.Localization.FractionRing
public import Mathlib.FieldTheory.Separable
import Mathlib.RingTheory.Etale.Field

/-! Extension of a derivation to a formally étale algebra by base change of differentials. -/

public section

namespace Derivation

variable {R A B : Type*} [CommRing R] [CommRing A] [CommRing B]
  [Algebra R A] [Algebra R B] [Algebra A B] [IsScalarTower R A B] [Algebra.FormallyEtale A B]

/-- Every derivation from the base into a formally étale algebra extends uniquely across it. -/
theorem existsUnique_extend_of_formallyEtale (d : Derivation R A B) :
    ∃! D : Derivation R B B, ∀ x : A, D (algebraMap A B x) = d x := by
  let e := KaehlerDifferential.tensorKaehlerEquivOfFormallyEtale R A B
  let t := (LinearMap.liftBaseChangeEquiv B (M := KaehlerDifferential R A) (N := B)).trans
    (LinearEquiv.congrLeft B B e)
  let U := KaehlerDifferential.linearMapEquivDerivation R B (M := B)
  let E := ((KaehlerDifferential.linearMapEquivDerivation R A (M := B)).symm.toEquiv.trans
    t.toEquiv).trans U.toEquiv
  have he (d' : Derivation R A B) (x : A) : E d' (algebraMap A B x) = d' x := by
    change d'.liftKaehlerDifferential.liftBaseChange B
      (e.symm (KaehlerDifferential.D R B (algebraMap A B x))) = _
    rw [KaehlerDifferential.tensorKaehlerEquivOfFormallyEtale_symm_D_algebraMap,
      LinearMap.liftBaseChange_one_tmul, liftKaehlerDifferential_comp_D]
  refine ⟨E d, he d, ?_⟩
  intro D h
  obtain ⟨d', rfl⟩ := E.surjective D
  apply congrArg E
  ext x
  exact (he d' x).symm.trans (h x)

section FractionField

open scoped nonZeroDivisors

/-- A derivation extends uniquely through a fraction field and a separable field extension. -/
theorem existsUnique_extend_fraction_separable {S A : Type*} (K L : Type*)
    [CommRing S] [CommRing A] [Field K] [Field L] [Algebra S A] [Algebra S K] [Algebra S L]
    [Algebra A K] [IsFractionRing A K] [Algebra K L] [Algebra.IsSeparable K L]
    [IsScalarTower S A K] [IsScalarTower S K L] (d : Derivation S A A) :
    ∃! D : Derivation S L L, ∀ x : A, D (algebraMap K L (algebraMap A K x)) =
      algebraMap K L (algebraMap A K (d x)) := by
  let : Algebra A L := ((algebraMap K L).comp (algebraMap A K)).toAlgebra
  let : IsScalarTower A K L := .of_algebraMap_eq' rfl
  let : IsScalarTower S A L := .of_algebraMap_eq fun c => by
    change algebraMap S L c = algebraMap K L (algebraMap A K (algebraMap S A c))
    rw [← IsScalarTower.algebraMap_apply S A K, ← IsScalarTower.algebraMap_apply S K L]
  let : Algebra.FormallyEtale A K := Algebra.FormallyEtale.of_isLocalization A⁰
  let : Algebra.FormallyEtale K L := Algebra.FormallyEtale.of_isSeparable K L
  let : Algebra.FormallyEtale A L := Algebra.FormallyEtale.comp A K L
  exact ((Algebra.linearMap A L).compDer d).existsUnique_extend_of_formallyEtale

end FractionField
end Derivation
