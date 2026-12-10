module

public import QS.Lib.CertSeriesAccess

/-! A window differs from its finite Laurent polynomial by an error of order at least
the cut. The first listed order bounds both the polynomial and every realizing series. -/

public section
namespace QS.Cert.Place

open HahnSeries
noncomputable section

@[expose] def probe (k j : ℤ) : ℂ := if k = j then 1 else 0
@[expose] def tableSeries (x : ℕ → ℂ) (ts : Terms) : LaurentSeries ℂ :=
  (ts.map fun t => single t.1 (t.2.value x)).sum

theorem probe_supported {k : ℤ} {p : Order} (hk : (k : WithTop ℤ) < p.topValue) (i : ℤ)
    (hi : Order.below i p = false) : probe k i = 0 := by
  have h : k ≠ i := fun e => by subst i; simp [(below_iff _ _).mpr hk] at hi
  simp [probe,h]

theorem table_coeff (x : ℕ → ℂ) (ts : Terms) (k : ℤ) :
    (tableSeries x ts).coeff k = termsValue x (probe k) ts := by
  induction ts with
  | nil => simp [tableSeries]
  | cons t ts ih =>
    change (single t.1 (t.2.value x) + tableSeries x ts).coeff k = _
    rw [coeff_add, ih, termsValue_cons, coeff_single]
    by_cases h : k = t.1 <;> simp [probe,h]

theorem product_coeff (x : ℕ → ℂ) (as bs : Terms) (k : ℤ) :
    (tableSeries x as * tableSeries x bs).coeff k =
      termsValue x (fun i => termsValue x (fun j => probe k (i+j)) bs) as := by
  induction as with
  | nil => simp [tableSeries]
  | cons t as ih =>
    change ((single t.1 (t.2.value x) + tableSeries x as) * _).coeff k = _
    rw [add_mul, coeff_add, ih, termsValue_cons, coeff_single_mul, table_coeff]
    congr 2
    apply termsValue_congr
    intro s _
    unfold probe
    simp only [show (k-t.1 = s.1) ↔ k = t.1+s.1 by omega]

theorem hasCoeffs_iff (x : ℕ → ℂ) (a : Window) (f : LaurentSeries ℂ) :
    HasCoefficients x a f ↔ a.cut.topValue ≤ (f - tableSeries x a.terms).orderTop := by
  simp only [HasCoefficients, below_forall, le_orderTop_iff_forall, coeff_sub, sub_eq_zero,
    table_coeff, coefficient_sum]
  rfl

theorem table_bound (x : ℕ → ℂ) {a : Window} (ha : a.Good) :
    a.bound.topValue ≤ (tableSeries x a.terms).orderTop := by
  rw [le_orderTop_iff_forall]
  intro i hi
  rw [table_coeff]
  exact termsValue_zero_of _ _ _ (fun t ht => by
    have h := hi.trans_le (Window.bound_le_mem ha ht)
    simp [probe,(WithTop.coe_lt_coe.mp h).ne])

@[expose] def CurveModel (x : ℕ → ℂ) (a : Window) (f : LaurentSeries ℂ) :=
  a.Good ∧ HasCoefficients x a f

theorem CurveModel.coeff {x a f} (h : CurveModel x a f) (k : ℤ) (hk : (k : WithTop ℤ) < a.cut.topValue) :
    f.coeff k = termsValue x (probe k) a.terms :=
  (h.2 k (below_forall.mpr hk)).trans (coefficient_sum ..)

theorem CurveModel.bound {x a f} (h : CurveModel x a f) : a.bound.topValue ≤ f.orderTop := by
  rw [le_orderTop_iff_forall]
  intro i hi
  rw [h.coeff i (hi.trans_le a.bound_le_cut), ← table_coeff]
  exact coeff_eq_zero_of_lt_orderTop (hi.trans_le (table_bound x h.1))

theorem CurveModel.single (x : ℕ → ℂ) (i : ℤ) {p : Poly} (hp : 0 < p.den) :
    CurveModel x (.single i p) (single i (p.value x)) := by
  refine ⟨single_good _ hp, fun k _ => ?_⟩
  rw [coefficient_sum, single_value, coeff_single]
  split <;> simp

theorem CurveModel.neg {x a f} (ha : CurveModel x a f) : CurveModel x a.neg (-f) := by
  refine ⟨(neg_spec x (probe 0) ha.1).1,fun k hk => ?_⟩
  rw [coeff_neg, coefficient_sum, ha.coeff k (below_forall.mp hk)]
  exact (neg_spec x (probe k) ha.1).2.symm

