module

public import QS.Defs.CertPlaceMeaning
public import QS.Lib.CertPlaceArithmetic
public import QS.Lib.CertPlaceResidue
import Mathlib.Tactic.Ring

/-! Inserting and combining sparse coefficients preserves strict order, the prescribed
range, and evaluation against any function of the exponent. -/

public section
namespace QS.Cert.Place

@[expose] def Order.topValue : Order → WithTop ℤ
  | none => ⊤
  | some i => i

@[simp] theorem below_iff (i : ℤ) (p : Order) :
    Order.below i p = true ↔ (i : WithTop ℤ) < p.topValue := by cases p <;> simp [Order.below, Order.topValue]

@[simp] theorem atMost_iff (p q : Order) :
    Order.atMost p q = true ↔ p.topValue ≤ q.topValue := by cases p <;> cases q <;> simp [Order.atMost, Order.topValue]

@[simp] theorem lower_topValue (p q : Order) :
    (p.lower q).topValue = min p.topValue q.topValue := by
  cases p <;> cases q <;> simp [Order.lower, Order.topValue, WithTop.coe_min]

@[simp] theorem plus_topValue (p q : Order) :
    (p.plus q).topValue = p.topValue + q.topValue := by
  cases p <;> cases q <;> simp [Order.plus, Order.topValue]

theorem below_forall {i : ℤ} {p : Order} : (∀ b ∈ p, i < b) ↔ (i : WithTop ℤ) < p.topValue := by
  cases p <;> simp [Order.topValue]

@[expose] def Terms.ordered (ts : Terms) : Prop := ts.Pairwise (fun a b => a.1 < b.1)

structure GoodTerms (P : ℤ → Prop) (ts : Terms) : Prop where
  ordered : Terms.ordered ts
  entries : ∀ t ∈ ts, 0 < t.2.den ∧ P t.1

@[expose] def Window.Good (w : Window) := GoodTerms (fun i => (i : WithTop ℤ) < w.cut.topValue) w.terms

theorem GoodTerms.nil (P : ℤ → Prop) : GoodTerms P [] := ⟨.nil, by simp⟩

theorem GoodTerms.cons {P : ℤ → Prop} {t : ℤ × Poly} {ts : Terms}
    (hv : 0 < t.2.den ∧ P t.1) (ho : ∀ s ∈ ts, t.1 < s.1) (ht : GoodTerms P ts) :
    GoodTerms P (t::ts) := ⟨.cons ho ht.ordered, List.forall_mem_cons.mpr ⟨hv, ht.entries⟩⟩

theorem GoodTerms.tail {P : ℤ → Prop} {t : ℤ × Poly} {ts : Terms} (h : GoodTerms P (t::ts)) :
    GoodTerms P ts := ⟨(List.pairwise_cons.mp h.ordered).2, fun s hs => h.entries s (.tail _ hs)⟩

theorem GoodTerms.weaken {P Q : ℤ → Prop} {ts : Terms} (h : GoodTerms P ts)
    (hq : ∀ i, P i → Q i) : GoodTerms Q ts :=
  ⟨h.ordered, fun s hs => (h.entries s hs).imp_right (hq _)⟩

theorem GoodTerms.filter {P : ℤ → Prop} {ts : Terms} (h : GoodTerms P ts) (q : ℤ → Bool) :
    GoodTerms (fun i => P i ∧ q i = true) (ts.filter (fun t => q t.1)) := by
  refine ⟨h.ordered.filter _, fun t ht => ?_⟩
  obtain ⟨hm,hq⟩ := List.mem_filter.mp ht
  exact ⟨(h.entries _ hm).1, (h.entries _ hm).2, hq⟩

private theorem insert_orders {i : ℤ} {p : Poly} {ts : Terms} {a : ℤ × Poly}
    (h : a ∈ insertTerm i p ts) : a.1 = i ∨ ∃ t ∈ ts, a.1 = t.1 := by
  induction ts with
  | nil =>
    simp only [insertTerm] at h
    split at h <;> simp_all
  | cons t ts ih =>
    obtain ⟨j,q⟩ := t
    simp only [insertTerm] at h
    split at h
    · exact Or.inr ⟨a,h,rfl⟩
    split at h
    · rcases List.mem_cons.mp h with rfl | ht
      · exact Or.inl rfl
      · exact Or.inr ⟨a,ht,rfl⟩
    split at h
    · split at h
      · exact Or.inr ⟨a,.tail _ h,rfl⟩
      · rcases List.mem_cons.mp h with rfl | ht
        · exact Or.inl rfl
        · exact Or.inr ⟨a,.tail _ ht,rfl⟩
    · rcases List.mem_cons.mp h with rfl | ht
      · exact Or.inr ⟨_,List.mem_cons_self,rfl⟩
      · exact (ih ht).imp_right (fun ⟨t,ht,he⟩ => ⟨t,.tail _ ht,he⟩)

