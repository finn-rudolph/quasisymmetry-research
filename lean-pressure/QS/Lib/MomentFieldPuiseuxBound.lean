module

public import QS.Lib.MomentFieldPuiseuxCoords
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# The order bounds of the coordinate derivations at a place over `z = ∞` (lane M222)

For `exists_puiseux_order` (`MomentFieldPuiseux`).

* `ordGe_derivOn_of_isAlgebraic` (**open**): let `ord` be an order of `K`, trivial on a subfield
  `k`, with `ord z = -1`, and `h` algebraic over `k(z)`. A derivation `d` of `F = k(z, h)` with
  `d(k) ⊆ k` and `d z = μ z`, `μ ∈ k`, does not lower the order on `F`. This is the content of
  Newton–Puiseux: at the place, `F ⊆ k̄((w^{1/e}))`, `w = 1/z`, and `d` acts on
  `Σ c_q w^q` as `Σ (d c_q - q μ c_q) w^q` with `d c_q ∈ k̄`.
* `ordGe_coordDerivs`: hence the three bounds of `exists_puiseux_order`, `∂_s, ∂_t` (with `μ = 0`)
  and `∂_z = θ/z` with `θ = z ∂_z` (`μ = 1`), at *every* place over `z = ∞` trivial on
  `ℝ(i, s, t)`.

Nothing here depends on a physical example.
-/

@[expose] public section

namespace QS.MomentField

variable {K : Type*} [Field K] [Algebra ℝ K]

/-- **Derivations do not lower the order at a place over `z = ∞`** (Newton–Puiseux; open). Let
`ord` be an order of `K` trivial on the subfield `k` with `ord z = -1`, and `h` algebraic over
`k(z)`. Let `d` be a derivation of `F = k(z, h)` with `d(k) ⊆ k` and `d z = μ z` for some `μ ∈ k`.
Then `ord (d f) ≥ ord f` for every nonzero `f ∈ F`.

Why it holds: `F` embeds over `k(z)` into the Puiseux field `k̄((w^{1/e}))`, `w = 1/z`, so that
`ord` is the `w`-adic order (Newton–Puiseux; every place of `F` over `z = ∞` is of this form, up
to a `k(z)`-conjugation). The derivation of `k̄((w^{1/e}))` acting on coefficients by the unique
extension of `d` to `k̄` and on `w^q` by `w^q ↦ -q μ w^q` (`d w = -μ w`) restricts to `d` on `F`
(uniqueness of extensions along the separable algebraic `F/k(z)`) and maps `Σ_{q ≥ q₀} c_q w^q`
to `Σ_{q ≥ q₀} (d c_q - q μ c_q) w^q`. Mathlib has no Newton–Puiseux theorem, no completion of a
valued field with derivations and no Seidenberg theorem (a derivation of a noetherian
`ℚ`-domain preserves its integral closure), which would give the bound as well: the integral
closure of `k[1/z]_{(1/z)}` in `F` is stable under `d`, hence so are its maximal ideals. -/
theorem ordGe_derivOn_of_isAlgebraic [CharZero K] {k : IntermediateField ℝ K} {z h : K}
    (halg : IsAlgebraic (IntermediateField.adjoin ℝ (insert z (k : Set K))) h)
    {ord : K → ℚ} (ho : IsOrder ord) (hk : ∀ c ∈ k, c ≠ 0 → ord c = 0) (hz : ord z = -1)
    {d : K → K} (hd : IsDerivOn (IntermediateField.adjoin ℝ (insert h (insert z (k : Set K)))) d)
    (hdk : ∀ c ∈ k, d c ∈ k) {μ : K} (hμ : μ ∈ k) (hdz : d z = μ * z) :
    ∀ f ∈ IntermediateField.adjoin ℝ (insert h (insert z (k : Set K))), f ≠ 0 →
      OrdGe ord (d f) (ord f) :=
  sorry

