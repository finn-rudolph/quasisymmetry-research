module

public import QS.Defs.TStarPrimes
import Mathlib.RingTheory.AlgebraicIndependent.TranscendenceBasis
import Mathlib.RingTheory.AlgebraicIndependent.Transcendental
import Mathlib.RingTheory.Algebraic.Basic
import Mathlib.RingTheory.Algebraic.Integral
import Mathlib.FieldTheory.IsAlgClosed.Basic
import Mathlib.Analysis.Complex.Polynomial.Basic

/-! Lemmas on the definitions of `QS/Defs/TStarPrimes.lean`: each says that a definition means
what `lean/statements/TCore.md` says it means. -/

public section

namespace QS.TStar

/-- If the seven components of `D` lie in an ideal, so does `D f` for every `f`: the chain rule
in the Laurent ring. -/
theorem D_mem_of_coord {k : Constants ℂ} {I : Ideal ChartRing}
    (h : ∀ i : Coord, D k (coord i) ∈ I) (f : ChartRing) : D k f ∈ I := by
  have hF : ∀ i, proj (field k i) ∈ I := fun i => by
    have h' := h i
    rwa [D, chartDerivation_coord] at h'
  obtain ⟨p, rfl⟩ := Ideal.Quotient.mkₐ_surjective ℂ relations f
  change D k (proj p) ∈ I
  rw [D, chartDerivation_proj]
  induction p using MvPolynomial.induction_on with
  | C r => simp [polyDerivation]
  | add p q hp hq =>
    rw [map_add, map_add]
    exact I.add_mem hp hq
  | mul_X p i hp =>
    rw [Derivation.leibniz, smul_eq_mul, smul_eq_mul, map_add, map_mul, map_mul]
    refine I.add_mem (I.mul_mem_left _ ?_) (I.mul_mem_left _ hp)
    cases i with
    | inl i => simpa [polyDerivation] using hF i
    | inr j =>
      have e : polyDerivation (field k) (MvPolynomial.X (Sum.inr j)) =
          -(xi j) ^ 2 * field k (position j) := by
        simp [polyDerivation, xi]
      rw [e, map_mul]
      exact I.mul_mem_left _ (hF _)

/-- "Moving" does not depend on the choice of the seven coordinates as test functions: an ideal
is moving exactly when `D` does not map the chart ring into it. -/
theorem moving_iff (k : Constants ℂ) (I : Ideal ChartRing) :
    Moving k I ↔ ∃ f : ChartRing, D k f ∉ I := by
  constructor
  · rintro ⟨i, hi⟩
    exact ⟨coord i, hi⟩
  · rintro ⟨f, hf⟩
    by_contra hne
    exact hf (D_mem_of_coord (fun i => by_contra fun hi => hne ⟨i, hi⟩) f)

/-- The ideal `J` of the four rows and all their iterated derivatives is `D`-stable. -/
theorem isDStable_J (k : Constants ℂ) : IsDStable k (J k) := by
  intro f hf
  induction hf using Submodule.span_induction with
  | mem g hg =>
    obtain ⟨⟨n, j⟩, rfl⟩ := hg
    have e : D k ((D k)^[n] (row k j)) = (D k)^[n + 1] (row k j) :=
      (Function.iterate_succ_apply' _ _ _).symm
    rw [e]
    exact Ideal.subset_span ⟨(n + 1, j), rfl⟩
  | zero => simp
  | add _ _ _ _ hp hq =>
    rw [map_add]
    exact (J k).add_mem hp hq
  | smul r p hp ih =>
    rw [smul_eq_mul, Derivation.leibniz, smul_eq_mul, smul_eq_mul]
    exact (J k).add_mem ((J k).mul_mem_left _ ih) ((J k).mul_mem_right _ hp)

/-- A `D`-stable ideal contains `J` exactly when it contains the four rows. -/
theorem J_le_iff_rows {k : Constants ℂ} {I : Ideal ChartRing} (hI : IsDStable k I) :
    J k ≤ I ↔ ∀ j : Fin 4, row k j ∈ I := by
  constructor
  · intro h j
    exact h (Ideal.subset_span ⟨(0, j), rfl⟩)
  · intro h
    apply Ideal.span_le.mpr
    rintro _ ⟨⟨n, j⟩, rfl⟩
    change (D k)^[n] (row k j) ∈ I
    induction n with
    | zero => exact h j
    | succ n ih =>
      rw [Function.iterate_succ_apply']
      exact hI _ ih

/-- For a prime ideal, the transcendence degree of the fraction field of the quotient is that of
the quotient ring itself: the largest number of elements of the quotient that are algebraically
independent over `ℂ`. -/
theorem trdegMod_eq_trdeg_quotient (I : Ideal ChartRing) [I.IsPrime] :
    trdegMod I = Algebra.trdeg ℂ (ChartRing ⧸ I) := by
  have alg : Algebra.IsAlgebraic (ChartRing ⧸ I) (FractionRing (ChartRing ⧸ I)) :=
    IsLocalization.isAlgebraic _ (nonZeroDivisors (ChartRing ⧸ I))
  have h := trdeg_add_eq ℂ (ChartRing ⧸ I) (A := FractionRing (ChartRing ⧸ I))
  rw [trdegMod, ← h, trdeg_eq_zero (R := ChartRing ⧸ I), add_zero]

/-- A prime of transcendence degree 0 is the ideal of a point: every element of the chart ring
is constant modulo it. -/
theorem constMod_of_trdegMod_eq_zero (I : Ideal ChartRing) [I.IsPrime] (h : trdegMod I = 0)
    (f : ChartRing) : ConstMod I f := by
  rw [trdegMod_eq_trdeg_quotient, trdeg_eq_zero_iff] at h
  have hint : Algebra.IsIntegral ℂ (ChartRing ⧸ I) := Algebra.IsAlgebraic.isIntegral
  obtain ⟨c, hc⟩ := (IsAlgClosed.algebraMap_bijective_of_isIntegral (k := ℂ)
    (K := ChartRing ⧸ I)).2 (Ideal.Quotient.mk I f)
  refine ⟨c, ?_⟩
  rw [← Ideal.Quotient.eq_zero_iff_mem, map_sub, sub_eq_zero]
  exact hc.symm

/-- If every coordinate is constant modulo a `D`-stable ideal, the ideal is not moving. -/
theorem not_moving_of_constMod {k : Constants ℂ} {I : Ideal ChartRing} (hI : IsDStable k I)
    (h : ∀ i : Coord, ConstMod I (coord i)) : ¬ Moving k I := by
  rintro ⟨i, hi⟩
  obtain ⟨c, hc⟩ := h i
  have h' := hI _ hc
  rw [map_sub, Derivation.map_algebraMap, sub_zero] at h'
  exact hi h'

end QS.TStar
