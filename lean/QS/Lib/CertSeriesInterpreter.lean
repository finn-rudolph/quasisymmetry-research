module

public import QS.Lib.CertSeriesAccess
public import QS.Lib.CertBranchEval

/-! A common induction on the expression language. Each place mode supplies its own
interpretation of a window and of the primitive arithmetic operations. -/

public section
namespace QS.Cert.Place

variable {F : Type} [Field F]

structure WindowSemantics (n : ℕ) (m : Mode) (x : ℕ → F) (z : F) (D : F → F) where
  Models : Window → F → Prop
  parameter : Models (.single 1 .one) z
  one : Models (.single 0 .one) 1
  constant : ∀ p : Poly, p.valid n = true → Models (.single 0 (p.reduce m.pairs)) (p.value x)
  neg : ∀ {a f}, Models a f → Models a.neg (-f)
  add : ∀ {a b f g}, Models a f → Models b g → Models (a.add b) (f+g)
  mul : ∀ {a b w f g}, Models a f → Models b g → a.mul m.pairs b = some w → Models w (f*g)
  inv : ∀ {a f data ans w}, Models a f → Window.read n m.pairs data = some ans →
    (m.images.isNone || ans.cut.isNone) = true → a.reciprocal m.pairs ans = some w → Models w f⁻¹
  deriv : ∀ {v a f w}, Models v (D z) → Models a f →
    Window.derivative m.pairs m.images v a = some w → Models w (D f)
  cut : ∀ {a f}, Models a f → m.images.isNone = true → ∀ p, Models (a.truncate (some p)) f

namespace WindowSemantics
variable {n : ℕ} {m : Mode} {x : ℕ → F} {z : F} {D : F → F} (s : WindowSemantics n m x z D)

theorem pow {a f} (ha : s.Models a f) {k : ℕ} {w : Window} (hw : a.pow m.pairs k = some w) :
    s.Models w (f ^ k) := by
  induction k generalizing w with
  | zero => simp [Window.pow] at hw; subst w; simpa using s.one
  | succ k ih =>
    simp only [Window.pow, Option.bind_eq_bind, Option.bind_eq_some_iff] at hw
    obtain ⟨u,hu,hw⟩ := hw
    simpa [pow_succ] using s.mul (ih hu) ha hw

private theorem iterateFold {G : Type} (P : Window → G → Prop) (step : Window → Option Window)
    (op : G → G) (ls : List ℕ) {a w : Window} {f : G} (ha : P a f)
    (hstep : ∀ {a f b}, P a f → step a = some b → P b (op f))
    (hw : ls.foldlM (fun b _ => step b) a = some w) : P w (op^[ls.length] f) := by
  induction ls generalizing a f with
  | nil => simp at hw; subst w; simpa using ha
  | cons j ls ih =>
    simp only [List.foldlM_cons, Option.bind_eq_bind, Option.bind_eq_some_iff] at hw
    obtain ⟨b,hb,ht⟩ := hw
    exact ih (hstep ha hb) ht

theorem expand_spec {xs : List Window} {v : Option Window} {args : ℕ → F}
    (hv : ∀ w, v = some w → s.Models w (D z))
    (hx : ∀ (i : ℕ) w, xs[i]? = some w → s.Models w (args i))
    (e : Expr) {w : Window} (h : expand n m xs v e = some w) : s.Models w (e.value x args z D) := by
  induction e generalizing w with
  | input i => exact hx i w h
  | parameter => simp [expand] at h; subst w; exact s.parameter
  | coeff p =>
    simp only [expand, Option.bind_eq_bind, Option.bind_eq_some_iff, Branch.requireB_some,
      Option.pure_def, Option.some.injEq, exists_const] at h
    obtain ⟨hp,rfl⟩ := h
    exact s.constant p hp
  | neg a ih =>
    simp only [expand, Option.bind_eq_bind, Option.bind_eq_some_iff, Option.pure_def, Option.some.injEq] at h
    obtain ⟨_,ha,rfl⟩ := h
    exact s.neg (ih ha)
  | add a b ia ib =>
    simp only [expand, Option.bind_eq_bind, Option.bind_eq_some_iff, Option.pure_def, Option.some.injEq] at h
    obtain ⟨_,ha,_,hb,rfl⟩ := h
    exact s.add (ia ha) (ib hb)
  | mul a b ia ib =>
    simp only [expand, Option.bind_eq_bind, Option.bind_eq_some_iff] at h
    obtain ⟨_,ha,_,hb,hw⟩ := h
    exact s.mul (ia ha) (ib hb) hw
  | pow a k ia =>
    simp only [expand, Option.bind_eq_bind, Option.bind_eq_some_iff] at h
    obtain ⟨_,ha,hw⟩ := h
    exact s.pow (ia ha) hw
  | inv a data ia =>
    simp only [expand, Option.bind_eq_bind, Option.bind_eq_some_iff, Branch.requireB_some, exists_const] at h
    obtain ⟨_,hd,hg,_,ha,hw⟩ := h
    exact s.inv (ia ha) hd hg hw
  | deriv a ia =>
    simp only [expand, Option.bind_eq_bind, Option.bind_eq_some_iff] at h
    obtain ⟨_,hV,_,ha,hw⟩ := h
    exact s.deriv (hv _ hV) (ia ha) hw
  | cut a p ia =>
    simp only [expand, Option.bind_eq_bind, Option.bind_eq_some_iff, Branch.requireB_some, Option.pure_def,
      Option.some.injEq, exists_const] at h
    obtain ⟨hg,_,ha,rfl⟩ := h
    exact s.cut (ia ha) hg p
  | twist minus k sigma a is ia =>
    simp only [expand, Option.bind_eq_bind, Option.bind_eq_some_iff] at h
    obtain ⟨V,hV,S,hS,A,hA,hw⟩ := h
    have hs := is hS
    have ht : s.Models (if minus then S.neg else S)
        (if minus then -sigma.value x args z D else sigma.value x args z D) := by
      cases minus <;> first | exact hs | exact s.neg hs
    apply (show (List.range k).length = k from List.length_range) ▸
      iterateFold s.Models _ _ (List.range k) (ia hA) _ hw
    intro b f B hb hB
    simp only [Option.bind_eq_bind, Option.bind_eq_some_iff, Option.pure_def, Option.some.injEq] at hB
    obtain ⟨_,hd,_,hm,rfl⟩ := hB
    exact s.add (s.deriv (hv _ hV) hb hd) (s.mul ht hb hm)

end WindowSemantics

theorem collect_at {α β : Type} {f : α → Option β} {as : List α} {bs : List β}
    (hc : Branch.collect f as = some bs) (i : ℕ) (b : β) (hb : bs[i]? = some b) :
    ∃ a, as[i]? = some a ∧ f a = some b := by
  induction as generalizing bs i with
  | nil => simp [Branch.collect] at hc; simp [hc] at hb
  | cons a as ih =>
    simp only [Branch.collect, Option.bind_eq_bind, Option.bind_eq_some_iff, Option.pure_def, Option.some.injEq] at hc
    obtain ⟨u,hu,bs,ht,rfl⟩ := hc
    cases i with
    | zero => simp at hb; simp [← hb, hu]
    | succ i => exact ih ht i hb

end QS.Cert.Place
