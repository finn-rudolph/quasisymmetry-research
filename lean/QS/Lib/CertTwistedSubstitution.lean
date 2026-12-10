module

public import QS.Lib.CertPlaceArithmetic
public import QS.Defs.CertTwisted
import QS.Lib.CertChart
import Mathlib.Algebra.BigOperators.Ring.List
import Mathlib.Tactic.Ring

/-! Checked substitution in an arbitrary rational algebra with declared inverse pairs. -/

public section
namespace QS.Cert.Place

theorem termsFit_spec {limit lo : ℕ} {p : CPoly} (h : Branch.termsFit limit lo p = true) :
    ∀ t ∈ p, lo ≤ t.2 ∧ t.2 < limit ∧ t.1 ≠ 0 := by
  induction p generalizing lo with
  | nil => simp
  | cons a p ih =>
    cases a with | mk c m =>
     simp only [Branch.termsFit, Bool.and_eq_true, Bool.not_eq_true', Nat.ble_eq, Nat.blt_eq] at h
     intro t ht
     rcases List.mem_cons.mp ht with rfl | ht
     · exact ⟨h.1.1.2, h.1.2, fun h0 => by change c = 0 at h0; subst c; simp [intIsZero] at h⟩
     · obtain ⟨hl,hu,hc⟩ := ih h.2 t ht
       exact ⟨by have := h.1.1.2; omega, hu, hc⟩

variable {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A)
variable {ps : Pairs} (hd : ∀ ij ∈ ps, ij.1 ≠ ij.2) (hx : ∀ ij ∈ ps, x ij.1 * x ij.2 = 1)

include hd hx in
theorem times_spec {q a r : Poly} (hq : 0 < q.den) (ha : 0 < a.den) {k : ℕ}
    (h : q.times ps k a = some r) : 0 < r.den ∧ r.qeval x = a.qeval x * q.qeval x ^ k := by
  induction k generalizing a with
  | zero => simp [Poly.times] at h; subst r; simp [ha]
  | succ k ih =>
    simp only [Poly.times, Option.bind_eq_bind, Option.bind_eq_some_iff] at h
    obtain ⟨b,hm,ht⟩ := h
    obtain ⟨hb,eb⟩ := mul_spec x hd hx ha hq hm
    obtain ⟨hr,er⟩ := ih hb ht
    exact ⟨hr, by rw [er, eb, pow_succ]; ring⟩

private theorem pairUp_spec (qs : List Poly) (h : ∀ q ∈ qs, 0 < q.den) :
    (∀ q ∈ Poly.pairUp qs, 0 < q.den) ∧
    ((Poly.pairUp qs).map (Poly.qeval x)).sum = (qs.map (Poly.qeval x)).sum := by
  induction qs using Poly.pairUp.induct with
  | case1 p q qs ih =>
    have hp := h p (by simp)
    have hq := h q (by simp)
    obtain ⟨ht,et⟩ := ih (fun a ha => h a (by simp [ha]))
    simp [Poly.pairUp, add_den hp hq, qeval_add x hp hq, et, add_assoc]
    exact ht
  | case2 => simpa [Poly.pairUp] using h

theorem sumRounds_spec (k : ℕ) (qs : List Poly) (h : ∀ q ∈ qs, 0 < q.den) :
    0 < (Poly.sumRounds k qs).den ∧
    (Poly.sumRounds k qs).qeval x = (qs.map (Poly.qeval x)).sum := by
  induction k generalizing qs with
  | zero =>
    simp only [Poly.sumRounds]
    induction qs with
    | nil => exact ⟨by decide, by simp⟩
    | cons a qs ih =>
      obtain ⟨hp,ep⟩ := ih (fun q hq => h q (by simp [hq]))
      have ha := h a List.mem_cons_self
      exact ⟨add_den ha hp, by simp [qeval_add x ha hp, ep]⟩
  | succ k ih =>
    match qs with
    | [] => exact ⟨by change 0 < 1; decide, by simp [Poly.sumRounds]⟩
    | [p] => simp [Poly.sumRounds, h p (by simp)]
    | p :: q :: qs =>
      obtain ⟨hv, he⟩ := pairUp_spec x _ h
      exact (ih _ hv).imp_right (fun e => e.trans he)

include hd hx in
private theorem imageProduct {img : ℕ → Poly} (hi : ∀ j, 0 < (img j).den) (m : ℕ)
    (js : List ℕ) (a r : Poly) (ha : 0 < a.den)
    (h : js.foldlM (fun acc j => (img j).times ps (digit m j) acc) a = some r) :
    0 < r.den ∧ r.qeval x = a.qeval x * (js.map fun j => (img j).qeval x ^ digit m j).prod := by
  induction js generalizing a with
  | nil => simp at h; subst r; simp [ha]
  | cons j js ih =>
    simp only [List.foldlM_cons, Option.bind_eq_bind, Option.bind_eq_some_iff] at h
    obtain ⟨b, hb, hr⟩ := h
    obtain ⟨hb', eb⟩ := times_spec x hd hx (hi j) ha hb
    obtain ⟨hr', er⟩ := ih b hb' hr
    exact ⟨hr', by simp [er, eb, mul_assoc]⟩

theorem collect_map_spec {α β : Type} {γ : Type*} {f : α → Option β} {as : List α} {bs : List β}
    (h : Branch.collect f as = some bs) (g : β → γ) (v : α → γ)
    (hg : ∀ a ∈ as, ∀ b, f a = some b → g b = v a) : bs.map g = as.map v := by
  induction as generalizing bs with
  | nil => simp [Branch.collect] at h; simp [h]
  | cons a as ih =>
    simp only [Branch.collect, Option.bind_eq_bind, Option.bind_eq_some_iff, Option.pure_def,
      Option.some.injEq] at h
    obtain ⟨b, hb, bs, ht, rfl⟩ := h
    simp [hg a (by simp) b hb, ih ht (fun c hc => hg c (.tail _ hc))]

include hd hx in
theorem substitute_spec {n : ℕ} {img : ℕ → Poly} (hi : ∀ j, 0 < (img j).den) {p r : Poly}
    (hp : p.valid n = true) (h : p.substitute n ps img = some r) :
    0 < r.den ∧ r.qeval x = p.qeval (fun j => (img j).qeval x) := by
  simp only [Poly.valid, Bool.and_eq_true, decide_eq_true_eq] at hp
  simp only [Poly.substitute, Option.bind_eq_bind, Option.bind_eq_some_iff, Option.pure_def,
    Option.some.injEq] at h
  obtain ⟨ts, ht, rfl⟩ := h
  let v := fun t : ℤ × ℕ => algebraMap ℚ A (1 / (p.den : ℚ)) *
    (t.1 * mono (fun j => (img j).qeval x) t.2)
  have step (t : ℤ × ℕ) (ht' : t ∈ p.num) (a : Poly)
      (ha : (List.range n).foldlM (fun b j => (img j).times ps (digit t.2 j) b)
          (Poly.mk [(t.1,0)] p.den) = some a) : 0 < a.den ∧ a.qeval x = v t := by
    obtain ⟨hpos, he⟩ := imageProduct x hd hx hi t.2 _ (Poly.mk [(t.1,0)] p.den) _ hp.1 ha
    refine ⟨hpos, ?_⟩
    have hm := (termsFit_spec hp.2 t ht').2.1
    rw [he]
    simp [v, Poly.qeval, mono_zero, mono_eq_prod_of_lt _ hm, ← List.prod_toFinset _ List.nodup_range,
      mul_assoc]
    rw [show (List.range n).toFinset = Finset.range n by ext; simp]
  have hpos (a : Poly) (ha : a ∈ ts) : 0 < a.den := by
    obtain ⟨t,hm,he⟩ := Branch.collect_mem ht ha
    exact (step t hm a he).1
  obtain ⟨hv,he⟩ := sumRounds_spec x ts.length ts hpos
  refine ⟨hv, he.trans ?_⟩
  rw [collect_map_spec ht _ v (fun t hm a he => (step t hm a he).2)]
  exact List.sum_map_mul_left ..

end QS.Cert.Place
