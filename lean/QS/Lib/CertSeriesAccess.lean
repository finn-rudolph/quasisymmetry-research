module

public import QS.Lib.CertSeriesOperations

public section
namespace QS.Cert.Place

variable {F : Type} [Field F] [CharZero F]

theorem Window.bound_le_cut (w : Window) : w.bound.topValue ≤ w.cut.topValue := by
  simp [Window.bound]

theorem Window.bound_le_mem {w : Window} (hw : w.Good) {t : ℤ × Poly} (ht : t ∈ w.terms) :
    w.bound.topValue ≤ (t.1 : WithTop ℤ) := by
  cases w with | mk ts cut =>
   cases ts with
   | nil => simp at ht
   | cons a ts =>
     change t ∈ a::ts at ht
     change (Order.lower (some a.1) cut).topValue ≤ _
     rw [lower_topValue]
     apply (min_le_left ..).trans
     rcases List.mem_cons.mp ht with rfl | ht
     · rfl
     · exact WithTop.coe_le_coe.mpr (((List.pairwise_cons.mp hw.ordered).1 _ ht).le)

theorem termsValue_zero_of (x : ℕ → F) (g : ℤ → F) (ts : Terms) (h : ∀ t ∈ ts, g t.1 = 0) :
    termsValue x g ts = 0 := by
  induction ts with
  | nil => rfl
  | cons t ts ih => simp [h _ List.mem_cons_self, ih (fun s hs => h s (.tail _ hs))]

theorem termsValue_congr (x : ℕ → F) {f g : ℤ → F} (ts : Terms) (h : ∀ t ∈ ts, f t.1 = g t.1) :
    termsValue x f ts = termsValue x g ts := by
  unfold termsValue
  congr 1
  apply List.map_congr_left
  intro t ht
  rw [h t ht]

theorem coefficient_sum (x : ℕ → F) (w : Window) (i : ℤ) :
    w.coefficient x i = termsValue x (fun j => if i=j then 1 else 0) w.terms := by
  unfold Window.coefficient termsValue
  congr 1
  apply List.map_congr_left
  rintro ⟨j,p⟩ _
  split <;> simp_all

theorem atOrder_coeff (x : ℕ → F) {w : Window} (hw : w.Good) (i : ℤ) :
    (w.atOrder i).value x = w.coefficient x i := by
  rw [coefficient_sum]
  unfold Window.atOrder
  have ho := hw.ordered
  generalize w.terms = ts at *
  induction ts with
  | nil => simp [value_zero]
  | cons t ts ih =>
    obtain ⟨j,p⟩ := t
    by_cases hij : i = j
    · subst j
      simp only [List.lookup_cons, beq_self_eq_true, ite_true, Option.getD_some, termsValue_cons, mul_one]
      rw [termsValue_zero_of, add_zero]
      intro t ht
      simp [((List.pairwise_cons.mp ho).1 _ ht).ne]
    · simp [List.lookup_cons, hij, show (i == j) = false by simpa using hij, ih (List.pairwise_cons.mp ho).2]

theorem atOrder_den {w : Window} (hw : w.Good) (i : ℤ) : 0 < (w.atOrder i).den := by
  unfold Window.atOrder
  cases h : w.terms.lookup i with
  | none => decide
  | some p =>
    obtain ⟨l,r,he,_⟩ := List.lookup_eq_some_iff.mp h
    exact (hw.entries (i,p) (by rw [he]; simp)).1

theorem dp_good {a : Window} (ha : a.Good) : a.dp.Good := by
  cases a with | mk ts cut =>
   change GoodTerms _ ts at ha
   unfold Window.dp Window.Good
   dsimp only
   induction ts with
   | nil => exact .nil _
   | cons t ts ih =>
     obtain ⟨i,p⟩ := t
     have ht := ih ha.tail
     simp only [List.filterMap_cons]
     by_cases hi : i = 0
     · simpa [hi] using ht
     · simp only [beq_iff_eq, hi, ↓reduceIte] at ht ⊢
       apply GoodTerms.cons _ _ ht
       · have h := ha.entries _ List.mem_cons_self
         refine ⟨scale_den _ h.1, ?_⟩
         have hv := h.2
         cases cut with
         | none => exact WithTop.coe_lt_top _
         | some c =>
           apply WithTop.coe_lt_coe.mpr
           have : i < c := WithTop.coe_lt_coe.mp hv
           change i-1 < c + -1
           omega
       · intro t ht
         obtain ⟨⟨j,q⟩,hj,he⟩ := List.mem_filterMap.mp ht
         split at he <;> simp_all only [reduceCtorEq, Option.some.injEq]
         subst t
         have hh := (List.pairwise_cons.mp ha.ordered).1 _ hj
         change i-1 < j-1
         exact sub_lt_sub_right hh _

theorem dp_value (x : ℕ → F) (g : ℤ → F) (a : Window) :
    termsValue x g a.dp.terms = termsValue x (fun i => (i : F)*g (i-1)) a.terms := by
  unfold Window.dp
  induction a.terms with
  | nil => rfl
  | cons t ts ih =>
    obtain ⟨i,p⟩ := t
    by_cases hi : i = 0
    · simpa [hi] using ih
    · simp [hi,value_scale, mul_comm, mul_assoc, mul_left_comm]; simpa using ih

end QS.Cert.Place
