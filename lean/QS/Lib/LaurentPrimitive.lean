module

public import Mathlib.RingTheory.LaurentSeries

namespace QS

open HahnSeries LaurentSeries

/-- Differentiation drops a nonzero leading exponent by one in characteristic zero. -/
public theorem derivative_orderTop_of_ne_zero_exponent {K : Type*} [Field K] [CharZero K]
    (f : LaurentSeries K) {e : ℤ} (he : f.orderTop = e) (hn : e ≠ 0) :
    (derivative K f).orderTop = ((e - 1 : ℤ) : WithTop ℤ) := by
  apply orderTop_eq_of_le
  · change (derivative K f).coeff (e - 1) ≠ 0
    simpa [zsmul_eq_mul, sub_add_cancel] using
      mul_ne_zero (show (e : K) ≠ 0 by exact_mod_cast hn) (coeff_orderTop_ne he)
  · intro i hi
    by_contra! h
    have hz : f.coeff (i + 1) = 0 := coeff_eq_zero_of_lt_orderTop (he ▸
      WithTop.coe_lt_coe.mpr (show i + 1 < e by omega))
    exact hi (by simp [hz])

/-- A Laurent series of nonnegative finite order has a formal primitive with zero
constant coefficient and precisely one higher order. -/
public theorem exists_laurent_primitive {K : Type*} [Field K] [CharZero K]
    (f : LaurentSeries K) (e : ℤ) (he : f.orderTop = e) (hn : 0 ≤ e) :
    ∃ s : LaurentSeries K, derivative K s = f ∧ s.orderTop = ((e + 1 : ℤ) : WithTop ℤ) := by
  let a (i : ℤ) := f.coeff (i - 1) / (i : K)
  have below (i : ℤ) (hi : i < e + 1) : a i = 0 := by
    have h : f.coeff (i - 1) = 0 := coeff_eq_zero_of_lt_orderTop
      (he ▸ WithTop.coe_lt_coe.mpr (show i - 1 < e by omega))
    simp [a, h]
  let s := HahnSeries.ofSuppBddBelow a ⟨e+1, fun i hi => le_of_not_gt (fun h => hi (below i h))⟩
  have hc (i : ℤ) : s.coeff i = a i := rfl
  refine ⟨s, ?_, orderTop_eq_of_le ?_ (fun i hi => le_of_not_gt (fun h => hi (below i h)))⟩
  · ext i
    by_cases hz : i + 1 = 0
    · have hzero := below (i+1) (by omega)
      have hfi : f.coeff i = 0 := coeff_eq_zero_of_lt_orderTop (he ▸ WithTop.coe_lt_coe.mpr (by omega))
      simp [hc, hzero, hfi]
    · have nz : ((i + 1 : ℤ) : K) ≠ 0 := by exact_mod_cast hz
      simp only [LaurentSeries.derivative_apply, LaurentSeries.hasseDeriv_coeff, Nat.cast_one,
        Ring.choose_one_right, zsmul_eq_mul, hc, a, add_sub_cancel_right]
      exact mul_div_cancel₀ _ nz
  · change a (e + 1) ≠ 0
    simp only [a, add_sub_cancel_right]
    apply div_ne_zero (coeff_orderTop_ne he)
    exact_mod_cast (show e + 1 ≠ 0 by omega)

public theorem leadingCoeff_at_order {K : Type*} [Field K] (f : LaurentSeries K)
    {e : ℤ} (he : f.orderTop = e) : f.leadingCoeff = f.coeff e := by
  simp [HahnSeries.leadingCoeff, he]

public theorem leadingCoeff_derivative_of_ne_zero_exponent {K : Type*} [Field K] [CharZero K]
    (f : LaurentSeries K) {e : ℤ} (he : f.orderTop = e) (hn : e ≠ 0) :
    (derivative K f).leadingCoeff = (e : K) * f.leadingCoeff := by
  rw [leadingCoeff_at_order _ (derivative_orderTop_of_ne_zero_exponent f he hn), leadingCoeff_at_order _ he]
  simp [zsmul_eq_mul]

end QS
