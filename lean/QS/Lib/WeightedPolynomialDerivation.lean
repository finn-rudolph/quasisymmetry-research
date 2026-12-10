module

public import Mathlib.RingTheory.MvPolynomial.WeightedHomogeneous
public import Mathlib.Algebra.MvPolynomial.Derivation

/-! Taking the top part of a polynomial derivation with integer weights. -/

public section

namespace MvPolynomial

variable {R ι : Type*} [CommRing R]

private theorem component_monomial (w : ι → ℤ) (n : ℤ) (d : ι →₀ ℕ) (a : R) :
    weightedHomogeneousComponent w n (monomial d a) =
      if n = Finsupp.weight w d then monomial d a else 0 :=
  weightedHomogeneousComponent_of_mem (isWeightedHomogeneous_monomial w d a rfl)

theorem weightedComponent_monomial_mul (w : ι → ℤ) (n : ℤ) (d : ι →₀ ℕ) (a : R)
    (P : MvPolynomial ι R) :
    weightedHomogeneousComponent w n (monomial d a * P) =
      monomial d a * weightedHomogeneousComponent w (n - Finsupp.weight w d) P := by
  induction P using induction_on' with
  | monomial m b =>
    rw [monomial_mul_monomial, component_monomial, component_monomial, map_add]
    split_ifs <;> simp_all [monomial_mul_monomial]
    omega
  | add p q hp hq => rw [mul_add, map_add, hp, hq, map_add, mul_add]

private theorem component_deriv_monomial (w : ι → ℤ) (n : ℤ) (v : ι → MvPolynomial ι R)
    (m : ι →₀ ℕ) (a : R) :
    weightedHomogeneousComponent w n (mkDerivation R v (monomial m a)) =
    mkDerivation R (fun i => weightedHomogeneousComponent w (n - Finsupp.weight w m + w i) (v i))
      (monomial m a) := by
  classical
  simp only [mkDerivation_monomial, Finsupp.sum, map_smul, map_sum, smul_eq_mul]
  congr 1
  apply Finset.sum_congr rfl
  intro i hi
  rw [weightedComponent_monomial_mul]
  congr 3
  have := Finsupp.weight_sub_single_add (w := w) (Finsupp.mem_support_iff.mp hi)
  omega

/-- At every weight at or above the nominal top, the component of the full derivative is
the derivative of the top component using the corresponding components of the vector field. -/
theorem weightedComponent_deriv_of_bound (w : ι → ℤ) (v : ι → MvPolynomial ι R) (σ : ℤ)
    (hv : ∀ i m, w i + σ < m → weightedHomogeneousComponent w m (v i) = 0)
    (P : MvPolynomial ι R) (N : ℤ) (hN : ∀ m ∈ P.support, Finsupp.weight w m ≤ N)
    (n : ℤ) (hn : N + σ ≤ n) :
    weightedHomogeneousComponent w n (mkDerivation R v P) =
      mkDerivation R (fun i => weightedHomogeneousComponent w (n-N+w i) (v i))
        (weightedHomogeneousComponent w N P) := by
  classical
  conv_lhs => rw [P.as_sum]
  conv_rhs => rw [P.as_sum]
  simp only [map_sum]
  apply Finset.sum_congr rfl
  intro m hm
  rw [component_deriv_monomial, component_monomial]
  split_ifs with he
  · rw [he]
  · have hlt := lt_of_le_of_ne (hN m hm) (Ne.symm he)
    have H (i : ι) : weightedHomogeneousComponent w (n - Finsupp.weight w m + w i) (v i) = 0 :=
      hv i _ (by omega)
    simp [H, mkDerivation_monomial]

theorem deriv_weight_bound (w : ι → ℤ) (v : ι → MvPolynomial ι R) (σ : ℤ)
    (hv : ∀ i m, w i + σ < m → weightedHomogeneousComponent w m (v i) = 0)
    (P : MvPolynomial ι R) (N : ℤ) (hN : ∀ m ∈ P.support, Finsupp.weight w m ≤ N)
    (n : ℤ) (hn : N + σ < n) : weightedHomogeneousComponent w n (mkDerivation R v P) = 0 := by
  rw [weightedComponent_deriv_of_bound w v σ hv P N hN n hn.le]
  have H (i : ι) : weightedHomogeneousComponent w (n-N+w i) (v i) = 0 := hv i _ (by omega)
  have hzero : mkDerivation R (fun _ : ι => (0 : MvPolynomial ι R)) = 0 := by ext; simp
  simp [H, hzero]

end MvPolynomial
