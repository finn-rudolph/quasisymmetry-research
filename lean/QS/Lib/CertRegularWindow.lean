module

public import QS.Lib.CertSeriesAccess
public import QS.Lib.CertRegularDerivative
import Mathlib.Tactic.Ring

public section
namespace QS.Cert.Place

variable {F : Type} [Field F] [CharZero F]

@[expose] def ExactModel (x : ℕ → F) (T : F) (w : Window) (f : F) :=
  w.Good ∧ w.cut = none ∧ w.specialize x T = f

theorem specialize_terms (x : ℕ → F) (T : F) (w : Window) :
    w.specialize x T = termsValue x (fun i => T^i) w.terms := rfl

theorem ExactModel.single (x : ℕ → F) (T : F) (i : ℤ) {p : Poly} (hp : 0 < p.den) :
    ExactModel x T (.single i p) (p.value x * T^i) :=
  ⟨single_good i hp, rfl, single_value ..⟩

theorem ExactModel.neg {x T w f} (h : ExactModel (F := F) x T w f) : ExactModel x T w.neg (-f) := by
  obtain ⟨hg,he⟩ := neg_spec x (fun i => T^i) h.1
  exact ⟨hg, h.2.1, he.trans (congrArg Neg.neg h.2.2)⟩

theorem ExactModel.add {x T a b f g} (ha : ExactModel (F := F) x T a f) (hb : ExactModel x T b g) :
    ExactModel x T (a.add b) (f+g) := by
  have hcut : a.cut.lower b.cut = none := by rw [ha.2.1,hb.2.1]; rfl
  obtain ⟨hg,he⟩ := add_spec x (fun i => T^i) ha.1 hb.1 (by simp [hcut,Order.below])
  exact ⟨hg,by simp [Window.add, Window.truncate, ha.2.1,hb.2.1,Order.lower],he.trans (congrArg₂ _ ha.2.2 hb.2.2)⟩

theorem termsValue_factor (x : ℕ → F) (G : ℤ → F) (s : F) (ts : Terms) :
    termsValue x (fun j => s * G j) ts = s * termsValue x G ts := by
  induction ts with
  | nil => simp
  | cons t ts ih => simp [ih, mul_add, mul_left_comm]

theorem ExactModel.mul {x T a b f g w} {ps : Pairs} (hd : ∀ ij ∈ ps, ij.1 ≠ ij.2)
    (hx : ∀ ij ∈ ps, x ij.1 * x ij.2 = 1) (hT : T ≠ 0)
    (ha : ExactModel (F := F) x T a f) (hb : ExactModel x T b g) (hm : a.mul ps b = some w) :
    ExactModel x T w (f*g) := by
  have hcut : (a.cut.plus b.bound).lower (b.cut.plus a.bound) = none := by
    rw [ha.2.1,hb.2.1]; rfl
  obtain ⟨hg,hc,he⟩ := mul_window_spec x (fun i => T^i) hd hx ha.1 hb.1 hm (by simp [hcut,Order.below])
  refine ⟨hg,hc.trans hcut,he.trans ?_⟩
  simp_rw [zpow_add₀ hT]
  simp_rw [termsValue_factor]
  have hfun : (fun i : ℤ => T^i * termsValue x (fun j => T^j) b.terms) = (fun i : ℤ => termsValue x (fun j => T^j) b.terms * T^i) := funext (fun _ => mul_comm ..)
  rw [hfun]
  rw [termsValue_factor, mul_comm]
  exact congrArg₂ _ ha.2.2 hb.2.2

theorem bound_exact_empty {w : Window} (hw : w.Good) (h : (⊤ : WithTop ℤ) ≤ w.bound.topValue) :
    w.terms = [] := by
  apply List.eq_nil_iff_forall_not_mem.mpr
  intro t ht
  exact (WithTop.coe_lt_top t.1).not_ge (h.trans (Window.bound_le_mem hw ht))

