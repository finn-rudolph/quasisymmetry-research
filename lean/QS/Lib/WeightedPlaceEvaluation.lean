module

public import QS.Lib.DiscretePlace
public import Mathlib.RingTheory.MvPolynomial.WeightedHomogeneous

/-! Weighted evaluation over a discrete valuation ring. The weights can have either sign. -/

public section

namespace QS.TStar
open MvPolynomial

variable {F : Type} [Field F] {ν : AddValuation F (WithTop ℤ)} {z : F}
variable {ι R : Type*} [CommRing R]

theorem weight_le_of_components_zero (w : ι → ℤ) (P : MvPolynomial ι R) (N : ℤ)
    (h : ∀ m, N < m → weightedHomogeneousComponent w m P = 0)
    {d : ι →₀ ℕ} (hd : d ∈ P.support) : Finsupp.weight w d ≤ N := by
  classical
  by_contra! H
  have e := congrArg (fun p : MvPolynomial ι R => p.coeff d) (h _ H)
  simp [coeff_weightedHomogeneousComponent, mem_support_iff.mp hd] at e

theorem weighted_monomial_scale (hz : z ≠ 0) (c : R →+* F) (x : ι → F) (w : ι → ℤ)
    (m : ι →₀ ℕ) (a : R) (N : ℤ) :
    z ^ N * eval₂ c x (monomial m a) =
      z ^ (N - Finsupp.weight w m) * eval₂ c (fun i => z ^ w i * x i) (monomial m a) := by
  classical
  have scale (S : Finset ι) : (∏ i ∈ S, (z ^ w i) ^ m i) = z ^ (∑ i ∈ S, m i • w i) := by
    induction S using Finset.induction_on with
    | empty => simp
    | insert i S hi ih =>
      rw [Finset.prod_insert hi, Finset.sum_insert hi, ih, zpow_add₀ hz]
      congr 1
      rw [← zpow_natCast, ← zpow_mul, nsmul_eq_mul, mul_comm]
  simp only [eval₂_monomial, Finsupp.prod, mul_pow, Finset.prod_mul_distrib, scale]
  rw [show (∑ i ∈ m.support, m i • w i) = Finsupp.weight w m from rfl]
  calc _ = (z ^ (N - Finsupp.weight w m) * z ^ (Finsupp.weight w m)) *
        (c a * ∏ i ∈ m.support, x i ^ m i) := by rw [← zpow_add₀ hz, sub_add_cancel]
       _ = _ := by ring

/-- The normalized value has a representative in the valuation ring obtained by homogenizing
each monomial with a nonnegative power of the uniformizer. Its residue is the top component. -/
theorem weighted_evaluation_residue (hz : ν z = 1) (c : R →+* valRing ν)
    (x : ι → F) (w : ι → ℤ) (l : ι → valRing ν) (hl : ∀ i, (l i : F) = z ^ w i * x i)
    (P : MvPolynomial ι R) (N : ℤ) (hN : ∀ m, N < m → weightedHomogeneousComponent w m P = 0) :
    ∃ g : valRing ν,
      (g : F) = z ^ N * eval₂ ((valRing ν).subtype.comp c) x P ∧
      resMap ν g = eval₂ ((resMap ν).comp c) (fun i => resMap ν (l i))
        (weightedHomogeneousComponent w N P) := by
  classical
  let Z : valRing ν := ⟨z, (mem_valRing _ _).mpr (by simp [hz])⟩
  let term (m : ι →₀ ℕ) := eval₂ c l (monomial m (P.coeff m))
  let gap (m : ι →₀ ℕ) := (N - Finsupp.weight w m).toNat
  refine ⟨∑ m ∈ P.support, Z ^ gap m * term m, ?_, ?_⟩
  · change (valRing ν).subtype _ = _
    conv_rhs => rw [P.as_sum, eval₂_sum, Finset.mul_sum]
    rw [map_sum]
    apply Finset.sum_congr rfl
    intro m hm
    have hn : 0 ≤ N - Finsupp.weight w m := sub_nonneg.mpr (weight_le_of_components_zero _ _ _ hN hm)
    rw [weighted_monomial_scale (uniformizer_ne_zero hz), map_mul, map_pow]
    have hc : (valRing ν).subtype (term m) =
        eval₂ ((valRing ν).subtype.comp c) (fun i => z ^ w i * x i) (monomial m (P.coeff m)) := by
      simp only [term, hom_eval₂, ValuationSubring.subtype_apply, hl]
    rw [hc, ← zpow_natCast, show (gap m : ℤ) = _ from Int.toNat_of_nonneg hn]
    rfl
  · rw [map_sum, weightedHomogeneousComponent_apply, eval₂_sum, Finset.sum_filter]
    apply Finset.sum_congr rfl
    intro m hm
    have hZ : resMap ν Z = 0 := (resMap_eq_zero_iff _).mpr (by change 0 < ν z; simp [hz])
    by_cases he : Finsupp.weight w m = N
    · simp only [he, gap, sub_self, Int.toNat_zero, pow_zero, one_mul, ite_true, term,
        hom_eval₂]
    · have hlower := lt_of_le_of_ne (weight_le_of_components_zero _ _ _ hN hm) he
      have hg : gap m ≠ 0 := by dsimp [gap]; omega
      simp [map_mul, map_pow, hZ, he, hg]

/-- Integral coefficient inclusion for a subring on whose nonzero elements the valuation is zero. -/
@[expose] noncomputable def integralCoefficients (C : Subring F)
    (hc : ∀ a ∈ C, a ≠ 0 → ν a = 0) : C →+* valRing ν :=
  C.subtype.codRestrict (valRing ν).toSubring fun a => (mem_valRing _ _).mpr <| by
    by_cases ha : (a : F) = 0
    · simp [ha]
    · exact (hc a a.2 ha).ge

end QS.TStar
