module

public import QS.Lib.CertRegularWindow
public import QS.Lib.CertSeriesInterpreter

public section
namespace QS.Cert.Place

variable {F : Type} [Field F] [CharZero F]

@[expose] def scopedLetters (n : ℕ) (x : ℕ → F) (j : ℕ) := if j < n then x j else 0

theorem value_scoped {n : ℕ} {p : Poly} (hp : p.valid n = true) (x : ℕ → F) :
    p.value (scopedLetters n x) = p.value x := by
  unfold Poly.value
  rw [Branch.inScope_value (Bool.and_eq_true_iff.mp hp).2 x _ (fun i hi => by simp [scopedLetters,hi])]

theorem scoped_pairs {n : ℕ} {ps : Pairs} (hp : pairsValid n ps = true) (x : ℕ → F)
    (hx : ∀ ij ∈ ps, x ij.1 * x ij.2 = 1) : ∀ ij ∈ ps, scopedLetters n x ij.1 * scopedLetters n x ij.2 = 1 := by
  intro ij hij
  have hh := List.all_eq_true.mp (Bool.and_eq_true_iff.mp hp).1
  have h₁ := of_decide_eq_true (hh ij.1 (List.mem_flatMap.mpr ⟨ij,hij,by simp⟩))
  have h₂ := of_decide_eq_true (hh ij.2 (List.mem_flatMap.mpr ⟨ij,hij,by simp⟩))
  simp [scopedLetters,h₁,h₂,hx ij hij]

theorem read_scoped {n : ℕ} {ps : Pairs} (hp : pairsValid n ps = true) (x : ℕ → F) (T : F)
    (hx : ∀ ij ∈ ps, x ij.1 * x ij.2 = 1) {data w : Window} (hd : data.cut = none)
    (h : data.read n ps = some w) : ExactModel (scopedLetters n x) T w (data.specialize x T) := by
  obtain ⟨hg,hc,he⟩ := read_spec (scopedLetters n x) hp (scoped_pairs hp x hx) h
  refine ⟨hg,hc.trans hd,(he (fun i => T^i)).trans ?_⟩
  simp only [Window.read, Option.bind_eq_bind, Option.bind_eq_some_iff, Branch.requireB_some,
    List.all_eq_true, Option.pure_def, Option.some.injEq, exists_const] at h
  unfold termsValue Window.specialize
  apply congrArg List.sum
  apply List.map_congr_left
  intro t ht
  rw [value_scoped (Bool.and_eq_true_iff.mp (h.1 _ ht)).2]

variable [Algebra ℂ F]

@[expose] noncomputable def regularSemantics {n : ℕ} {ps : Pairs} {ds : List (Option Poly)}
    (hp : pairsValid n ps = true) (hlen : ds.length = n)
    (hd : ∀ u ∈ ds, u.elim true (Poly.valid n) = true) (x : ℕ → F) (T : F)
    (hx : ∀ ij ∈ ps, x ij.1 * x ij.2 = 1) (hT : T ≠ 0)
    (δ : Derivation ℂ F F) (hds : ∀ j u, ds[j]? = some (some u) → δ (x j) = u.value x) :
    WindowSemantics n (.regular ps ds) x T δ where
  Models := ExactModel (scopedLetters n x) T
  parameter := by simpa [value_one] using ExactModel.single (scopedLetters n x) T 1 (p := .one) (by decide)
  one := by simpa [value_one] using ExactModel.single (scopedLetters n x) T 0 (p := .one) (by decide)
  constant p hv := by
    have e := qeval_reduce (scopedLetters n x) ps (pairsValid_distinct hp) (scoped_pairs hp x hx) p
    simp only [qeval_eq_value, value_scoped hv] at e
    simpa [e, Mode.pairs] using ExactModel.single (scopedLetters n x) T 0 (p := p.reduce ps) (show 0 < p.den from valid_den hv)
  neg := ExactModel.neg
  add := ExactModel.add
  mul := ExactModel.mul (pairsValid_distinct hp) (scoped_pairs hp x hx) hT
  inv ha hr h hc := by
    have hcut : _ := h
    simp only [Mode.images, Option.isNone_some, Bool.false_or, Option.isNone_iff_eq_none] at hcut
    exact ha.inv (pairsValid_distinct hp) (scoped_pairs hp x hx) hT
      (read_spec (scopedLetters n x) hp (scoped_pairs hp x hx) hr).1 hcut hc
  deriv hv ha h := by
    apply ExactModel.deriv (pairsValid_distinct hp) (scoped_pairs hp x hx) hT δ _ _ hv ha h
    · intro j hj
      have hj' : ¬ j < n := by omega
      simp [scopedLetters,hj']
    · intro j u hu
      have hv' : u.valid n = true := hd (some u) (List.mem_of_getElem? hu)
      have hj : j < n := by rw [← hlen]; exact (List.getElem?_eq_some_iff.mp hu).choose
      exact ⟨valid_den hv', by rw [value_scoped hv']; simpa [scopedLetters,hj] using hds _ _ hu⟩
  cut _ h := by contradiction

theorem regular_compute {c : SeriesCert} {ps : Pairs} {ds : List (Option Poly)} {x args : ℕ → F}
    {T : F} (hT : T ≠ 0) (δ : Derivation ℂ F F)
    (hpairs : ∀ ij ∈ ps, x ij.1 * x ij.2 = 1) (hds : ∀ j u, ds[j]? = some (some u) → δ (x j) = u.value x)
    (hx : ∀ i w, c.inputs[i]? = some w → args i = w.specialize x T)
    (hv : c.speed.value x args T δ = δ T) {w : Window} (hw : c.compute (.regular ps ds) = some w) :
    ExactModel (scopedLetters c.arity x) T w (c.residual.value x args T δ) := by
  simp only [SeriesCert.compute, Mode.pairs, Option.bind_eq_bind, Option.bind_eq_some_iff,
    Branch.requireB_some, exists_const, Bool.and_eq_true, beq_iff_eq, List.all_eq_true] at hw
  obtain ⟨hp,⟨⟨hlen,hd⟩,hcs⟩,xs,ht,V,hV,he⟩ := hw
  let S := regularSemantics hp hlen hd x T hpairs hT δ hds
  have hxs (i : ℕ) (a : Window) (ha : xs[i]? = some a) : S.Models a (args i) := by
    obtain ⟨u,hu,hau⟩ := collect_at ht i a ha
    rw [hx _ _ hu]
    exact read_scoped hp x T hpairs (Option.isNone_iff_eq_none.mp (hcs u (List.mem_of_getElem? hu))) hau
  have hspd := S.expand_spec (args := args) (v := none) (by simp) hxs c.speed hV
  rw [hv] at hspd
  exact S.expand_spec (by rintro _ ⟨⟩; exact hspd) hxs c.residual he

end QS.Cert.Place