/-- `ℝ(i, s, t, z, h)` is `k(z, h)` for `k = ℝ(i, s, t)`. -/
theorem adjoin_five_eq {I s t z h : K} :
    IntermediateField.adjoin ℝ ({I, s, t, z, h} : Set K) =
      IntermediateField.adjoin ℝ
        (insert h (insert z (IntermediateField.adjoin ℝ ({I, s, t} : Set K) : Set K))) := by
  apply le_antisymm
  · rw [IntermediateField.adjoin_le_iff]
    intro y hy
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hy
    have hk : ∀ c ∈ IntermediateField.adjoin ℝ ({I, s, t} : Set K),
        c ∈ IntermediateField.adjoin ℝ
          (insert h (insert z (IntermediateField.adjoin ℝ ({I, s, t} : Set K) : Set K))) :=
      fun c hc => IntermediateField.subset_adjoin _ _
        (Set.mem_insert_of_mem _ (Set.mem_insert_of_mem _ hc))
    rcases hy with rfl | rfl | rfl | rfl | rfl
    · exact hk _ (IntermediateField.subset_adjoin _ _ (by simp))
    · exact hk _ (IntermediateField.subset_adjoin _ _ (by simp))
    · exact hk _ (IntermediateField.subset_adjoin _ _ (by simp))
    · exact IntermediateField.subset_adjoin _ _ (by simp)
    · exact IntermediateField.subset_adjoin _ _ (by simp)
  · rw [IntermediateField.adjoin_le_iff]
    intro y hy
    rcases hy with rfl | rfl | hy
    · exact IntermediateField.subset_adjoin _ _ (by simp)
    · exact IntermediateField.subset_adjoin _ _ (by simp)
    · refine (IntermediateField.adjoin.mono ℝ _ _ ?_) hy
      intro c hc
      simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hc ⊢
      tauto

