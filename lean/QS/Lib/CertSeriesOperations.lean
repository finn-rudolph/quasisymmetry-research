module

public import QS.Lib.CertSeriesTerms
import QS.Lib.CertBranchEval
import Mathlib.Tactic.Ring

/-! Window operations as sums against a test function supported below the output cut. -/

public section
namespace QS.Cert.Place

variable {F : Type} [Field F] [CharZero F]

theorem valid_den {n : ℕ} {p : Poly} (h : p.valid n = true) : 0 < p.den :=
  of_decide_eq_true (Bool.and_eq_true_iff.mp h).1

theorem value_one (x : ℕ → F) : Poly.one.value x = 1 := by simp [Poly.one, Poly.value]
theorem value_zero (x : ℕ → F) : Poly.zero.value x = 0 := by simp [Poly.zero, Poly.value]
theorem value_neg (x : ℕ → F) (p : Poly) : p.neg.value x = -p.value x := by
  simpa only [qeval_eq_value] using qeval_neg x p

theorem value_scale (x : ℕ → F) (k : ℤ) (p : Poly) :
    (p.scale k).value x = k * p.value x := by
  by_cases h : k = 0
  · simp [Poly.scale, h, value_zero]
  · unfold Poly.value
    rw [eval_scale_num]
    simp [Poly.scale,h,mul_div_assoc]

theorem scale_den (k : ℤ) {p : Poly} (h : 0 < p.den) : 0 < (p.scale k).den := by
  unfold Poly.scale
  split
  · decide
  · exact h

theorem foldInsert_spec {α : Type} (ts : List α) (ord : α → ℤ) (poly : α → Poly)
    {P : ℤ → Prop} (h : ∀ t ∈ ts, 0 < (poly t).den ∧ P (ord t)) (acc : Terms) (ha : GoodTerms P acc)
    (x : ℕ → F) (g : ℤ → F) :
    let out := ts.foldr (fun t b => insertTerm (ord t) (poly t) b) acc
    GoodTerms P out ∧ termsValue x g out =
      (ts.map fun t => (poly t).value x * g (ord t)).sum + termsValue x g acc := by
  induction ts with
  | nil => simp [ha]
  | cons t ts ih =>
    obtain ⟨ht,et⟩ := ih (fun u hu => h u (.tail _ hu))
    obtain ⟨hd,hp⟩ := h t List.mem_cons_self
    exact ⟨ht.insert hd hp, by simp [insert_value x g hd _ _ (fun u hu => (ht.entries u hu).1), et, add_assoc]⟩

theorem single_good (i : ℤ) {p : Poly} (hp : 0 < p.den) : (Window.single i p).Good := by
  unfold Window.Good Window.single
  split
  · exact .nil _
  · exact .cons ⟨hp,WithTop.coe_lt_top _⟩ (by simp) (.nil _)

theorem single_value (x : ℕ → F) (g : ℤ → F) (i : ℤ) (p : Poly) :
    termsValue x g (Window.single i p).terms = p.value x * g i := by
  unfold Window.single
  split <;> simp_all [empty_value]