theorem GoodTerms.insert {P : ℤ → Prop} {ts : Terms} (h : GoodTerms P ts) {i : ℤ} {p : Poly}
    (hp : 0 < p.den) (hi : P i) : GoodTerms P (insertTerm i p ts) := by
  induction ts with
  | nil =>
    simp only [insertTerm]
    split
    · exact .nil P
    · exact .cons ⟨hp,hi⟩ (by simp) (.nil P)
  | cons t ts ih =>
    obtain ⟨j,q⟩ := t
    have hq := h.entries _ List.mem_cons_self
    have ho := (List.pairwise_cons.mp h.ordered).1
    simp only [insertTerm]
    split
    · exact h
    split
    next hij =>
      apply GoodTerms.cons ⟨hp,hi⟩ _ h
      exact List.forall_mem_cons.mpr ⟨hij, fun t ht => lt_trans hij (ho t ht)⟩
    split
    next he =>
      have he' : i = j := beq_iff_eq.mp he
      split
      · exact h.tail
      · exact .cons ⟨add_den hp hq.1,hi⟩ (he' ▸ ho) h.tail
    next he =>
      refine .cons hq (fun t ht => ?_) (ih h.tail)
      rcases insert_orders ht with ht | ⟨s,hs,he'⟩
      · have hij : i ≠ j := by simpa using he
        change j < t.1
        omega
      · simpa [he'] using ho s hs

variable {F : Type*} [Field F] [CharZero F]

@[expose] noncomputable def termsValue (x : ℕ → F) (g : ℤ → F) (ts : Terms) : F :=
  (ts.map fun t => t.2.value x * g t.1).sum

@[simp] theorem termsValue_nil (x : ℕ → F) (g : ℤ → F) : termsValue x g [] = 0 := rfl
@[simp] theorem termsValue_cons (x : ℕ → F) (g : ℤ → F) (t : ℤ × Poly) (ts : Terms) :
    termsValue x g (t::ts) = t.2.value x * g t.1 + termsValue x g ts := rfl

theorem add_value {p q : Poly} (hp : 0 < p.den) (hq : 0 < q.den) (x : ℕ → F) :
    (p.add q).value x = p.value x + q.value x := by simpa only [qeval_eq_value] using qeval_add x hp hq

theorem empty_value {p : Poly} (h : p.num.isEmpty = true) (x : ℕ → F) : p.value x = 0 := by
  simp [Poly.value, List.isEmpty_iff.mp h]

theorem insert_value (x : ℕ → F) (g : ℤ → F) {p : Poly} (hp : 0 < p.den) (i : ℤ) (ts : Terms)
    (hd : ∀ t ∈ ts, 0 < t.2.den) :
    termsValue x g (insertTerm i p ts) = p.value x * g i + termsValue x g ts := by
  induction ts with
  | nil =>
    simp only [insertTerm]
    split
    next h => simp [empty_value h]
    next => simp
  | cons t ts ih =>
    obtain ⟨j,q⟩ := t
    have hq := hd _ List.mem_cons_self
    have hr := ih (fun t ht => hd t (.tail _ ht))
    simp only [insertTerm]
    split
    next h => simp [empty_value h]
    split
    · rfl
    split
    next h =>
      obtain rfl : i = j := beq_iff_eq.mp h
      split
      next hz =>
        have he := empty_value hz x
        rw [add_value hp hq] at he
        simp only [termsValue_cons]
        linear_combination -(g i)*he
      next => simp [add_value hp hq, add_mul, add_assoc]
    next => simp [hr, add_left_comm]

theorem termsValue_filter (x : ℕ → F) (g : ℤ → F) (q : ℤ → Bool) (ts : Terms)
    (hg : ∀ i, q i = false → g i = 0) :
    termsValue x g (ts.filter (fun t => q t.1)) = termsValue x g ts := by
  induction ts with
  | nil => rfl
  | cons t ts ih =>
    cases h : q t.1
    · simp [h, ih, hg _ h]
    · simp [h, ih]

end QS.Cert.Place
