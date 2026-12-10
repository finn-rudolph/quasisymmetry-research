module

public import QS.Lib.CertCurveReciprocal

public section
namespace QS.Cert.Place

theorem curve_compute {c : SeriesCert} {x : ℕ → ℂ} {args : ℕ → LaurentSeries ℂ} {v : LaurentSeries ℂ}
    (hx : ∀ i w, c.inputs[i]? = some w → HasCoefficients x w (args i))
    (hv : curveValue x args v c.speed = v) {w : Window} (hw : c.compute .curve = some w) :
    CurveModel x w (curveValue x args v c.residual) := by
  simp only [SeriesCert.compute, Mode.pairs, Option.bind_eq_bind, Option.bind_eq_some_iff,
    Branch.requireB_some, exists_const] at hw
  obtain ⟨hp,_,xs,ht,V,hV,he⟩ := hw
  let S := curveSemantics c.arity x v
  have hxs (i : ℕ) (a : Window) (ha : xs[i]? = some a) : CurveModel x a (args i) := by
    obtain ⟨u,hu,hau⟩ := collect_at ht i a ha
    obtain ⟨hg,hcut,heq⟩ := read_spec x hp (by simp) hau
    refine ⟨hg,fun k hk => ?_⟩
    rw [hcut] at hk
    rw [hx i u hu k hk, coefficient_sum, coefficient_sum]
    exact (heq _).symm
  have hspd := S.expand_spec (args := args) (v := none) (by simp) hxs c.speed hV
  change CurveModel x V (curveValue x args v c.speed) at hspd
  rw [hv] at hspd
  apply S.expand_spec _ hxs c.residual he
  intro w hw
  cases hw
  change CurveModel x V (v * LaurentSeries.derivative ℂ _)
  rwa [curve_parameter_derivative, mul_one]

theorem curve_series_result {x : ℕ → ℂ} {c : SeriesCert} {f : LaurentSeries ℂ}
    (hm : ∀ w, c.compute .curve = some w → CurveModel x w f) (hc : checkSeries .curve c = true) :
    (∀ i < c.first, f.coeff i = 0) ∧
    ∀ (j : ℕ) (p : Poly), c.expected[j]? = some p → f.coeff (c.first+j) = p.value x := by
  simp only [checkSeries, Id.run] at hc
  split at hc <;> try contradiction
  rename_i w hw
  split at hc <;> try contradiction
  rename_i hexp
  split at hc <;> try contradiction
  rename_i hfirst
  change (c.expected.zipIdx.all _) = true at hc
  have h := hm w hw
  have hv (j : ℕ) (p : Poly) (hj : c.expected[j]? = some p) :
      ((c.first + j : ℤ) : WithTop ℤ) < w.cut.topValue ∧
      (w.atOrder (c.first+j)).value x = p.value x := by
    have hmem : (p,j) ∈ c.expected.zipIdx := by simpa [List.mem_zipIdx_iff_getElem?] using hj
    have htest := Bool.and_eq_true_iff.mp (List.all_eq_true.mp hc _ hmem)
    have hex := hexp
    simp only [Bool.or_eq_true, not_or, Bool.not_eq_true', Bool.not_eq_false] at hex
    have hd := valid_den (List.all_eq_true.mp hex.2 _ (List.mem_of_getElem? hj))
    exact ⟨(below_iff _ _).mp htest.1, by simpa only [qeval_eq_value] using
        (qeval_equal x (atOrder_den h.1 _) hd htest.2)⟩
  constructor
  · have hn : c.expected ≠ [] := by intro he; simp [he] at hexp
    obtain ⟨p,ps,he⟩ := List.exists_cons_of_ne_nil hn
    have hk := (hv 0 p (by simp [he])).1
    simp only [Nat.cast_zero, add_zero] at hk
    have ht : ∀ t ∈ w.terms, c.first ≤ t.1 := by simpa using hfirst
    intro i hi
    rw [h.coeff i ((WithTop.coe_lt_coe.mpr hi).trans hk)]
    apply termsValue_zero_of
    intro t hm
    simp [probe,(hi.trans_le (ht _ hm)).ne]
  · intro j p hj
    obtain ⟨hk,he⟩ := hv j p hj
    rw [h.2 _ (below_forall.mpr hk), ← atOrder_coeff x h.1, he]

theorem curve_field_result {x : ℕ → ℂ} {c : SeriesCert} {f : LaurentSeries ℂ}
    (hm : ∀ w, c.compute .curve = some w → CurveModel x w f) {P : Order} (hc : checkField .curve c P = true)
    (i : ℤ) (hi : ∀ b ∈ P, i < b) : f.coeff i = 0 := by
  simp only [checkField, Bool.and_eq_true, Option.any_eq_true_iff_get] at hc
  obtain ⟨_,h⟩ := hc
  cases hw : c.compute .curve with
  | none => simp [hw] at h
  | some w =>
    have hp : P.topValue ≤ w.bound.topValue := by simpa [hw] using h
    exact HahnSeries.coeff_eq_zero_of_lt_orderTop ((below_forall.mp hi).trans_le (hp.trans (hm w hw).bound))

end QS.Cert.Place
