module

public import Mathlib.RingTheory.PowerSeries.Derivative
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Taylor series of a derivation on a field of characteristic zero. -/

public section
namespace Derivation

variable {B F : Type*} [CommRing B] [Field F] [CharZero F] [Algebra B F]

/-- The coefficient in degree n is the n-th derivative divided by n factorial. -/
noncomputable def taylorSeries (D : Derivation B F F) (f : F) : PowerSeries F :=
  PowerSeries.mk fun n => (⇑D)^[n] f / n.factorial

omit [CharZero F] in
@[simp] theorem coeff_taylorSeries (D : Derivation B F F) (f : F) (n : ℕ) :
    PowerSeries.coeff n (taylorSeries D f) = (⇑D)^[n] f / n.factorial := PowerSeries.coeff_mk _ _

theorem derivative_taylorSeries (D : Derivation B F F) (f : F) :
    PowerSeries.derivative (taylorSeries D f) = taylorSeries D (D f) := by
  ext n
  rw [PowerSeries.coeff_derivative, coeff_taylorSeries, coeff_taylorSeries,
    Function.iterate_succ_apply, Nat.factorial_succ, Nat.cast_mul, Nat.cast_add_one]
  field_simp

omit [CharZero F] in
@[simp] theorem taylorSeries_add (D : Derivation B F F) (f g : F) :
    taylorSeries D (f + g) = taylorSeries D f + taylorSeries D g := by
  ext n
  simp only [map_add, coeff_taylorSeries, ← add_div]
  congr 1
  induction n with
  | zero => rfl
  | succ n ih => simp only [Function.iterate_succ_apply', ih, map_add]

/-- Multiplicativity follows from Leibniz by comparing successive coefficients of the derivative. -/
theorem taylorSeries_mul (D : Derivation B F F) (f g : F) :
    taylorSeries D (f * g) = taylorSeries D f * taylorSeries D g := by
  ext n
  induction n generalizing f g with
  | zero => simp [PowerSeries.coeff_zero_eq_constantCoeff, taylorSeries, PowerSeries.constantCoeff_mk]
  | succ n ih =>
    have H : PowerSeries.coeff n (PowerSeries.derivative (taylorSeries D (f * g))) =
        PowerSeries.coeff n (PowerSeries.derivative (taylorSeries D f * taylorSeries D g)) := by
      rw [Derivation.leibniz, smul_eq_mul, smul_eq_mul, derivative_taylorSeries,
        D.leibniz, smul_eq_mul, smul_eq_mul, taylorSeries_add, map_add, map_add,
        derivative_taylorSeries, derivative_taylorSeries, ih, ih]
    rw [PowerSeries.coeff_derivative, PowerSeries.coeff_derivative] at H
    exact mul_right_cancel₀ (by exact_mod_cast Nat.succ_ne_zero n) H

@[expose] noncomputable def taylorRingHom (D : Derivation B F F) : F →+* PowerSeries F where
  toFun := taylorSeries D
  map_add' := taylorSeries_add D
  map_mul' := taylorSeries_mul D
  map_zero' := by
    ext n
    simp [Function.iterate_fixed (map_zero D)]
  map_one' := by
    ext n
    cases n with
    | zero => simp
    | succ n =>
      simp only [coeff_taylorSeries, Function.iterate_succ_apply, D.map_one_eq_zero,
        PowerSeries.coeff_one, Nat.succ_ne_zero, ite_false]
      have h : (⇑D)^[n] 0 = 0 := Function.iterate_fixed (map_zero D) n
      simp [h]

@[simp] theorem taylorRingHom_apply (D : Derivation B F F) (x : F) :
    D.taylorRingHom x = D.taylorSeries x := rfl

end Derivation
