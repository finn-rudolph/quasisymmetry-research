module

public import Mathlib.RingTheory.LaurentSeries
public import Mathlib.RingTheory.PowerSeries.Derivative
import Mathlib.Tactic.Ring

/-! Coefficients, differentiation and finite approximation in a Laurent parameter. -/

public section

namespace LaurentSeries

open HahnSeries

variable {k : Type*} [Field k]

theorem coeff_ofPowerSeries_of_neg (P : PowerSeries k) {j : ℤ} (hj : j < 0) :
    (ofPowerSeries ℤ k P).coeff j = 0 := by
  rw [ofPowerSeries_apply, embDomain_of_notMem_range]
  rintro ⟨n,hn⟩
  change (n : ℤ) = j at hn
  omega

theorem orderTop_ofPowerSeries_of_unit (P : PowerSeries k) (hu : PowerSeries.coeff 0 P ≠ 0) :
    (ofPowerSeries ℤ k P).orderTop = 0 := by
  apply le_antisymm
  · exact orderTop_le_of_coeff_ne_zero (x := ofPowerSeries ℤ k P) (g := ((0 : ℕ) : ℤ))
      (by rwa [ofPowerSeries_apply_coeff])
  · exact le_orderTop_iff_forall.mpr fun j hj => coeff_ofPowerSeries_of_neg _ (WithTop.coe_lt_coe.mp hj)

theorem derivative_coeff (x : LaurentSeries k) (j : ℤ) :
    (derivative k x).coeff j = ((j+1 : ℤ) : k) * x.coeff (j+1) := by
  simp [derivative, zsmul_eq_mul]

theorem derivative_ofPowerSeries (P : PowerSeries k) :
    derivative k (ofPowerSeries ℤ k P) = ofPowerSeries ℤ k (PowerSeries.derivative P) := by
  ext j
  rw [derivative_coeff]
  match j with
  | .ofNat n =>
    change (((n : ℤ)+1 : ℤ) : k) * (ofPowerSeries ℤ k P).coeff (n+1 : ℤ) = _
    rw [← Nat.cast_add_one, ofPowerSeries_apply_coeff]
    change _ = (ofPowerSeries ℤ k (PowerSeries.derivative P)).coeff (n : ℤ)
    rw [ofPowerSeries_apply_coeff, PowerSeries.coeff_derivative]
    push_cast
    ring
  | .negSucc n =>
    rw [coeff_ofPowerSeries_of_neg (PowerSeries.derivative P) (Int.negSucc_lt_zero _)]
    cases n with
    | zero => simp
    | succ n => rw [coeff_ofPowerSeries_of_neg _ (by omega),mul_zero]

theorem derivative_single_mul (n : ℤ) (g : LaurentSeries k) :
    derivative k (single n 1 * g) =
      (n : LaurentSeries k) * single (n-1) 1 * g + single n 1 * derivative k g := by
  have hc : (n : LaurentSeries k) = C (n : k) := (map_intCast (C : k →+* LaurentSeries k) n).symm
  ext j
  rw [derivative_coeff, coeff_single_mul, hc, C_apply, single_mul_single, zero_add,
    coeff_add, coeff_single_mul, coeff_single_mul, derivative_coeff]
  rw [show j - (n-1) = j+1-n by omega, show j-n+1 = j+1-n by omega]
  push_cast
  ring

/-- Containing the coefficient field and the parameter puts all finite Laurent truncations
in the image. -/
theorem dense_of_parameter {F : Type*} [Field F] [Algebra k F] (φ : F →+* LaurentSeries k)
    (hc : ∀ c : k, φ (algebraMap k F c) = C c) {p : F} (hp : φ p = single 1 1)
    (g : LaurentSeries k) (n : ℤ) : ∃ x : F, (n : WithTop ℤ) ≤ (g - φ x).orderTop := by
  classical
  let S := Finset.Ico g.order n
  use ∑ j ∈ S, algebraMap k F (g.coeff j) * p^j
  have H (j : ℤ) : φ (algebraMap k F (g.coeff j) * p^j) = single j (g.coeff j) := by
    rw [map_mul, hc, map_zpow₀, hp, ← RatFunc.single_zpow, C_apply, single_mul_single, zero_add, mul_one]
  rw [map_sum]
  simp_rw [H]
  apply le_orderTop_iff_forall.mpr
  intro j hj
  rw [coeff_sub,coeff_sum,sub_eq_zero]
  by_cases hm : j ∈ S
  · rw [Finset.sum_eq_single j]
    · simp
    · intro i _ hi
      simp [Ne.symm hi]
    · exact fun hn => (hn hm).elim
  · have hlt : j < g.order := by
      have hn := WithTop.coe_lt_coe.mp hj
      by_contra! hle
      exact hm (Finset.mem_Ico.mpr ⟨hle,hn⟩)
    rw [coeff_eq_zero_of_lt_order hlt]
    symm
    exact Finset.sum_eq_zero fun i hi => by
      have hji : j ≠ i := fun he => hm (he.symm ▸ hi)
      simp [hji]

end LaurentSeries