/-- **The three order bounds.** At every place over `z = ∞` trivial on `k = ℝ(i, s, t)`, the
coordinate derivations of `ℝ(i, s, t, z, h)` satisfy `ord (∂_s f) ≥ ord f`, `ord (∂_t f) ≥ ord f`
and `ord (∂_z f) ≥ ord f + 1` (from `ordGe_derivOn_of_isAlgebraic` for `∂_s, ∂_t` and
`θ = z ∂_z`). -/
theorem ordGe_coordDerivs [CharZero K] {I s t z h : K}
    (halg : IsAlgebraic (IntermediateField.adjoin ℝ {I, s, t, z}) h)
    {ord : K → ℚ} (ho : IsOrder ord)
    (hk : ∀ c ∈ IntermediateField.adjoin ℝ ({I, s, t} : Set K), c ≠ 0 → ord c = 0)
    (hz : ord z = -1) (hz0 : z ≠ 0) {ds dt dz : K → K}
    (hs : IsDerivOn (IntermediateField.adjoin ℝ {I, s, t, z, h}) ds)
    (ht : IsDerivOn (IntermediateField.adjoin ℝ {I, s, t, z, h}) dt)
    (hzd : IsDerivOn (IntermediateField.adjoin ℝ {I, s, t, z, h}) dz)
    (hsI : ds I = 0) (htI : dt I = 0) (hzI : dz I = 0)
    (hss : ds s = 1) (hst : ds t = 0) (hsz : ds z = 0)
    (hts : dt s = 0) (htt : dt t = 1) (htz : dt z = 0)
    (hzs : dz s = 0) (hzt : dz t = 0) (hzz : dz z = 1) :
    ∀ f ∈ IntermediateField.adjoin ℝ ({I, s, t, z, h} : Set K), f ≠ 0 →
      OrdGe ord (ds f) (ord f) ∧ OrdGe ord (dt f) (ord f) ∧ OrdGe ord (dz f) (ord f + 1) := by
  set k := IntermediateField.adjoin ℝ ({I, s, t} : Set K)
  have eF := adjoin_five_eq (I := I) (s := s) (t := t) (z := z) (h := h)
  have e4 : IntermediateField.adjoin ℝ (insert z (k : Set K)) =
      IntermediateField.adjoin ℝ ({I, s, t, z} : Set K) := by
    rw [IntermediateField.adjoin_insert_adjoin]
    congr 1
    ext y
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff]
    tauto
  have halg' : IsAlgebraic (IntermediateField.adjoin ℝ (insert z (k : Set K))) h := by
    rw [e4]; exact halg
  have hkF : k ≤ IntermediateField.adjoin ℝ ({I, s, t, z, h} : Set K) := by
    apply IntermediateField.adjoin.mono
    intro y hy
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hy ⊢
    tauto
  have hzF : z ∈ IntermediateField.adjoin ℝ ({I, s, t, z, h} : Set K) :=
    IntermediateField.subset_adjoin _ _ (by simp)
  -- `∂_s` and `∂_t` map `k` into `k`
  have hmem : ∀ {d : K → K}, IsDerivOn (IntermediateField.adjoin ℝ {I, s, t, z, h}) d →
      d I ∈ k → d s ∈ k → d t ∈ k → ∀ c ∈ k, d c ∈ k := by
    intro d hd h1 h2 h3 c hc
    refine hd.mem_of_mem_adjoin hkF le_rfl (fun y hy => ?_) hc
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hy
    rcases hy with rfl | rfl | rfl
    · exact h1
    · exact h2
    · exact h3
  have hdsk : ∀ c ∈ k, ds c ∈ k := hmem hs (by rw [hsI]; exact zero_mem k)
    (by rw [hss]; exact one_mem k) (by rw [hst]; exact zero_mem k)
  have hdtk : ∀ c ∈ k, dt c ∈ k := hmem ht (by rw [htI]; exact zero_mem k)
    (by rw [hts]; exact zero_mem k) (by rw [htt]; exact one_mem k)
  -- `∂_z` kills `k`; `θ = z ∂_z`
  have hdzk : ∀ c ∈ k, dz c = 0 := by
    intro c hc
    refine hzd.eq_zero_of_mem_adjoin hkF (fun y hy => ?_) hc
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hy
    rcases hy with rfl | rfl | rfl
    · exact hzI
    · exact hzs
    · exact hzt
  set θ : K → K := fun f => z * dz f
  have hθ : IsDerivOn (IntermediateField.adjoin ℝ {I, s, t, z, h}) θ := by
    refine ⟨fun a ha => mul_mem hzF (hzd.mem a ha), fun a ha b hb => ?_,
      fun a ha b hb => ?_, fun c => ?_⟩
    · simp only [θ, hzd.add a ha b hb]; ring
    · simp only [θ, hzd.mul a ha b hb]; ring
    · simp only [θ, hzd.const, mul_zero]
  have hθk : ∀ c ∈ k, θ c ∈ k := fun c hc => by
    simp only [θ, hdzk c hc, mul_zero]; exact zero_mem k
  rw [eF] at hs ht hθ ⊢
  intro f hf hf0
  have bs := ordGe_derivOn_of_isAlgebraic halg' ho hk hz hs hdsk (zero_mem k)
    (by rw [hsz, zero_mul]) f hf hf0
  have bt := ordGe_derivOn_of_isAlgebraic halg' ho hk hz ht hdtk (zero_mem k)
    (by rw [htz, zero_mul]) f hf hf0
  have bθ := ordGe_derivOn_of_isAlgebraic halg' ho hk hz hθ hθk (one_mem k)
    (by simp only [θ, hzz, mul_one, one_mul]) f hf hf0
  refine ⟨bs, bt, ?_⟩
  by_cases h0 : dz f = 0
  · rw [h0]; exact OrdGe.zero _
  · rcases bθ with hθ0 | hθ0
    · exact absurd hθ0 (mul_ne_zero hz0 h0)
    · right
      simp only [θ] at hθ0
      rw [ho.mul _ _ hz0 h0, hz] at hθ0
      linarith

end QS.MomentField