theorem ExactModel.inv {x T a f ans w} {ps : Pairs} (hd : ∀ ij ∈ ps, ij.1 ≠ ij.2)
    (hx : ∀ ij ∈ ps, x ij.1 * x ij.2 = 1) (hT : T ≠ 0) (ha : ExactModel (F := F) x T a f)
    (hg : ans.Good) (hc : ans.cut = none) (h : a.reciprocal ps ans = some w) : ExactModel x T w f⁻¹ := by
  simp only [Window.reciprocal, Option.bind_eq_bind, Option.bind_eq_some_iff,
    Branch.requireB_some, Option.pure_def, Option.some.injEq] at h
  obtain ⟨⟨v,lc⟩,_,_,_,prod,hp,_,he,rfl⟩ := h
  have hs : ExactModel x T {ans with cut := none} (ans.specialize x T) := by
    exact ⟨hg.weaken (fun _ _ => WithTop.coe_lt_top _), rfl,rfl⟩
  have hneg : ExactModel x T (.single 0 Poly.one.neg) (-1) := by
    simpa [value_neg,value_one] using ExactModel.single x T 0 (p := Poly.one.neg) (by decide)
  have herr := (ha.mul hd hx hT hs hp).add hneg
  have hcut := (atMost_iff ..).mp he
  rw [hc] at hcut
  have ht := bound_exact_empty herr.1 hcut
  have hz := herr.2.2
  simp only [Window.specialize,ht,List.map_nil,List.sum_nil] at hz
  have hone : f * ans.specialize x T = 1 := by unfold Window.specialize; linear_combination -hz
  exact ⟨hg,hc, inv_eq_of_mul_eq_one_right hone |>.symm⟩

variable [Algebra ℂ F]

theorem specialize_derivative (δ : Derivation ℂ F F) (x : ℕ → F) (T : F) (w : Window) :
    δ (w.specialize x T) =
      w.dp.specialize x T * δ T + (w.terms.map fun t => δ (t.2.value x) * T^t.1).sum := by
  rw [specialize_terms x T w.dp, dp_value]
  unfold Window.specialize
  induction w.terms with
  | nil => simp
  | cons t ts ih =>
    simp only [List.map_cons, List.sum_cons, termsValue_cons, map_add, ih, δ.leibniz, δ.leibniz_zpow,
      zsmul_eq_mul, smul_eq_mul]
    ring

theorem ExactModel.deriv {x T a f v w} {ps : Pairs} {ds : List (Option Poly)}
    (hd : ∀ ij ∈ ps, ij.1 ≠ ij.2) (hx : ∀ ij ∈ ps, x ij.1 * x ij.2 = 1) (hT : T ≠ 0)
    (δ : Derivation ℂ F F) (hdx : ∀ j ≥ ds.length, δ (x j) = 0)
    (hds : ∀ j u, ds[j]? = some (some u) → 0 < u.den ∧ δ (x j) = u.value x)
    (hv : ExactModel x T v (δ T)) (ha : ExactModel x T a f)
    (h : Window.derivative ps (some ds) v a = some w) : ExactModel x T w (δ f) := by
  simp only [Window.derivative, Option.bind_eq_bind, Option.bind_eq_some_iff, Option.pure_def, Option.some.injEq] at h
  obtain ⟨main,hm,ts,ht,rfl⟩ := h
  have hdp : ExactModel x T a.dp (a.dp.specialize x T) :=
    ⟨dp_good ha.1,by simp [Window.dp, ha.2.1, Order.plus],rfl⟩
  have hmain := hdp.mul hd hx hT hv hm
  rw [← ha.2.2, specialize_derivative]
  apply hmain.add
  suffices H : ∀ (ls : Terms) (qs : Terms),
      (∀ t ∈ ls, 0 < t.2.den) →
      ls.foldrM (fun t acc => do return insertTerm t.1 (← coeffDerivative ps ds t.2) acc) [] = some qs →
      GoodTerms (fun i => (i : WithTop ℤ) < a.cut.topValue) qs ∧
      termsValue x (fun i => T^i) qs = (ls.map fun t => δ (t.2.value x) * T^t.1).sum by
    obtain ⟨hg,he⟩ := H _ _ (fun t hm => (ha.1.entries t hm).1) ht
    exact ⟨hg,ha.2.1,he⟩
  intro ls
  induction ls with
  | nil => intro qs _ h; simp at h; subst qs; exact ⟨.nil _,rfl⟩
  | cons t ls ih =>
    intro qs hl hq
    simp only [List.foldrM_cons, Option.bind_eq_bind, Option.bind_eq_some_iff, Option.pure_def, Option.some.injEq] at hq
    obtain ⟨us,hu,q,hq,rfl⟩ := hq
    obtain ⟨hg,he⟩ := ih _ (fun t hm => hl t (.tail _ hm)) hu
    obtain ⟨hq',eq⟩ := coeffDerivative_spec δ x hd hx hdx hds (hl t List.mem_cons_self) hq
    exact ⟨hg.insert hq' (by simp [ha.2.1, Order.topValue]), by
      rw [insert_value _ _ hq' _ _ (fun t hm => (hg.entries t hm).1), he, eq]; rfl⟩

end QS.Cert.Place
