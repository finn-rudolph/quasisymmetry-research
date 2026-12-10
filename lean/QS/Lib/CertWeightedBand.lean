module

public import QS.Lib.CertWeightedNormal
import QS.Lib.CertTwistedSubstitution

/-! A checked band gives every component at or above its bound, including a zero top
component when one block contributes nothing there. -/

public section
namespace QS.Cert.Place

open MvPolynomial

theorem num_cons_poly (n : ℕ) (t : ℤ × ℕ) (ts : CPoly) :
    eval (polyLetters n) (t :: ts) =
      monomial (codeExps n t.2) (t.1 : ℚ) + eval (polyLetters n) ts := by
  rw [eval_cons, mono_polyLetters, ← map_intCast (C : ℚ →+* MvPolynomial (Fin n) ℚ),
    C_mul_monomial, mul_one]

private theorem coeff_disjoint (n m : ℕ) (ts : CPoly)
    (h : ∀ t ∈ ts, codeExps n t.2 ≠ codeExps n m) :
    (eval (polyLetters n) ts).coeff (codeExps n m) = 0 := by
  induction ts with
  | nil => simp
  | cons t ts ih =>
    rw [num_cons_poly, AddMonoidAlgebra.coeff_add, Finsupp.add_apply, ih (fun t ht => h t (.tail _ ht)), add_zero, coeff_monomial]
    simp [h t List.mem_cons_self, Ne.symm (h t List.mem_cons_self)]

theorem ordinary_ne_zero {n : ℕ} {p : Poly} (h : p.valid n = true) (hn : p.num.isEmpty = false) :
    p.ordinary n ≠ 0 := by
  rw [ordinary_as_qeval h]
  simp only [Poly.valid, Bool.and_eq_true, decide_eq_true_eq] at h
  change C _ * eval (polyLetters n) p.num ≠ 0
  apply mul_ne_zero (C_ne_zero.mpr (one_div_ne_zero (by exact_mod_cast h.1.ne')))
  cases he : p.num with
  | nil => simp [he] at hn
  | cons t ts =>
    obtain ⟨c,m⟩ := t
    have hs : Branch.termsFit (256^n) 0 ((c,m)::ts) = true := he ▸ h.2
    obtain ⟨_,hm,hc⟩ := termsFit_spec hs (c,m) List.mem_cons_self
    simp only [Branch.termsFit, Bool.and_eq_true] at hs
    intro hz
    have hzero := congrArg (fun f : MvPolynomial (Fin n) ℚ => f.coeff (codeExps n m)) hz
    rw [num_cons_poly, AddMonoidAlgebra.coeff_add, Finsupp.add_apply, coeff_monomial, coeff_disjoint, AddMonoidAlgebra.coeff_zero] at hzero
    · apply hc
      simpa using hzero
    · intro t ht he'
      obtain ⟨hl,hu,_⟩ := termsFit_spec hs.2 t ht
      have he'' := codeExps_inj hu hm he'
      omega

private theorem component_mono {n : ℕ} (w : Fin n → ℤ) (d : ℤ) (a : Fin n →₀ ℕ) (c : ℚ) :
    weightedHomogeneousComponent w d (monomial a c) =
      if Finsupp.weight w a = d then monomial a c else 0 := by
  ext b
  rw [coeff_weightedHomogeneousComponent]
  by_cases h : b = a
  · subst b; split <;> simp_all
  · split <;> split <;> simp [coeff_monomial, h, Ne.symm h]

theorem component_num (ws : List ℤ) (d : ℤ) (ts : CPoly) :
    weightedHomogeneousComponent ws.get d (eval (polyLetters ws.length) ts) =
      eval (polyLetters ws.length) (ts.filter fun t => Branch.weight ws t.2 == d) := by
  induction ts with
  | nil => simp
  | cons t ts ih =>
    rw [num_cons_poly, map_add, ih, component_mono, weight_code, List.filter_cons]
    by_cases h : Branch.weight ws t.2 = d
    · simp only [h, beq_self_eq_true, ite_true]; rw [num_cons_poly]
    · simp [h]

theorem component_qeval (ws : List ℤ) (d : ℤ) (p : Poly) :
    weightedHomogeneousComponent ws.get d (p.qeval (polyLetters ws.length)) =
      (Poly.mk (p.num.filter fun t => Branch.weight ws t.2 == d) p.den).qeval (polyLetters ws.length) := by
  change weightedHomogeneousComponent _ _ (C _ * _) = C _ * _
  rw [weightedHomogeneousComponent_C_mul, component_num]

theorem band_spec {ws : List ℤ} {ps : Pairs} {d : ℤ} {p q : Poly}
    (hp : pairsValid ws.length ps = true) (h : checkBand ws ps d (p,q) = true) :
    (∀ e > d, weightedHomogeneousComponent ws.get e (normalForm ps (p.ordinary ws.length)) = 0) ∧
    weightedHomogeneousComponent ws.get d (normalForm ps (p.ordinary ws.length)) = q.ordinary ws.length := by
  simp only [checkBand, Bool.and_eq_true, List.all_eq_true, decide_eq_true_eq] at h
  obtain ⟨⟨hs,hq⟩, hb, he⟩ := h
  rw [normal_reduce hp p hs, ordinary_as_qeval hq]
  constructor
  · intro e hde
    rw [component_qeval]
    apply qeval_empty
    apply List.filter_eq_nil_iff.mpr
    intro t ht
    simp [(hb t ht).trans_lt hde |>.ne]
  · rw [component_qeval]
    apply qeval_equal _ _ _ he
    · exact of_decide_eq_true (Bool.and_eq_true_iff.mp hs).1
    · exact of_decide_eq_true (Bool.and_eq_true_iff.mp hq).1

theorem degree_of_band {n : ℕ} {w : Fin n → ℤ} {d : ℤ} {p q : MvPolynomial (Fin n) ℚ}
    (h : ∀ e > d, weightedHomogeneousComponent w e p = 0)
    (ht : weightedHomogeneousComponent w d p = q) (hq : q ≠ 0) :
    weightedTotalDegree' w p = (d : WithBot ℤ) := by
  classical
  apply le_antisymm
  · apply Finset.sup_le
    intro a ha
    apply WithBot.coe_le_coe.mpr
    by_contra! hgt
    have hz := congrArg (fun f : MvPolynomial (Fin n) ℚ => f.coeff a) (h _ hgt)
    simp [coeff_weightedHomogeneousComponent, mem_support_iff.mp ha] at hz
  · obtain ⟨a,ha⟩ := support_nonempty.mpr hq
    have hw := weightedHomogeneousComponent_isWeightedHomogeneous (w := w) d p
    rw [ht] at hw
    have he := hw (mem_support_iff.mp ha)
    have hc := mem_support_iff.mp ha
    rw [← ht, coeff_weightedHomogeneousComponent, ite_eq_left he] at hc
    rw [← he]
    exact Finset.le_sup (f := fun a => (Finsupp.weight w a : WithBot ℤ)) (mem_support_iff.mpr hc)

end QS.Cert.Place
