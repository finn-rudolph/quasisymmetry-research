module

public import Mathlib.RingTheory.PowerSeries.Order
public import Mathlib.Algebra.QuadraticAlgebra.Basic
import Mathlib.Tactic.Ring

/-! At a split quadratic boundary, multiply the two first nonvanishing series layers. -/

public section
namespace QS

open PowerSeries

theorem norm_split_quadratic {R : Type*} [CommRing R] {U : R} (r : QuadraticAlgebra R 0 U) :
    r.norm = r.re * (r.re + U*r.im) := by
  rw [QuadraticAlgebra.norm_def]
  ring

theorem coeff_product_at_bounds {R : Type*} [CommSemiring R] (f g : PowerSeries R) (m n : ℕ)
    (hf : ∀ i < m, coeff i f = 0) (hg : ∀ j < n, coeff j g = 0) :
    (∀ i < m+n, coeff i (f*g) = 0) ∧ coeff (m+n) (f*g) = coeff m f * coeff n g := by
  classical
  constructor
  · intro i hi
    rw [coeff_mul]
    apply Finset.sum_eq_zero
    rintro ⟨a,b⟩ hab
    have he := Finset.mem_antidiagonal.mp hab
    by_cases ha : a < m
    · rw [hf a ha, zero_mul]
    · rw [hg b (by omega), mul_zero]
  · rw [coeff_mul, Finset.sum_eq_single_of_mem (m,n) (Finset.mem_antidiagonal.mpr rfl)]
    rintro ⟨a,b⟩ hab hne
    have he := Finset.mem_antidiagonal.mp hab
    by_cases ha : a < m
    · rw [hf a ha, zero_mul]
    · rw [hg b (by by_contra! hb; exact hne (Prod.ext (by omega) (by omega))), mul_zero]

end QS
