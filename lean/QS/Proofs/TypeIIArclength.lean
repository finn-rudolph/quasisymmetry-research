module

public import QS.Defs.IsGerm
public import QS.Lib.LaurentPrimitive
import QS.Proofs.Places
import Mathlib.Algebra.CharP.Algebra

namespace QS.TStar

open HahnSeries LaurentSeries

/-- The first arclength step for a type-(ii) germ. The primitive has positive finite
order n, the speed has order 1-n, and the given vector field sends the primitive to 1. -/
public theorem typeII_arclength (k : Constants ℂ) {K : Type*} [Field K] [Algebra ℂ K]
    (ψ : ChartRing →ₐ[ℂ] LaurentSeries K) (V : LaurentSeries K) (hg : IsGerm k ψ V)
    (hl : (ψ (ell k)).orderTop < 0) (ht : 2 • (ψ (ell k)).orderTop + (ψ (coord .t)).orderTop = 0) :
    ∃ (n : ℤ) (s : LaurentSeries K), 0 < n ∧ (ψ (ell k)).orderTop = ((-n : ℤ) : WithTop ℤ) ∧
      (ψ (coord .t)).orderTop = ((2*n : ℤ) : WithTop ℤ) ∧
      V.orderTop = ((1-n : ℤ) : WithTop ℤ) ∧ s.orderTop = (n : WithTop ℤ) ∧ V * derivative K s = 1 := by
  let : CharZero K := charZero_of_injective_algebraMap (algebraMap ℂ _).injective
  let t := ψ (coord .t)
  let l := ψ (ell k)
  have tn : t ≠ 0 := by
    have h := congrArg ψ coord_t_mul_curv
    rw [map_mul, map_one] at h
    exact left_ne_zero_of_mul (h ▸ one_ne_zero)
  have ln : l ≠ 0 := orderTop_ne_top.mp (ne_top_of_lt hl)
  have vt := (order_eq_orderTop_of_ne_zero tn).symm
  have vl := (order_eq_orderTop_of_ne_zero ln).symm
  have vv := (order_eq_orderTop_of_ne_zero hg.2.2.1).symm
  change l.orderTop < 0 at hl
  change 2 • l.orderTop + t.orderTop = 0 at ht
  rw [vl] at hl
  rw [vl, vt, two_nsmul, ← WithTop.coe_add, ← WithTop.coe_add] at ht
  have hlz : l.order < 0 := WithTop.coe_lt_zero.mp hl
  have htz : l.order + l.order + t.order = 0 := WithTop.coe_eq_zero.mp ht
  have dt := derivative_orderTop_of_ne_zero_exponent t vt (by omega)
  have hfield : -(t * l) = V * derivative K t := by
    rw [← hg.2.1]
    change -(ψ (coord .t) * ψ (ell k)) = ψ (D k (coord .t))
    rw [← map_mul, ← map_neg]
    apply congrArg ψ
    rw [ell]
    linear_combination (D k (coord .t)) * coord_t_mul_curv
  have hv := congrArg HahnSeries.orderTop hfield
  simp only [orderTop_neg, orderTop_mul, vt, vl, vv, dt, ← WithTop.coe_add, WithTop.coe_inj] at hv
  have vi := (order_eq_orderTop_of_ne_zero (inv_ne_zero hg.2.2.1)).symm
  have hiv := congrArg HahnSeries.orderTop (mul_inv_cancel₀ hg.2.2.1)
  rw [orderTop_mul, vv, vi, ← WithTop.coe_add, orderTop_one] at hiv
  have his : V.order + V⁻¹.order = 0 := WithTop.coe_eq_zero.mp hiv
  obtain ⟨s, ds, os⟩ := exists_laurent_primitive V⁻¹ _ vi (by omega)
  refine ⟨-l.order, s, by omega, by simpa using vl, ?_, ?_, ?_, ?_⟩
  · rw [vt]; congr 1; omega
  · rw [vv]; congr 1; omega
  · rw [os]; congr 1; omega
  · rw [ds, mul_inv_cancel₀ hg.2.2.1]

