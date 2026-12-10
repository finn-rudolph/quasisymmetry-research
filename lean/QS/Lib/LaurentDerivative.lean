module

public import Mathlib.RingTheory.LaurentSeries
public import Mathlib.RingTheory.Derivation.Basic
public import Mathlib.RingTheory.PowerSeries.Derivative
import Mathlib.Tactic.Ring

/-! Product rule for the Laurent derivative used by the two formal-germ witnesses. -/

public section

namespace QS

open HahnSeries LaurentSeries

variable {K : Type*} [Field K]

private theorem derivative_coeff (f : LaurentSeries K) (i : ℤ) :
    (derivative K f).coeff i = ((i + 1 : ℤ) : K) * f.coeff (i + 1) := by
  simp [zsmul_eq_mul]

private theorem derivative_shift (m : ℤ) (f : LaurentSeries K) :
    derivative K (single m 1 * f) =
      single (m - 1) (m : K) * f + single m 1 * derivative K f := by
  ext i
  simp only [derivative_coeff, coeff_add, coeff_single_mul, one_mul]
  rw [show i - (m - 1) = i + 1 - m by omega, show i - m + 1 = i + 1 - m by omega]
  push_cast
  ring

theorem laurentDerivative_ofPowerSeries (f : PowerSeries K) :
    derivative K (f : LaurentSeries K) = (PowerSeries.derivative f : PowerSeries K) := by
  ext i
  rw [derivative_coeff]
  cases i with
  | ofNat n =>
    change ((↑(n+1) : ℤ) : K) * (f : LaurentSeries K).coeff (↑(n+1)) = _
    rw [Int.ofNat_eq_natCast, LaurentSeries.coeff_coe_powerSeries, LaurentSeries.coeff_coe_powerSeries, PowerSeries.coeff_derivative]
    push_cast
    ring
  | negSucc n =>
    cases n with
    | zero => simp [PowerSeries.coeff_coe]
    | succ n => simp [PowerSeries.coeff_coe, show Int.negSucc (n+1) + 1 < 0 by omega]

/-- The product rule holds on arbitrary Laurent series. Splitting off a monomial reduces
it to the power-series product rule. -/
theorem laurentDerivative_mul (f g : LaurentSeries K) :
    derivative K (f * g) = f * derivative K g + g * derivative K f := by
  have prod (u v : PowerSeries K) :
      derivative K ((u : LaurentSeries K) * (v : LaurentSeries K)) =
        (u : LaurentSeries K) * derivative K (v : LaurentSeries K) +
        (v : LaurentSeries K) * derivative K (u : LaurentSeries K) := by
    rw [← PowerSeries.coe_mul, laurentDerivative_ofPowerSeries, Derivation.leibniz,
      smul_eq_mul, smul_eq_mul, PowerSeries.coe_add, PowerSeries.coe_mul,
      PowerSeries.coe_mul, laurentDerivative_ofPowerSeries, laurentDerivative_ofPowerSeries]
  obtain ⟨m, u, rfl⟩ : ∃ (m : ℤ) (u : PowerSeries K), f = single m 1 * (u : LaurentSeries K) :=
    ⟨_, _, f.single_order_mul_powerSeriesPart.symm⟩
  obtain ⟨n, v, rfl⟩ : ∃ (n : ℤ) (v : PowerSeries K), g = single n 1 * (v : LaurentSeries K) :=
    ⟨_, _, g.single_order_mul_powerSeriesPart.symm⟩
  rw [show (single m 1 * (u : LaurentSeries K)) * (single n 1 * (v : LaurentSeries K)) =
      single m 1 * (single n 1 * ((u : LaurentSeries K) * (v : LaurentSeries K))) by ac_rfl,
    derivative_shift, derivative_shift, prod, derivative_shift, derivative_shift]
  ring

/-- Termwise differentiation as a derivation of the Laurent field over its coefficients. -/
@[expose] noncomputable def laurentDerivation (K : Type*) [Field K] :
    Derivation K (LaurentSeries K) (LaurentSeries K) where
  toFun := fun f : LaurentSeries K => LaurentSeries.derivative K f
  map_add' := fun f g => map_add _ f g
  map_smul' a f := by
    rw [Algebra.smul_def, laurentDerivative_mul, HahnSeries.algebraMap_apply' ℤ, PowerSeries.algebraMap_apply, ofPowerSeries_C, C_apply]
    simp [RingHom.id_apply, single_zero_mul_eq_smul]
  map_one_eq_zero' := by
    change derivative K (single 0 1 : LaurentSeries K) = 0
    rw [derivative_apply, hasseDeriv_single]
    simp
  leibniz' := fun f g => laurentDerivative_mul f g

theorem laurentDerivation_apply (f : LaurentSeries K) :
    laurentDerivation K f = LaurentSeries.derivative K f := rfl

end QS
