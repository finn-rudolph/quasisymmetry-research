module

public import QS.Lib.CertRegularCompute

public section
namespace QS.Cert.Place

variable {F : Type} [Field F] [CharZero F] [Algebra ℂ F]

private theorem mono_integral (ν : AddValuation F (WithTop ℤ)) (x : ℕ → F) (m : ℕ)
    (hx : ∀ j, digit m j ≠ 0 → 0 ≤ ν (x j)) : 0 ≤ ν (mono x m) := by
  unfold mono
  generalize Finset.range m = s
  induction s using Finset.induction_on with
  | empty => simp
  | insert i s hi ih =>
    rw [Finset.prod_insert hi, ν.map_mul]
    apply add_nonneg _ ih
    by_cases h : digit m i = 0
    · simp [h]
    · rw [ν.map_pow]; exact nsmul_nonneg (hx _ h) _

theorem integral_without_inverses (ν : AddValuation F (WithTop ℤ)) (hp : TStar.IsPlace ν)
    (x : ℕ → F) (n : ℕ) (ps : Pairs)
    (hx : ∀ j < n, j ∉ ps.map Prod.snd → 0 ≤ ν (x j))
    (p : Poly) (hf : ∀ t ∈ p.num, ∀ ij ∈ ps, digit t.2 ij.2 = 0) :
    0 ≤ ν (p.value (scopedLetters n x)) := by
  rw [← qeval_eq_value, Poly.qeval, ν.map_mul]
  apply add_nonneg (rat_integral ν hp _) _
  generalize he : p.num = ts at *
  induction ts with
  | nil => simp
  | cons t ts ih =>
    rw [eval_cons]
    apply ν.map_le_add
    · rw [ν.map_mul]
      apply add_nonneg (by simpa using rat_integral ν hp (t.1 : ℚ)) _
      apply mono_integral
      intro j hj
      by_cases hn : j < n
      · simp only [scopedLetters,hn, dite_true, ite_true]
        apply hx j hn
        rintro hm
        obtain ⟨u,hu,rfl⟩ := List.mem_map.mp hm
        exact hj (hf _ List.mem_cons_self _ hu)
      · simp [scopedLetters,hn]
    · exact ih (fun u hu => hf _ (.tail _ hu)) (by rfl)

private theorem shift_congr (ν : AddValuation F (WithTop ℤ)) (T : F) (hT : T ≠ 0)
    (hpos : 0 < ν T) (x : ℕ → F) (m : ℤ) (ts : Terms)
    (ht : ∀ t ∈ ts, m ≤ t.1 ∧ 0 ≤ ν (t.2.value x)) :
    ν T ≤ ν (T^(-m) * termsValue x (fun i => T^i) ts -
      termsValue x (fun i => if m = i then 1 else 0) ts) := by
  induction ts with
  | nil => simp
  | cons t ts ih =>
    obtain ⟨hle,hv⟩ := ht t List.mem_cons_self
    have hr := ih (fun u hu => ht u (.tail _ hu))
    simp only [termsValue_cons, mul_add, add_sub_add_comm]
    apply ν.map_le_add _ hr
    rw [mul_left_comm, ← zpow_add₀ hT]
    by_cases he : m = t.1
    · simp [he]
    · have hlt : m < t.1 := lt_of_le_of_ne hle he
      let k := (t.1-m-1).toNat
      have hk : -m + t.1 = (k : ℤ)+1 := by dsimp [k]; omega
      simp only [he, ite_false, mul_zero, sub_zero, hk, zpow_add₀ hT, zpow_natCast, zpow_one]
      rw [← mul_assoc,ν.map_mul,ν.map_mul,ν.map_pow]
      exact le_add_of_nonneg_left (add_nonneg hv (nsmul_nonneg hpos.le _))

theorem regular_series_result {c : SeriesCert} {ps : Pairs} {ds : List (Option Poly)}
    (ν : AddValuation F (WithTop ℤ)) (hp : TStar.IsPlace ν) {x : ℕ → F} {T f : F}
    (hT : T ≠ 0) (hpos : 0 < ν T) (hx : ∀ j < c.arity, j ∉ ps.map Prod.snd → 0 ≤ ν (x j))
    (hm : ∀ w, c.compute (.regular ps ds) = some w → ExactModel (scopedLetters c.arity x) T w f)
    (hc : checkSeries (.regular ps ds) c = true) (p : Poly) (hh : c.expected.head? = some p) :
    ν T ≤ ν (T ^ (-c.first) * f - p.value x) ∧ (f = 0 → 0 < ν (p.value x)) := by
  simp only [checkSeries,Id.run] at hc
  split at hc <;> try contradiction
  rename_i w hw
  split at hc <;> try contradiction
  rename_i hexp
  split at hc <;> try contradiction
  rename_i hfirst
  split at hc <;> try contradiction
  split at hc <;> try contradiction
  rename_i hfree
  have H := hm w hw
  have hmem := (List.head?_eq_some_iff.mp hh)
  obtain ⟨tl,hel⟩ := hmem
  have ht : ∀ t ∈ w.terms, c.first ≤ t.1 := by simpa using hfirst
  have hg : ∀ t ∈ w.terms, ∀ u ∈ t.2.num, ∀ ij ∈ ps, digit u.2 ij.2 = 0 := by
    simpa only [Bool.not_eq_true', Bool.not_eq_false, List.all_eq_true, beq_iff_eq] using hfree
  have hcon := shift_congr ν T hT hpos (scopedLetters c.arity x) c.first w.terms (fun t ht' =>
    ⟨ht _ ht', integral_without_inverses ν hp x c.arity ps hx t.2 (hg t ht')⟩)
  rw [← specialize_terms, H.2.2, ← coefficient_sum, ← atOrder_coeff _ H.1] at hcon
  change (c.expected.zipIdx.all _) = true at hc
  have hpair : (p,0) ∈ c.expected.zipIdx := by simp [hel]
  have htest := (Bool.and_eq_true_iff.mp (List.all_eq_true.mp hc _ hpair)).2
  simp only [Nat.cast_zero,add_zero] at htest
  have hvalid : p.valid c.arity = true := by
    simp only [Bool.or_eq_true, not_or, Bool.not_eq_true', Bool.not_eq_false] at hexp
    exact List.all_eq_true.mp hexp.2 _ (by simp [hel])
  have he := qeval_equal (scopedLetters c.arity x) (atOrder_den H.1 _) (valid_den hvalid) htest
  simp only [qeval_eq_value, value_scoped hvalid] at he
  rw [he] at hcon
  refine ⟨hcon, fun hf => ?_⟩
  simpa [hf,ν.map_neg] using hpos.trans_le hcon

theorem regular_field_result {c : SeriesCert} {ps : Pairs} {ds : List (Option Poly)}
    {x : ℕ → F} {T f : F}
    (hm : ∀ w, c.compute (.regular ps ds) = some w → ExactModel x T w f)
    (hc : checkField (.regular ps ds) c none = true) : f = 0 := by
  have h := (Bool.and_eq_true_iff.mp hc).2
  cases hw : c.compute (.regular ps ds) with
  | none => simp [hw] at h
  | some w =>
    have H := hm w hw
    have hp : (⊤ : WithTop ℤ) ≤ w.bound.topValue := by
      apply (atMost_iff none _).mp
      simpa [hw] using h
    have ht := bound_exact_empty H.1 hp
    rw [← H.2.2]; simp [Window.specialize,ht]

end QS.Cert.Place
