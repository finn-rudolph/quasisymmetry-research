module

public import QS.Lib.LaurentSubstitution
import Mathlib.Tactic

/-! Substitution of a positive power of a Laurent parameter, including its
action on coefficients and bounded residues. -/

public section
namespace QS.LaurentSubstitution

open HahnSeries LaurentSeries
variable {K : Type*} [Field K] [CharZero K] {n : ℕ}

private theorem power_inj (hn : n ≠ 0) :
    Function.Injective (PowerSeries.subst ((PowerSeries.X : PowerSeries K)^n) : PowerSeries K → PowerSeries K) := by
  intro a b he
  ext j
  have h := congrArg (PowerSeries.coeff (j*n)) he
  simpa [PowerSeries.coeff_subst_X_pow hn,Nat.mul_div_cancel _ hn.bot_lt] using h

/-- Substitution τ ↦ τ^n. -/
noncomputable def ramify (K : Type*) [Field K] [CharZero K] {n : ℕ} (hn : n ≠ 0) :
    LaurentSeries K →+* LaurentSeries K :=
  lift (PowerSeries.HasSubst.X_pow hn) (power_inj hn)

theorem ramify_integral (hn : n ≠ 0) (P : PowerSeries K) :
    ramify K hn (ofPowerSeries ℤ K P) = ofPowerSeries ℤ K (PowerSeries.subst (PowerSeries.X^n) P) :=
  lift_integral _ _ _

theorem ramify_C (hn : n ≠ 0) (a : K) : ramify K hn (C a) = C a := lift_C _ _ _

theorem ramify_X (hn : n ≠ 0) : ramify K hn (single 1 1) = (single 1 1)^n := by
  rw [← ofPowerSeries_X (Γ := ℤ) (R := K),ramify_integral,PowerSeries.subst_X (.X_pow hn),map_pow]

theorem ramify_derivative (hn : n ≠ 0) (f : LaurentSeries K) :
    derivative K (ramify K hn f) = ramify K hn (derivative K f)*derivative K ((single 1 1)^n) := by
  rw [← ofPowerSeries_X (Γ := ℤ) (R := K),← map_pow,derivative_ofPowerSeries]
  exact derivative_lift (.X_pow hn) (power_inj hn) f

theorem ramify_coeff (hn : n ≠ 0) (f : LaurentSeries K) (j : ℤ) :
    (ramify K hn f).coeff ((n : ℤ)*j) = f.coeff j := by
  let m := f.order
  let P := f.powerSeriesPart
  have h : single m 1 * ofPowerSeries ℤ K P = f := f.single_order_mul_powerSeriesPart
  have hm : ramify K hn (single m 1) = single ((n : ℤ)*m) 1 := by
    rw [RatFunc.single_zpow m,map_zpow₀,ramify_X,← zpow_natCast,← zpow_mul, RatFunc.single_zpow ((n : ℤ)*m)]
  rw [← h,map_mul,hm,ramify_integral,coeff_single_mul,coeff_single_mul,← mul_sub]
  generalize j-m = e
  cases e with
  | ofNat i =>
    change 1*(ofPowerSeries ℤ K _).coeff ((n : ℤ)*i) = 1*(ofPowerSeries ℤ K P).coeff (i : ℤ)
    rw [← Nat.cast_mul,ofPowerSeries_apply_coeff,ofPowerSeries_apply_coeff,PowerSeries.coeff_subst_X_pow hn]
    simp [Nat.mul_div_cancel_left _ hn.bot_lt]
  | negSucc i =>
    rw [coeff_ofPowerSeries_of_neg _ (mul_neg_of_pos_of_neg (by exact_mod_cast Nat.pos_of_ne_zero hn)
      (Int.negSucc_lt_zero i)),coeff_ofPowerSeries_of_neg _ (Int.negSucc_lt_zero i)]

theorem ramify_reflect_regular (hn : n ≠ 0) {f : LaurentSeries K} {a : K}
    (hf : RegularLead (ramify K hn f) a) : RegularLead f a := by
  have h := RegularLead_nonneg hf
  have h' : 0 ≤ f.orderTop := by
    apply le_orderTop_iff_forall.mpr
    intro j hj
    rw [← ramify_coeff hn]
    apply coeff_eq_zero_of_lt_orderTop
    apply lt_of_lt_of_le _ h
    exact WithTop.coe_lt_zero.mpr (mul_neg_of_pos_of_neg (by exact_mod_cast Nat.pos_of_ne_zero hn)
      (WithTop.coe_lt_zero.mp hj))
  have he := ramify_coeff hn f 0
  rw [mul_zero,hf.coeff_eq] at he
  rw [he]
  exact regularLead_of_order _ h'

end QS.LaurentSubstitution
