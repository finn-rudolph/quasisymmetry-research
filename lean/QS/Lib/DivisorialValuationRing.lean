module

public import QS.Lib.DiscretePlace
public import Mathlib.RingTheory.DedekindDomain.AdicValuation.Valuation
public import Mathlib.RingTheory.RingHom.EssFiniteType
public import Mathlib.FieldTheory.Separable
import Mathlib.RingTheory.Valuation.LocalSubring
import Mathlib.RingTheory.DedekindDomain.IntegralClosure

/-! A discrete valuation ring in a one-variable function field over a coefficient field
is essentially of finite type. -/

public section

namespace QS.TStar

variable {F : Type} [Field F] {ν : AddValuation F (WithTop ℤ)}

/-- A valuation ring dominating a nonzero prime of a Dedekind domain is already
the localization at that prime. Every element has a denominator outside the prime. -/
theorem essFiniteType_of_dedekind_center {A : Type*} [CommRing A] [IsDedekindDomain A]
    [Algebra A F] [IsFractionRing A F] (i : A →+* valRing ν)
    (hi : ∀ a, (i a : F) = algebraMap A F a)
    (hp : RingHom.ker ((resMap ν).comp i) ≠ ⊥) : i.EssFiniteType := by
  classical
  let p : IsDedekindDomain.HeightOneSpectrum A := ⟨_, RingHom.ker_isPrime _, hp⟩
  let := i.toAlgebra
  apply (Algebra.essFiniteType_iff A (valRing ν)).mpr
  refine ⟨∅, fun u => ?_⟩
  rw [Finset.coe_empty, Algebra.adjoin_empty]
  obtain ⟨a, b, H⟩ := p.exists_primeCompl_mul_eq_or_mul_eq (u : F)
  have hb : IsUnit (i (b : A)) := by
    apply (IsLocalRing.residue_ne_zero_iff_isUnit (i (b : A))).mp
    exact b.2
  have denom (a b : A) (hu : IsUnit (i b)) (H : u * i b = i a) :
      ∃ t ∈ (⊥ : Subalgebra A (valRing ν)), IsUnit t ∧ u * t ∈ (⊥ : Subalgebra A (valRing ν)) :=
    ⟨i b, Algebra.mem_bot.mpr ⟨b, rfl⟩, hu, Algebra.mem_bot.mpr ⟨a,H.symm⟩⟩
  rcases H with H | H
  · apply denom a b hb
    apply Subtype.ext
    change (u : F) * (i (b : A) : F) = (i a : F)
    rwa [hi, hi]
  · have he : u * i a = i (b : A) := by
      apply Subtype.ext
      change (u : F) * (i a : F) = (i (b : A) : F)
      rwa [hi, hi]
    exact denom b a (isUnit_of_mul_isUnit_right (he.symm ▸ hb)) he


/-- Normalization of a one-dimensional base and localization at the valuation's center.
The element a witnesses that the center has positive height. -/
theorem essFiniteType_of_finite_dedekind_extension {A : Type*} [CommRing A] [IsDedekindDomain A]
    (K : Type*) [Field K] [Algebra A K] [IsFractionRing A K] [Algebra A F] [Algebra K F]
    [IsScalarTower A K F] [FiniteDimensional K F] [Algebra.IsSeparable K F]
    (i : A →+* valRing ν) (hi : ∀ a, (i a : F) = algebraMap A F a)
    (a : A) (h0 : algebraMap A F a ≠ 0) (ha : 0 < ν (algebraMap A F a)) :
    i.EssFiniteType := by
  let C := integralClosure A F
  let : IsDedekindDomain C := integralClosure.isDedekindDomain A K F
  let : IsFractionRing C F := IsIntegralClosure.isFractionRing_of_finite_extension A K F C
  let : Module.Finite A C := IsIntegralClosure.finite A K F C
  let := i.toAlgebra
  let : IsScalarTower A (valRing ν) F := .of_algebraMap_eq fun a => (hi a).symm
  have hC (u : C) : (u : F) ∈ valRing ν := by
    have hu : IsIntegral (valRing ν) (u : F) := u.2.tower_top
    obtain ⟨v,hv⟩ := (isIntegrallyClosed_iff F).mp (inferInstance : IsIntegrallyClosed (valRing ν)) hu
    exact hv ▸ v.2
  let j := C.val.toRingHom.codRestrict (valRing ν).toSubring hC
  have hy : RingHom.ker ((resMap ν).comp j) ≠ ⊥ := by
    intro he
    have hm : algebraMap A C a ∈ RingHom.ker ((resMap ν).comp j) := (resMap_eq_zero_iff _).mpr ha
    rw [he, Ideal.mem_bot] at hm
    exact h0 (congrArg (fun u : C => (u : F)) hm)
  have e := essFiniteType_of_dedekind_center j (fun _ => rfl) hy
  have hcomp : j.comp (algebraMap A C) = i := RingHom.ext fun b => Subtype.ext (hi b).symm
  rw [← hcomp]
  exact (RingHom.essFiniteType_algebraMap.mpr inferInstance).comp e

end QS.TStar
