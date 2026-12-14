module

public import QS.Lib.MomentFieldOrder
public import Mathlib.FieldTheory.RatFunc.Degree
public import Mathlib.RingTheory.Algebraic.Defs
import QS.Lib.MomentFieldValuationExtend
import Mathlib.RingTheory.AlgebraicIndependent.TranscendenceBasis
import Mathlib.RingTheory.AlgebraicIndependent.AlgebraicClosure
import Mathlib.Algebra.Polynomial.Lifts
import Mathlib.FieldTheory.RatFunc.AsPolynomial
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# A pole at infinity for a transcendental element (field library, lane M218)

* `isOrder_neg_intDegree`: the order at infinity `f ↦ -deg f` of the rational function field
  `F(X)` (`deg = deg num - deg denom`).
* `exists_isOrder_pole`: if `z ∈ K` is transcendental over a field `k` (any `k`-algebra structure
  on `K`), some order of `K` is trivial on `k` and has `ord z = -1`.

Proof of the second. Extend `{z}` to a transcendence basis `t` of `K/k` and let
`F = k(t \ {z})`; then `z` is transcendental over `F`, `φ : F(X) → K`, `X ↦ z`, is a field
embedding whose image contains `k[t]`, and `K` is algebraic over `k[t]`, hence over `F(X)` via
`φ`. The order at infinity of `F(X)` (trivial on `F ⊇ k`, `-1` at `X`) extends to `K` along `φ`
(`exists_isOrder_extend`). The values stay in `ℚ`; on `φ F(X)` they are integers.

Nothing here depends on a physical example.
-/

public section

namespace QS.MomentField

open Polynomial

/-- The order at infinity of rational functions, `f ↦ -deg f`. -/
theorem isOrder_neg_intDegree (F : Type*) [Field F] :
    IsOrder (fun f : RatFunc F => -(f.intDegree : ℚ)) where
  mul a b ha hb := by
    simp only [RatFunc.intDegree_mul ha hb, Int.cast_add]
    ring
  add a b _ _ hab := by
    have h : ((a + b).intDegree : ℚ) ≤ max (a.intDegree : ℚ) (b.intDegree : ℚ) := by
      exact_mod_cast RatFunc.intDegree_add_le hab
    rw [min_neg_neg]
    linarith

variable {K : Type*} [Field K]

/-- **A pole at infinity.** If `z` is transcendental over `k`, some order of `K` is trivial on
`k` and has `ord z = -1`: the order at infinity of `F(z)`, `F = k(t \ {z})` for a transcendence
basis `t ∋ z` of `K/k`, extended along the algebraic extension `K/F(z)`. -/
theorem exists_isOrder_pole {k : Type*} [Field k] [Algebra k K] {z : K}
    (hz : Transcendental k z) :
    ∃ ord : K → ℚ, IsOrder ord ∧ (∀ c : k, c ≠ 0 → ord (algebraMap k K c) = 0) ∧
      ord z = -1 := by
  obtain ⟨t, hzt, ht⟩ := exists_isTranscendenceBasis_superset (R := k) (s := ({z} : Set K))
    ((algebraicIndependent_singleton_iff (⟨z, rfl⟩ : ({z} : Set K))).mpr hz)
  have hz' : z ∈ t := hzt rfl
  set s : Set t := {i | i ≠ ⟨z, hz'⟩}
  set F := IntermediateField.adjoin k (((↑) : t → K) '' s)
  have hF : Transcendental F z :=
    IntermediateField.transcendental_adjoin_iff.mpr
      (ht.1.transcendental_adjoin (s := s) (i := ⟨z, hz'⟩) (by simp [s]))
  have hinj : Function.Injective (aeval z : F[X] →ₐ[F] K) := transcendental_iff_injective.mp hF
  set φ : RatFunc F →+* K := RatFunc.liftRingHom (aeval z : F[X] →ₐ[F] K).toRingHom
    (nonZeroDivisors_le_comap_nonZeroDivisors_of_injective _ hinj)
  have hφp : ∀ p : F[X], φ (algebraMap F[X] (RatFunc F) p) = aeval z p := fun p =>
    RatFunc.liftRingHom_algebraMap _ _ p
  have hφX : φ RatFunc.X = z := by rw [← RatFunc.algebraMap_X, hφp, aeval_X]
  have hφC : ∀ c : F, φ (RatFunc.C c) = algebraMap F K c := fun c => by
    rw [← RatFunc.algebraMap_C, hφp, aeval_C]
  -- `k[t]` lies in the image of `φ`
  have hrange : ∀ y ∈ Algebra.adjoin k (Set.range ((↑) : t → K)), ∃ a, φ a = y := by
    intro y hy
    induction hy using Algebra.adjoin_induction with
    | mem y hy =>
      obtain ⟨⟨y, hyt⟩, rfl⟩ := hy
      by_cases hyz : y = z
      · exact ⟨RatFunc.X, by rw [hφX]; exact hyz.symm⟩
      · refine ⟨RatFunc.C ⟨y, IntermediateField.subset_adjoin _ _ ⟨⟨y, hyt⟩, ?_, rfl⟩⟩, ?_⟩
        · simpa [s] using hyz
        · rw [hφC]
          rfl
    | algebraMap c =>
      exact ⟨RatFunc.C (algebraMap k F c), by rw [hφC, ← IsScalarTower.algebraMap_apply]⟩
    | add y y' _ _ ih ih' =>
      obtain ⟨a, rfl⟩ := ih
      obtain ⟨a', rfl⟩ := ih'
      exact ⟨a + a', map_add φ a a'⟩
    | mul y y' _ _ ih ih' =>
      obtain ⟨a, rfl⟩ := ih
      obtain ⟨a', rfl⟩ := ih'
      exact ⟨a * a', map_mul φ a a'⟩
  -- `K` is algebraic over `F(X)` via `φ`
  have halg : ∀ x : K, ∃ p : (RatFunc F)[X], p ≠ 0 ∧ p.eval₂ φ x = 0 := by
    intro x
    set S := Algebra.adjoin k (Set.range ((↑) : t → K))
    obtain ⟨p, hp, hpx⟩ := ht.isAlgebraic.isAlgebraic x
    have hlift : p.map (algebraMap S K) ∈ Polynomial.lifts φ := by
      rw [lifts_iff_coeff_lifts]
      intro i
      rw [coeff_map]
      exact hrange _ (p.coeff i).2
    obtain ⟨q, hq⟩ := (mem_lifts _).mp hlift
    refine ⟨q, ?_, ?_⟩
    · rintro rfl
      rw [Polynomial.map_zero] at hq
      exact hp (Polynomial.map_injective _ Subtype.val_injective
        (hq.symm.trans (Polynomial.map_zero _).symm))
    · rw [← eval_map, hq, eval_map, ← aeval_def, hpx]
  obtain ⟨ord, ho, hext⟩ := exists_isOrder_extend φ (isOrder_neg_intDegree F) halg
  refine ⟨ord, ho, fun c hc => ?_, ?_⟩
  · have hc' : RatFunc.C (algebraMap k F c) ≠ 0 :=
      (_root_.map_ne_zero _).mpr ((_root_.map_ne_zero _).mpr hc)
    rw [IsScalarTower.algebraMap_apply k F K, ← hφC, hext _ hc', RatFunc.intDegree_C]
    simp
  · rw [← hφX, hext _ RatFunc.X_ne_zero, RatFunc.intDegree_X]
    simp

end QS.MomentField
