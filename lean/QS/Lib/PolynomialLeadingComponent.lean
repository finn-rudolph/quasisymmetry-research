module

public import Mathlib.RingTheory.MvPolynomial.WeightedHomogeneous
public import Mathlib.Algebra.MvPolynomial.Derivation
import Mathlib.Tactic.Linarith

/-! Taking the nominal top commutes with filtered multiplication and with differentiating
by the degree-raising part of a polynomial vector field. Degrees may be negative. -/

public section
namespace QS

open MvPolynomial Finsupp

variable {σ R : Type*} [CommRing R]

theorem component_monomial_weight (w : σ → ℤ) (n : ℤ) (m : σ →₀ ℕ) (c : R) :
    weightedHomogeneousComponent w n (monomial m c) =
      if n = weight w m then monomial m c else 0 :=
  weightedHomogeneousComponent_of_mem (isWeightedHomogeneous_monomial w m c rfl)

theorem component_mul_at_bound (w : σ → ℤ) (p q : MvPolynomial σ R) (n k : ℤ)
    (hp : ∀ m ∈ p.support, weight w m ≤ n) (hq : ∀ m ∈ q.support, weight w m ≤ k) :
    weightedHomogeneousComponent w (n+k) (p*q) =
      weightedHomogeneousComponent w n p * weightedHomogeneousComponent w k q := by
  classical
  ext m
  rw [coeff_weightedHomogeneousComponent, coeff_mul, coeff_mul]
  rw [← Finset.sum_const_zero (s := Finset.antidiagonal m) (M := R), ← Finset.sum_ite_irrel]
  apply Finset.sum_congr rfl
  rintro ⟨a,b⟩ hab
  have he := Finset.mem_antidiagonal.mp hab
  subst m
  simp only [coeff_weightedHomogeneousComponent, map_add]
  by_cases ha : p.coeff a = 0
  · simp [ha]
  by_cases hb : q.coeff b = 0
  · simp [hb]
  have h₁ := hp a (MvPolynomial.mem_support_iff.mpr ha)
  have h₂ := hq b (MvPolynomial.mem_support_iff.mpr hb)
  by_cases h : weight w a + weight w b = n+k
  · rw [if_pos h, if_pos (show weight w a = n by omega), if_pos (show weight w b = k by omega)]
  · rw [if_neg h]
    by_cases h' : weight w a = n
    · rw [if_neg (show weight w b ≠ k by omega), mul_zero]
    · rw [if_neg h', zero_mul]

theorem component_mkDerivation_at_bound (w : σ → ℤ) (F : σ → MvPolynomial σ R) (k : ℤ)
    (hF : ∀ i m, m ∈ (F i).support → weight w m ≤ w i + k)
    (n : ℤ) (p : MvPolynomial σ R) (hp : ∀ m ∈ p.support, weight w m ≤ n) :
    weightedHomogeneousComponent w (n+k) (mkDerivation R F p) =
      mkDerivation R (fun i => weightedHomogeneousComponent w (w i+k) (F i))
        (weightedHomogeneousComponent w n p) := by
  classical
  rw [p.as_sum]
  simp only [map_sum]
  apply Finset.sum_congr rfl
  intro m hm
  have hmn := hp m hm
  rw [component_monomial_weight]
  rw [mkDerivation_monomial, ← C_mul', weightedHomogeneousComponent_C_mul]
  simp only [Finsupp.sum, map_sum]
  split_ifs with he
  · rw [mkDerivation_monomial, ← C_mul', Finsupp.sum]
    congr 1
    apply Finset.sum_congr rfl
    intro i hi
    have hsub := weight_sub_single_add (w := w) (Finsupp.mem_support_iff.mp hi)
    rw [smul_eq_mul, smul_eq_mul, show n+k = weight w (m - single i 1) + (w i+k) by omega,
      component_mul_at_bound w _ _ _ _ _ (hF i), component_monomial_weight, if_pos rfl]
    intro a ha
    obtain rfl := Finset.mem_singleton.mp (support_monomial_subset ha)
    exact le_rfl
  · rw [map_zero]
    apply mul_eq_zero_of_right
    apply Finset.sum_eq_zero
    intro i hi
    rw [smul_eq_mul]
    apply weightedHomogeneousComponent_eq_zero'
    intro a ha
    obtain ⟨b, hb, c, hc, rfl⟩ := Finset.mem_add.mp (support_mul _ _ ha)
    obtain rfl := Finset.mem_singleton.mp (support_monomial_subset hb)
    have hsub := weight_sub_single_add (w := w) (Finsupp.mem_support_iff.mp hi)
    have hc' := hF i c hc
    rw [map_add]
    omega

/-- A weight-preserving substitution commutes with taking each component. -/
theorem component_aeval_homogeneous {τ : Type*} (w : σ → ℤ) (w' : τ → ℤ)
    (v : τ → MvPolynomial σ R) (hv : ∀ j, (v j).IsWeightedHomogeneous w (w' j))
    (n : ℤ) (p : MvPolynomial τ R) :
    weightedHomogeneousComponent w n (aeval v p) =
      aeval v (weightedHomogeneousComponent w' n p) := by
  classical
  rw [p.as_sum]
  simp only [map_sum]
  apply Finset.sum_congr rfl
  intro m hm
  rw [component_monomial_weight, aeval_monomial, MvPolynomial.algebraMap_eq]
  have he : (C (p.coeff m) * m.prod (fun j a => v j ^ a)).IsWeightedHomogeneous w (weight w' m) :=
    (IsWeightedHomogeneous.prod m.support (fun j => v j ^ m j) (fun j => m j • w' j)
      (fun j _ => (hv j).pow _)).C_mul _
  rw [weightedHomogeneousComponent_of_mem he]
  split_ifs
  · rw [aeval_monomial, MvPolynomial.algebraMap_eq]
  · exact (map_zero _).symm

end QS