/-- The residue of the scaled logarithmic derivative is −2, and the curvature
parameter has leading coefficient −1/4 in arclength units. -/
public theorem typeII_initial_balance (k : Constants ℂ) {K : Type*} [Field K] [Algebra ℂ K]
    (ψ : ChartRing →ₐ[ℂ] LaurentSeries K) (V : LaurentSeries K) (hg : IsGerm k ψ V)
    (n : ℤ) (hn : 0 < n) (s : LaurentSeries K) (hs : s.orderTop = (n : WithTop ℤ))
    (hd : V * derivative K s = 1)
    (ht : (ψ (coord .t)).orderTop = ((2*n : ℤ) : WithTop ℤ))
    (hl : (ψ (ell k)).orderTop = ((-n : ℤ) : WithTop ℤ))
    (hunit : 0 < (ψ (coord .t * ell k ^ 2 + 1)).orderTop) :
    s.leadingCoeff * (ψ (ell k)).leadingCoeff = -2 ∧
    4 * (ψ (coord .t)).leadingCoeff = -s.leadingCoeff ^ 2 := by
  let : CharZero K := charZero_of_injective_algebraMap (algebraMap ℂ _).injective
  let t := ψ (coord .t)
  let l := ψ (ell k)
  have ht' : t.orderTop = ((2*n : ℤ) : WithTop ℤ) := ht
  have hl' : l.orderTop = ((-n : ℤ) : WithTop ℤ) := hl
  have tv : t.leadingCoeff ≠ 0 := leadingCoeff_ne_zero.mpr (orderTop_ne_top.mp (ht' ▸ WithTop.coe_ne_top))
  have lv : l.leadingCoeff ≠ 0 := leadingCoeff_ne_zero.mpr (orderTop_ne_top.mp (hl' ▸ WithTop.coe_ne_top))
  have hn' : (n : K) ≠ 0 := by exact_mod_cast hn.ne'
  have dt : -(t * l) = V * derivative K t := by
    rw [← hg.2.1]
    change -(ψ (coord .t) * ψ (ell k)) = ψ (D k (coord .t))
    rw [← map_mul, ← map_neg]
    apply congrArg ψ
    rw [ell]
    linear_combination (D k (coord .t)) * coord_t_mul_curv
  have h1 := congrArg HahnSeries.leadingCoeff hd
  have h2 := congrArg HahnSeries.leadingCoeff dt
  rw [leadingCoeff_mul, leadingCoeff_one, leadingCoeff_derivative_of_ne_zero_exponent s hs hn.ne'] at h1
  rw [leadingCoeff_neg, leadingCoeff_mul, leadingCoeff_mul,
    leadingCoeff_derivative_of_ne_zero_exponent t ht' (by omega), Int.cast_mul, Int.cast_ofNat] at h2
  have hsl : s.leadingCoeff * l.leadingCoeff = -2 := by
    apply mul_left_cancel₀ (mul_ne_zero tv hn')
    linear_combination -s.leadingCoeff * (n : K) * h2 - (2 * (n : K) * t.leadingCoeff) * h1
  refine ⟨hsl, ?_⟩
  have ho : (t * l ^ 2).orderTop = ((0 : ℤ) : WithTop ℤ) := by
    rw [pow_two, orderTop_mul, orderTop_mul, ht', hl', ← WithTop.coe_add, ← WithTop.coe_add]
    congr 1
    omega
  have hz := coeff_eq_zero_of_lt_orderTop (i := 0) hunit
  rw [map_add, map_one, map_mul, map_pow, coeff_add, coeff_one, ite_eq_left rfl] at hz
  change (t * l ^ 2).coeff 0 + 1 = 0 at hz
  rw [← leadingCoeff_at_order _ ho, pow_two, leadingCoeff_mul, leadingCoeff_mul] at hz
  apply mul_left_cancel₀ (pow_ne_zero 2 lv)
  linear_combination 4 * hz +
    (s.leadingCoeff * l.leadingCoeff - 2) * hsl

end QS.TStar
