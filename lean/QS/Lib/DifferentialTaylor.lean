module

public import Mathlib.RingTheory.PowerSeries.Derivative


/-! Taylor expansion for a derivation followed by a map to a characteristic-zero field. -/

public section

namespace QS

open PowerSeries

variable {A K : Type*} [CommRing A] [Field K] [CharZero K]
variable (d : Derivation ℤ A A) (r : A →+* K)

private noncomputable def taylorCoeff : ℕ → A → K
  | 0, a => r a
  | n + 1, a => taylorCoeff n (d a) / (n + 1 : K)

private noncomputable def taylorSeries (a : A) : PowerSeries K :=
  PowerSeries.mk (fun n => taylorCoeff d r n a)

omit [CharZero K] in
private theorem taylor_coeff_zero (a : A) :
    constantCoeff (taylorSeries d r a) = r a := by
  rw [← coeff_zero_eq_constantCoeff_apply, taylorSeries, coeff_mk, taylorCoeff]

private theorem taylor_derivative (a : A) :
    derivative (taylorSeries d r a) = taylorSeries d r (d a) := by
  ext n
  simp only [coeff_derivative, taylorSeries, coeff_mk, taylorCoeff]
  exact div_mul_cancel₀ _ (Nat.cast_add_one_ne_zero n)

omit [CharZero K] in
private theorem taylor_add (a b : A) :
    taylorSeries d r (a + b) = taylorSeries d r a + taylorSeries d r b := by
  ext n
  simp only [map_add, taylorSeries, coeff_mk]
  induction n generalizing a b with
  | zero => exact map_add r a b
  | succ n ih => simp only [taylorCoeff, map_add, ih, add_div]

private theorem taylor_mul (a b : A) :
    taylorSeries d r (a * b) = taylorSeries d r a * taylorSeries d r b := by
  ext n
  induction n generalizing a b with
  | zero =>
    simp only [coeff_zero_eq_constantCoeff, map_mul, taylor_coeff_zero]
  | succ n ih =>
    apply mul_right_cancel₀ (Nat.cast_add_one_ne_zero (R := K) n)
    rw [← coeff_derivative, ← coeff_derivative, taylor_derivative, Derivation.leibniz,
      smul_eq_mul, smul_eq_mul, taylor_add, map_add, ih, ih, Derivation.leibniz,
      smul_eq_mul, smul_eq_mul, map_add, taylor_derivative, taylor_derivative]

omit [CharZero K] in
private theorem taylor_zero : taylorSeries d r 0 = 0 := by
  have h := taylor_add d r 0 0
  simpa using h

/-- Specializing coefficients of the Taylor expansion gives a differential ring homomorphism
whose constant coefficient is the prescribed specialization. -/
theorem exists_differentialTaylor :
    ∃ T : A →+* PowerSeries K, (∀ a, constantCoeff (T a) = r a) ∧
      ∀ a, derivative (T a) = T (d a) := by
  refine ⟨{ toFun := taylorSeries d r, map_zero' := taylor_zero d r,
            map_one' := ?_, map_add' := taylor_add d r, map_mul' := taylor_mul d r },
          taylor_coeff_zero d r, taylor_derivative d r⟩
  apply derivative.ext
  · simp [taylor_derivative, taylor_zero]
  · simp [taylor_coeff_zero]

end QS
