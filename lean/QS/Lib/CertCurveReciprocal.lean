module

public import QS.Lib.CertCurveWindow
public import QS.Lib.CertSeriesInterpreter

public section
namespace QS.Cert.Place

open HahnSeries

private theorem head_order {x a f} (ha : CurveModel x a f) {v : ℤ} {lc : Poly}
    (hh : a.terms.head? = some (v,lc))
    (hn : (match lc.num with | [(c,0)] => c != 0 | _ => false) = true) :
    f.orderTop = (v : WithTop ℤ) := by
  obtain ⟨ts,ht⟩ := List.head?_eq_some_iff.mp hh
  have hm : (v,lc) ∈ a.terms := by simp [ht]
  obtain ⟨hden, hv⟩ := ha.1.entries _ hm
  have hb : a.bound.topValue = (v : WithTop ℤ) := by
    rw [Window.bound, lower_topValue, hh]; exact min_eq_left hv.le
  apply le_antisymm _ (hb ▸ ha.bound)
  apply orderTop_le_of_coeff_ne_zero
  rw [ha.2 v (below_forall.mpr hv), ← atOrder_coeff x ha.1]
  change (a.terms.lookup v |>.getD Poly.zero).value x ≠ 0
  rw [ht]
  simp only [List.lookup_cons, beq_self_eq_true, Option.getD_some]
  split at hn <;> try contradiction
  next c he =>
    have hc : c ≠ 0 := by simpa using hn
    simp [Poly.value, he, mono_zero, hc, hden.ne']

theorem CurveModel.inv {x a ans w f} (ha : CurveModel x a f) (hw : ans.Good)
    (h : a.reciprocal [] ans = some w) : CurveModel x w f⁻¹ := by
  simp only [Window.reciprocal, Option.bind_eq_bind, Option.bind_eq_some_iff,
    Branch.requireB_some, Option.pure_def, Option.some.injEq] at h
  obtain ⟨⟨v,lc⟩,hh,_,hl,prod,hprod,_,hcut,rfl⟩ := h
  let A := tableSeries x ans.terms
  have hA : CurveModel x {ans with cut := none} A :=
    ⟨hw.weaken (fun _ _ => WithTop.coe_lt_top _), fun k _ => (table_coeff ..).trans (coefficient_sum ..).symm⟩
  have hn : CurveModel x (.single 0 Poly.one.neg) (-1) := by
    simpa [value_neg, value_one, ← HahnSeries.C_apply] using
      CurveModel.single x 0 (p := Poly.one.neg) (by decide)
  have herr := ((ha.mul hA hprod).add hn).bound
  have hle := (atMost_iff _ _).mp hcut |>.trans herr
  have hv := head_order ha hh hl
  have hf : f ≠ 0 := orderTop_ne_top.mp (hv ▸ WithTop.coe_ne_top)
  refine ⟨hw, (hasCoeffs_iff ..).mpr ?_⟩
  change ans.cut.topValue ≤ (f⁻¹ - A).orderTop
  rw [plus_topValue] at hle
  change ans.cut.topValue + (v : WithTop ℤ) ≤ (f*A + -1).orderTop at hle
  rw [show f*A + -1 = -((f⁻¹ - A)*f) by rw [sub_mul, inv_mul_cancel₀ hf]; ring,
    orderTop_neg, orderTop_mul, hv] at hle
  exact (WithTop.add_le_add_iff_right WithTop.coe_ne_top).mp hle

theorem map_poly_value {K L : Type} [Field K] [Field L] (φ : K →+* L) (p : Poly) (x : ℕ → K) :
    p.value (φ ∘ x) = φ (p.value x) := by
  simp [Poly.value, eval, mono, map_list_sum, map_prod, List.map_map, Function.comp_def]

theorem curve_parameter_derivative : LaurentSeries.derivative ℂ (single 1 (1 : ℂ)) = 1 := by
  rw [LaurentSeries.derivative_apply, LaurentSeries.hasseDeriv_single]
  simp [← HahnSeries.C_apply]

@[expose] noncomputable def curveSemantics (n : ℕ) (x : ℕ → ℂ) (v : LaurentSeries ℂ) :
    WindowSemantics n .curve (fun i => C (x i)) (single 1 1) (fun f => v * LaurentSeries.derivative ℂ f) where
  Models := CurveModel x
  parameter := by simpa [value_one] using CurveModel.single x 1 (p := .one) (by decide)
  one := by simpa [value_one, ← HahnSeries.C_apply] using CurveModel.single x 0 (p := .one) (by decide)
  constant p h := by
    change CurveModel x (.single 0 (p.reduce [])) (p.value (C ∘ x))
    rw [map_poly_value]
    simpa [Poly.reduce, reducePairs, HahnSeries.C_apply] using CurveModel.single x 0 (valid_den h)
  neg := CurveModel.neg
  add := CurveModel.add
  mul := CurveModel.mul
  inv h hd _ hw := h.inv (read_spec x (ps := []) (by simp [pairsValid]) (by simp) hd).1 hw
  deriv hv ha h := by
    simp only [Mode.pairs, Mode.images, Window.derivative, Option.bind_eq_bind, Option.bind_eq_some_iff,
      Option.pure_def, Option.some.injEq] at h
    obtain ⟨_,hm,rfl⟩ := h
    -- Multiplication by the parameter velocity is on the left in the mathematical expression.
    rw [curve_parameter_derivative, mul_one] at hv
    simpa [mul_comm] using ha.dp.mul hv hm
  cut ha _ p := ha.truncate _

end QS.Cert.Place