theorem CurveModel.add {x a b f g} (ha : CurveModel x a f) (hb : CurveModel x b g) :
    CurveModel x (a.add b) (f+g) := by
  have hz := add_spec x (fun _ => 0) ha.1 hb.1 (by simp)
  refine ⟨hz.1, fun k hk => ?_⟩
  have hcut : (a.add b).cut.topValue = (a.cut.lower b.cut).topValue := by simp [Window.add, Window.truncate]
  have hk' := below_forall.mp hk
  rw [hcut] at hk'
  have hv := (add_spec x _ ha.1 hb.1 (probe_supported hk')).2
  rw [lower_topValue, lt_min_iff] at hk'
  rw [coefficient_sum, coeff_add, ha.coeff _ hk'.1, hb.coeff _ hk'.2]
  exact hv.symm

theorem CurveModel.truncate {x a f} (ha : CurveModel x a f) (p : Order) :
    CurveModel x (a.truncate p) f := by
  refine ⟨truncate_good ha.1 p,fun k hk => ?_⟩
  have h := below_forall.mp hk
  change _ < (a.cut.lower p).topValue at h
  rw [lower_topValue, lt_min_iff] at h
  rw [ha.coeff _ h.1, coefficient_sum]
  exact (termsValue_filter x _ _ _ (probe_supported h.2)).symm

theorem CurveModel.mul {x a b f g w} (ha : CurveModel x a f) (hb : CurveModel x b g)
    (hw : a.mul [] b = some w) : CurveModel x w (f*g) := by
  have spec := fun (G : ℤ → ℂ) => mul_window_spec x G (ps := []) (by simp) (by simp) ha.1 hb.1 hw
  obtain ⟨hw',hcut,_⟩ := spec (fun _ => 0) (by simp)
  have hh : w.cut.topValue ≤ (f*g - tableSeries x a.terms * tableSeries x b.terms).orderTop := by
    rw [show f*g - tableSeries x a.terms * tableSeries x b.terms =
      (f-tableSeries x a.terms)*g + tableSeries x a.terms*(g-tableSeries x b.terms) by ring]
    apply le_trans _ min_orderTop_le_orderTop_add
    rw [hcut, lower_topValue, plus_topValue, plus_topValue, orderTop_mul, orderTop_mul]
    exact le_min ((min_le_left ..).trans (add_le_add ((hasCoeffs_iff ..).mp ha.2) hb.bound))
      ((min_le_right ..).trans (by rw [add_comm b.cut.topValue]; exact add_le_add (table_bound x ha.1) ((hasCoeffs_iff ..).mp hb.2)))
  refine ⟨hw',fun k hk => ?_⟩
  have h := below_forall.mp hk
  have he := le_orderTop_iff_forall.mp hh k h
  rw [coeff_sub, sub_eq_zero, product_coeff] at he
  rw [hcut] at h
  exact he.trans (((spec _ (probe_supported h)).2.2).symm.trans (coefficient_sum ..).symm)

theorem CurveModel.dp {x a f} (ha : CurveModel x a f) :
    CurveModel x a.dp (LaurentSeries.derivative ℂ f) := by
  refine ⟨dp_good ha.1,fun k hk => ?_⟩
  have hh : ((k+1 : ℤ) : WithTop ℤ) < a.cut.topValue := by
    have h := below_forall.mp hk
    change _ < (a.cut.plus (some (-1))).topValue at h
    cases hc : a.cut with
    | none => exact WithTop.coe_lt_top _
    | some c =>
      rw [hc] at h
      exact WithTop.coe_lt_coe.mpr (by have h' : k < c + -1 := WithTop.coe_lt_coe.mp h; omega)
  rw [LaurentSeries.derivative_apply, LaurentSeries.hasseDeriv_coeff, coefficient_sum, dp_value]
  simp only [Nat.cast_one]
  rw [ha.coeff _ hh]
  simp only [Nat.cast_one, Ring.choose_one_right, zsmul_eq_mul]
  unfold termsValue
  rw [← List.sum_map_mul_left]
  apply congrArg List.sum
  apply List.map_congr_left
  intro t ht
  by_cases h : k+1 = t.1
  · simp [probe,h,show k = t.1-1 by omega, mul_comm, mul_assoc]
  · simp [probe,h,show k ≠ t.1-1 by omega]

end
end QS.Cert.Place