theorem truncate_good {a : Window} (ha : a.Good) (p : Order) : (a.truncate p).Good := by
  exact (ha.filter (fun i => Order.below i p)).weaken (fun i ⟨h,h'⟩ => by
    simpa [Window.truncate] using lt_min h ((below_iff _ _).mp h'))

theorem neg_spec (x : ℕ → F) (g : ℤ → F) {a : Window} (ha : a.Good) :
    a.neg.Good ∧ termsValue x g a.neg.terms = -termsValue x g a.terms := by
  refine ⟨⟨?_,?_⟩, ?_⟩
  · exact List.pairwise_map.mpr ha.ordered
  · intro t ht
    obtain ⟨u,hu,rfl⟩ := List.mem_map.mp ht
    exact ha.entries u hu
  · unfold Window.neg
    induction a.terms with
    | nil => simp
    | cons t ts ih => simp [value_neg, ih, add_comm]

theorem add_spec (x : ℕ → F) (g : ℤ → F) {a b : Window} (ha : a.Good) (hb : b.Good)
    (hg : ∀ i, Order.below i (a.cut.lower b.cut) = false → g i = 0) :
    (a.add b).Good ∧ termsValue x g (a.add b).terms = termsValue x g a.terms + termsValue x g b.terms := by
  let P := fun _ : ℤ => True
  have ht := foldInsert_spec a.terms Prod.fst Prod.snd (P := P)
    (fun t ht => ⟨(ha.entries t ht).1,trivial⟩) b.terms (hb.weaken (fun _ _ => trivial)) x g
  obtain ⟨hv,he⟩ := ht
  refine ⟨?_,?_⟩
  · exact (hv.filter (fun i => Order.below i (a.cut.lower b.cut))).weaken (fun i h => by
      simpa [Window.add, Window.truncate] using (below_iff _ _).mp h.2)
  · simp only [Window.add, Window.truncate, termsValue_filter _ _ _ _ hg]
    exact he

theorem read_spec (x : ℕ → F) {n : ℕ} {ps : Pairs} (hp : pairsValid n ps = true)
    (hx : ∀ ij ∈ ps, x ij.1 * x ij.2 = 1) {a w : Window} (hw : a.read n ps = some w) :
    w.Good ∧ w.cut = a.cut ∧ ∀ g, termsValue x g w.terms = termsValue x g a.terms := by
  simp only [Window.read, Option.bind_eq_bind, Option.bind_eq_some_iff, Branch.requireB_some,
    Option.pure_def, Option.some.injEq, exists_const, List.all_eq_true] at hw
  obtain ⟨ht,rfl⟩ := hw
  have h (t : ℤ × Poly) (hm : t ∈ a.terms) := Bool.and_eq_true_iff.mp (ht t hm)
  have hs := fun g => foldInsert_spec a.terms Prod.fst (fun t => t.2.reduce ps)
    (P := fun i => (i : WithTop ℤ) < a.cut.topValue)
    (fun t hm => ⟨show 0 < t.2.den from valid_den (h t hm).2,(below_iff _ _).mp (h t hm).1⟩) [] (.nil _) x g
  refine ⟨(hs (fun _ => 0)).1,rfl,fun g => ?_⟩
  rw [(hs g).2, termsValue_nil, add_zero]
  unfold termsValue
  apply congrArg List.sum
  apply List.map_congr_left
  intro t _
  rw [← qeval_eq_value, qeval_reduce x ps (pairsValid_distinct hp) hx, qeval_eq_value]

/-- A successful monadic fold accumulates a sum while preserving an invariant. -/
theorem foldlM_sum {α β : Type} {G : Type*} [AddCommMonoid G]
    {step : β → α → Option β} {v : β → G} {term : α → G} {P : β → Prop}
    {xs : List α} {a b : β} (ha : P a) (h : xs.foldlM step a = some b)
    (hs : ∀ t ∈ xs, ∀ a b, P a → step a t = some b → P b ∧ v b = v a + term t) :
    P b ∧ v b = v a + (xs.map term).sum := by
  induction xs generalizing a with
  | nil => simp at h; subst b; simp [ha]
  | cons t ts ih =>
    simp only [List.foldlM_cons, Option.bind_eq_bind, Option.bind_eq_some_iff] at h
    obtain ⟨u,hu,hb⟩ := h
    obtain ⟨hp,ep⟩ := hs t List.mem_cons_self a u ha hu
    obtain ⟨hv,ev⟩ := ih hp hb (fun t ht => hs t (.tail _ ht))
    exact ⟨hv, by simp [ev, ep, add_assoc]⟩

theorem mul_window_spec (x : ℕ → F) (g : ℤ → F) {ps : Pairs}
    (hd : ∀ ij ∈ ps, ij.1 ≠ ij.2) (hx : ∀ ij ∈ ps, x ij.1 * x ij.2 = 1)
    {a b w : Window} (ha : a.Good) (hb : b.Good) (hm : a.mul ps b = some w)
    (hg : ∀ i, Order.below i ((a.cut.plus b.bound).lower (b.cut.plus a.bound)) = false → g i = 0) :
    w.Good ∧ w.cut = (a.cut.plus b.bound).lower (b.cut.plus a.bound) ∧
      termsValue x g w.terms = termsValue x (fun i => termsValue x (fun j => g (i+j)) b.terms) a.terms := by
  let cut := (a.cut.plus b.bound).lower (b.cut.plus a.bound)
  let P := fun i : ℤ => (i : WithTop ℤ) < cut.topValue
  simp only [Window.mul, Option.bind_eq_bind, Option.bind_eq_some_iff, Option.pure_def, Option.some.injEq] at hm
  obtain ⟨ts,hf,rfl⟩ := hm
  have outer := foldlM_sum (P := GoodTerms P) (v := termsValue x g)
    (term := fun t : ℤ × Poly => t.2.value x * termsValue x (fun j => g (t.1+j)) b.terms) (.nil _) hf
  suffices he : GoodTerms P ts ∧ termsValue x g ts = termsValue x g [] +
      termsValue x (fun i => termsValue x (fun j => g (i+j)) b.terms) a.terms from
    ⟨he.1,rfl,by simpa using he.2⟩
  apply outer
  intro t ht acc out hacc hout
  have inner := foldlM_sum (P := GoodTerms P) (v := termsValue x g)
    (term := fun u : ℤ × Poly => t.2.value x * (u.2.value x * g (t.1+u.1))) hacc hout
  change GoodTerms P out ∧ termsValue x g out = termsValue x g acc + t.2.value x * (b.terms.map _).sum
  rw [← List.sum_map_mul_left]
  apply inner
  intro u hu acc out hacc hout
  change (if !Order.below (t.1+u.1) cut then some acc else (t.2.mul ps u.2).bind fun p => some (insertTerm (t.1+u.1) p acc)) = some out at hout
  by_cases hcut : Order.below (t.1+u.1) cut = true
  · simp only [hcut, Bool.not_true, Bool.false_eq_true, ↓reduceIte,
      Option.bind_eq_bind, Option.bind_eq_some_iff, Option.pure_def, Option.some.injEq] at hout
    obtain ⟨p,hp,rfl⟩ := hout
    obtain ⟨hpos,he⟩ := mul_spec x hd hx (ha.entries t ht).1 (hb.entries u hu).1 hp
    simp only [qeval_eq_value] at he
    exact ⟨hacc.insert hpos ((below_iff _ _).mp hcut),
      by rw [insert_value x g hpos _ _ (fun s hs => (hacc.entries s hs).1), he]; ring⟩
  · have cutfalse := Bool.eq_false_iff.mpr hcut
    simp only [cutfalse, Bool.not_false, ↓reduceIte, Option.pure_def,
      Option.some.injEq] at hout
    subst out
    simp [hg _ cutfalse, hacc]

end QS.Cert.Place
