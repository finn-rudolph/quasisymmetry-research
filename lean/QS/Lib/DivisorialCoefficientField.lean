module

public import QS.Lib.DivisorialValuationRing
public import QS.Lib.GradedDerivation
import Mathlib.FieldTheory.IntermediateField.Adjoin.Algebra
public import Mathlib.FieldTheory.IntermediateField.Adjoin.Basic
import Mathlib.RingTheory.AlgebraicIndependent.TranscendenceBasis
import Mathlib.Algebra.CharP.Algebra
import Mathlib.RingTheory.Valuation.IsTrivialOn

/-! A lift of a residual transcendence basis gives a coefficient field on which the valuation
is trivial. Adjoining a uniformizer to that field gives a one-dimensional model. -/

public section

namespace QS.TStar

variable {F : Type} [Field F] {ν : AddValuation F (WithTop ℤ)}

theorem ResidueIndep.algebraicIndependent [Algebra ℂ F] {ι : Type} {f : ι → F}
    (h : ResidueIndep ν f) : AlgebraicIndependent ℂ f := by
  apply algebraicIndependent_iff.mpr
  intro p he
  by_contra hn
  simpa [he] using h.2 p hn

theorem ResidueIndep.trivial_on_adjoin [Algebra ℂ F] {ι : Type} {f : ι → F}
    (h : ResidueIndep ν f) {x : F} (hx : x ∈ IntermediateField.adjoin ℂ (Set.range f))
    (hn : x ≠ 0) : ν x = 0 := by
  obtain ⟨p,q,rfl⟩ := (IntermediateField.mem_adjoin_range_iff ℂ f x).mp hx
  have hp : p ≠ 0 := fun h => hn (by simp [h])
  have hq : q ≠ 0 := fun h => hn (by simp [h])
  rw [div_eq_mul_inv, ν.map_mul, ν.map_inv, h.2 p hp, h.2 q hq]
  decide

theorem ResidueIndep.trdeg_over_adjoin_le_one [Algebra ℂ F] {r : ℕ} {f : Fin r → F}
    (hf : ResidueIndep ν f) (hr : Algebra.trdeg ℂ F = r + 1) :
    Algebra.trdeg (IntermediateField.adjoin ℂ (Set.range f)) F ≤ 1 := by
  let k := IntermediateField.adjoin ℂ (Set.range f)
  let x (i : Fin r) : k := ⟨f i, IntermediateField.subset_adjoin _ _ ⟨i,rfl⟩⟩
  have h : AlgebraicIndependent ℂ x := (k.val.algebraicIndependent_iff k.val.injective).mp
    hf.algebraicIndependent
  have hle : (r : Cardinal) ≤ Algebra.trdeg ℂ k := by simpa using h.cardinalMk_le_trdeg
  apply (Cardinal.add_nat_le_add_nat_iff r).mp
  calc Algebra.trdeg k F + r ≤ Algebra.trdeg k F + Algebra.trdeg ℂ k := add_le_add_right hle _
       _ = Algebra.trdeg ℂ F := (add_comm ..).trans (trdeg_add_eq ℂ k (A := F))
       _ = 1 + r := hr.trans (add_comm ..)

open scoped IntermediateField.algebraAdjoinAdjoin

theorem essFiniteType_of_one_variable {k : Type} [Field k] [CharZero k] [Algebra k F]
    [Algebra.EssFiniteType k F] (i : k →+* valRing ν) (hi : ∀ c, (i c : F) = algebraMap k F c)
    (htriv : ∀ c : k, c ≠ 0 → ν (algebraMap k F c) = 0)
    (htr : Algebra.trdeg k F ≤ 1) {z : F} (hz : ν z = 1) : i.EssFiniteType := by
  classical
  let : (AddValuation.toValuation ν).IsTrivialOn k := ⟨htriv⟩
  have ht : Transcendental k z :=
    Valuation.transcendental_of_ne_one k z (uniformizer_ne_zero hz)
      (v := AddValuation.toValuation ν) (show ν z ≠ 0 by rw [hz]; decide)
  have hx : AlgebraicIndependent k (fun _ : Fin 1 => z) := algebraicIndependent_unique_type_iff.mpr ht
  have hb := hx.isTranscendenceBasis_of_trdeg_le_of_finite (by simpa using htr)
  let A := Algebra.adjoin k ({z} : Set F)
  let K := IntermediateField.adjoin k ({z} : Set F)
  have halg := hb.isAlgebraic_field
  have heq : Set.range (fun _ : Fin 1 => z) = {z} := Set.range_const
  rw [heq] at halg
  let : Algebra.IsAlgebraic K F := halg
  let : CharZero K := charZero_of_injective_ringHom (algebraMap k K).injective
  let : Algebra.EssFiniteType K F := .of_comp k K F
  let : FiniteDimensional K F := Algebra.finite_of_essFiniteType_of_isAlgebraic
  let a : A := ⟨z, Algebra.self_mem_adjoin_singleton k z⟩
  let : IsPrincipalIdealRing A := IsPrincipalIdealRing.of_surjective (Polynomial.aeval a)
    (fun b => by
      obtain ⟨p,hp⟩ := Algebra.adjoin_eq_exists_aeval k z b
      exact ⟨p, Subtype.ext (by simpa [a] using hp)⟩)
  have hA (u : A) : (u : F) ∈ valRing ν := by
    let S : Subalgebra k F := { (valRing ν).toSubring with algebraMap_mem' := fun c => hi c ▸ (i c).2 }
    have hle : A ≤ S :=
      Algebra.adjoin_le (Set.singleton_subset_iff.mpr ((mem_valRing _ _).mpr (by simp [hz])))
    exact hle u.2
  let j := A.val.toRingHom.codRestrict (valRing ν).toSubring hA
  have hj := essFiniteType_of_finite_dedekind_extension K j (fun _ => rfl) a
    (uniformizer_ne_zero hz) (show 0 < ν z by simp [hz])
  have eq : j.comp (algebraMap k A) = i := RingHom.ext fun c => Subtype.ext (hi c).symm
  rw [← eq]
  exact (RingHom.essFiniteType_algebraMap.mpr inferInstance).comp hj

theorem IsPlace.essFiniteType_constants [Algebra ℂ F] [Algebra.EssFiniteType ℂ F]
    (hp : IsPlace ν) : (placeConstants hp).EssFiniteType := by
  classical
  obtain ⟨r,hr,⟨f,hf⟩,_⟩ := hp.divisorial
  let k := IntermediateField.adjoin ℂ (Set.range f)
  let : Algebra.EssFiniteType k F := .of_comp ℂ k F
  let : Algebra.EssFiniteType ℂ k := IntermediateField.essFiniteType_iff.mpr
    (IntermediateField.fg_adjoin_of_finite (Set.finite_range f))
  have htriv (c : k) (hc : c ≠ 0) : ν (c : F) = 0 :=
    hf.trivial_on_adjoin c.2 (by simpa using hc)
  let i := k.val.toRingHom.codRestrict (valRing ν).toSubring fun c => (mem_valRing _ _).mpr
    (by
      by_cases hc : c = 0
      · simp [hc]
      · exact (htriv c hc).ge)
  obtain ⟨z,hz⟩ := hp.normalized
  let : CharZero k := charZero_of_injective_ringHom (algebraMap ℂ k).injective
  have hi := essFiniteType_of_one_variable i (fun _ => rfl) htriv (hf.trdeg_over_adjoin_le_one hr) hz
  exact (RingHom.essFiniteType_algebraMap.mpr (inferInstance : Algebra.EssFiniteType ℂ k)).comp hi

end QS.TStar
