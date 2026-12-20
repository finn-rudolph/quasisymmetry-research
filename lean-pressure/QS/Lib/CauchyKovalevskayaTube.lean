module

public import QS.Lib.CauchyKovalevskaya
public import Mathlib.Analysis.Calculus.InverseFunctionTheorem.FDeriv
public import Mathlib.Analysis.Analytic.Constructions
import Mathlib.Analysis.Analytic.Inverse
import Mathlib.Analysis.Calculus.FDeriv.Analytic
import Mathlib.Analysis.Calculus.Deriv.Prod
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Algebra.Order.ToIntervalMod
import Mathlib.Topology.Sequences
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Instances.Real.Lemmas

/-! Lane M315. General lemmas for `QS.CK.normalCoordinates` (`QS/Lib/CauchyKovalevskayaCurve.lean`):
partial derivatives along coordinate lines, analyticity of a local inverse in Banach spaces,
second derivatives along curves, and two compactness lemmas on the periodic strip. -/

public section

namespace QS.CK

open Filter Topology Set

/-- A partial derivative in the first coordinate is the derivative along the line. -/
theorem d₁_eq_deriv {f : ℝ × ℝ → ℝ} {q : ℝ × ℝ} (hf : DifferentiableAt ℝ f q) :
    d₁ f q = deriv (fun t => f (t, q.2)) q.1 := by
  have hl : HasDerivAt (fun t : ℝ => ((t, q.2) : ℝ × ℝ)) ((1, 0) : ℝ × ℝ) q.1 :=
    (hasDerivAt_id _).prodMk (hasDerivAt_const _ _)
  have h := hf.hasFDerivAt.comp_hasDerivAt (f := fun t : ℝ => ((t, q.2) : ℝ × ℝ)) q.1 hl
  exact h.deriv.symm

/-- A partial derivative in the second coordinate is the derivative along the line. -/
theorem d₂_eq_deriv {f : ℝ × ℝ → ℝ} {q : ℝ × ℝ} (hf : DifferentiableAt ℝ f q) :
    d₂ f q = deriv (fun s => f (q.1, s)) q.2 := by
  have hl : HasDerivAt (fun s : ℝ => ((q.1, s) : ℝ × ℝ)) ((0, 1) : ℝ × ℝ) q.2 :=
    (hasDerivAt_const _ _).prodMk (hasDerivAt_id _)
  have h := hf.hasFDerivAt.comp_hasDerivAt (f := fun s : ℝ => ((q.1, s) : ℝ × ℝ)) q.2 hl
  exact h.deriv.symm

/-- **Analytic local inverse** in Banach spaces (Mathlib has the one-variable case). -/
theorem analyticAt_localInverse {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [CompleteSpace E] [NormedAddCommGroup F] [NormedSpace ℝ F] {f : E → F} {x : E}
    (hf : AnalyticAt ℝ f x) {i : E ≃L[ℝ] F} (hs : HasStrictFDerivAt f (i : E →L[ℝ] F) x) :
    AnalyticAt ℝ (hs.localInverse f i x) (f x) := by
  obtain ⟨p, hp⟩ := hf
  let R := hs.toOpenPartialHomeomorph f
  have hx : x ∈ R.source := hs.mem_toOpenPartialHomeomorph_source
  have hR : (R : E → F) = f := hs.toOpenPartialHomeomorph_coe
  have hpR : HasFPowerSeriesAt (R : E → F) p x := by rw [hR]; exact hp
  have h1 : p 1 = (continuousMultilinearCurryFin1 ℝ E F).symm (i : E →L[ℝ] F) := by
    have := hp.fderiv_eq
    rw [hs.hasFDerivAt.fderiv] at this
    rw [this, LinearIsometryEquiv.symm_apply_apply]
  have := (R.hasFPowerSeriesAt_symm hx hpR h1).analyticAt
  rw [hR] at this
  exact this

/-- **Second derivative along a curve.** -/
theorem hasDerivAt_deriv_comp {φ : ℝ × ℝ → ℝ} {c c' : ℝ → ℝ × ℝ} {s₀ : ℝ} {c'' : ℝ × ℝ}
    (hφ : AnalyticAt ℝ φ (c s₀)) (hc : ∀ᶠ s in 𝓝 s₀, HasDerivAt c (c' s) s)
    (hc' : HasDerivAt c' c'' s₀) :
    HasDerivAt (fun s => deriv (fun s => φ (c s)) s)
      (fderiv ℝ (fderiv ℝ φ) (c s₀) (c' s₀) (c' s₀) + fderiv ℝ φ (c s₀) c'') s₀ := by
  have hcont : ContinuousAt c s₀ := hc.self_of_nhds.continuousAt
  have hev : ∀ᶠ s in 𝓝 s₀, AnalyticAt ℝ φ (c s) := hcont.eventually hφ.eventually_analyticAt
  have heq : (fun s => deriv (fun s => φ (c s)) s) =ᶠ[𝓝 s₀]
      fun s => fderiv ℝ φ (c s) (c' s) := by
    filter_upwards [hev, hc] with s hs hcs
    exact (hs.differentiableAt.hasFDerivAt.comp_hasDerivAt s hcs).deriv
  have hD : HasFDerivAt (fderiv ℝ φ) (fderiv ℝ (fderiv ℝ φ) (c s₀)) (c s₀) :=
    hφ.fderiv.differentiableAt.hasFDerivAt
  have hA : HasDerivAt (fun s => fderiv ℝ φ (c s)) (fderiv ℝ (fderiv ℝ φ) (c s₀) (c' s₀)) s₀ :=
    hD.comp_hasDerivAt s₀ hc.self_of_nhds
  exact (HasDerivAt.clm_apply hA hc').congr_of_eventuallyEq heq

/-- Positivity of a continuous periodic function near the initial line, uniformly. -/
theorem exists_strip_pos {L : ℝ} (hL : 0 < L) {w : ℝ × ℝ → ℝ} (hw : Continuous w)
    (hper : ∀ t s, w (t, s + L) = w (t, s)) (h0 : ∀ s, 0 < w (0, s)) :
    ∃ ε > 0, ∀ q ∈ strip ε, 0 < w q := by
  obtain ⟨u, v, hu, -, h0u, hv, huv⟩ := generalized_tube_lemma (isCompact_singleton (x := (0 : ℝ)))
    (isCompact_Icc (a := 0) (b := L)) (isOpen_lt continuous_const hw)
    (fun q hq => by
      obtain ⟨h1, -⟩ := hq
      have : q = (0, q.2) := Prod.ext h1 rfl
      rw [this]; exact h0 _)
  obtain ⟨ε, hε, hball⟩ := Metric.isOpen_iff.1 hu 0 (h0u rfl)
  refine ⟨ε, hε, fun q hq => ?_⟩
  have hper' : Function.Periodic (fun s => w (q.1, s)) L := fun s => hper q.1 s
  have hmem : toIcoMod hL 0 q.2 ∈ Icc 0 L := by
    have := toIcoMod_mem_Ico hL 0 q.2
    rw [zero_add] at this
    exact ⟨this.1, this.2.le⟩
  have hq1 : q.1 ∈ u := hball (by
    rw [Metric.mem_ball, Real.dist_eq, sub_zero, abs_lt]; exact ⟨hq.1.1, hq.1.2⟩)
  have : 0 < w (q.1, toIcoMod hL 0 q.2) :=
    huv (show (q.1, toIcoMod hL 0 q.2) ∈ u ×ˢ v from ⟨hq1, hv hmem⟩)
  have e : w (q.1, toIcoMod hL 0 q.2) = w q := by
    rw [toIcoMod]
    exact hper'.sub_zsmul_eq _
  rw [← e]; exact this

/-- **Uniform embedding of a thin strip.** A continuous map, periodic in the second variable,
embedded modulo the period on the initial line and locally injective near each initial point,
is injective modulo the period on a uniform strip. -/
theorem exists_strip_injective {F : Type*} [TopologicalSpace F] [T2Space F] {L : ℝ} (hL : 0 < L)
    {X : ℝ × ℝ → F} (hX : Continuous X) (hper : ∀ t s, X (t, s + L) = X (t, s))
    (hemb : ∀ s r, X (0, s) = X (0, r) → ∃ k : ℤ, s - r = k * L)
    (hloc : ∀ s, ∃ N ∈ 𝓝 ((0 : ℝ), s), InjOn X N) :
    ∃ ε > 0, ∀ q ∈ strip ε, ∀ q' ∈ strip ε, X q = X q' →
      q.1 = q'.1 ∧ ∃ k : ℤ, q.2 - q'.2 = k * L := by
  by_contra hcon
  push Not at hcon
  have hpos : ∀ n : ℕ, (0 : ℝ) < 1 / ((n : ℝ) + 1) := fun n => by positivity
  choose a ha b hb hab hbad using fun n : ℕ => hcon (1 / ((n : ℝ) + 1)) (hpos n)
  have hperZ : ∀ t s (k : ℤ), X (t, s - k • L) = X (t, s) := fun t s k =>
    (show Function.Periodic (fun s => X (t, s)) L from fun s => hper t s).sub_zsmul_eq k
  set σ := fun n => toIcoMod hL 0 (a n).2 with hσdef
  set σ' := fun n => toIcoMod hL 0 (b n).2 with hσ'def
  have hIcc : ∀ x : ℝ, toIcoMod hL 0 x ∈ Icc 0 L := fun x => by
    have := toIcoMod_mem_Ico hL 0 x
    rw [zero_add] at this
    exact ⟨this.1, this.2.le⟩
  have hσ : ∀ n, (σ n, σ' n) ∈ Icc (0 : ℝ) L ×ˢ Icc (0 : ℝ) L := fun n => ⟨hIcc _, hIcc _⟩
  obtain ⟨⟨s₀, s₁⟩, -, φ, hφ, hlim⟩ := (isCompact_Icc.prod isCompact_Icc).tendsto_subseq hσ
  have h0 : Tendsto (fun n : ℕ => 1 / ((n : ℝ) + 1)) atTop (𝓝 0) :=
    tendsto_one_div_add_atTop_nhds_zero_nat
  have hfst : ∀ c : ℕ → ℝ × ℝ, (∀ n : ℕ, c n ∈ strip (1 / ((n : ℝ) + 1))) →
      Tendsto (fun n => (c n).1) atTop (𝓝 0) := by
    intro c hc
    have h0' : Tendsto (fun n : ℕ => -(1 / ((n : ℝ) + 1))) atTop (𝓝 0) := by
      simpa using h0.neg
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le h0' h0 (fun n => ?_) (fun n => ?_)
    · exact (hc n).1.1.le
    · exact (hc n).1.2.le
  have hA : ∀ n, X ((a n).1, σ n) = X (a n) := fun n => by
    simp only [hσdef, toIcoMod]; exact hperZ _ _ _
  have hB : ∀ n, X ((b n).1, σ' n) = X (b n) := fun n => by
    simp only [hσ'def, toIcoMod]; exact hperZ _ _ _
  have hφt := hφ.tendsto_atTop
  have hl0 : Tendsto (fun n => σ (φ n)) atTop (𝓝 s₀) :=
    ((continuous_fst.tendsto _).comp hlim)
  have hl1 : Tendsto (fun n => σ' (φ n)) atTop (𝓝 s₁) :=
    ((continuous_snd.tendsto _).comp hlim)
  have hAl : Tendsto (fun n => ((a (φ n)).1, σ (φ n))) atTop (𝓝 ((0 : ℝ), s₀)) :=
    ((hfst a ha).comp hφt).prodMk_nhds hl0
  have hBl : Tendsto (fun n => ((b (φ n)).1, σ' (φ n))) atTop (𝓝 ((0 : ℝ), s₁)) :=
    ((hfst b hb).comp hφt).prodMk_nhds hl1
  have heq : X ((0 : ℝ), s₀) = X ((0 : ℝ), s₁) := by
    refine tendsto_nhds_unique ((hX.tendsto _).comp hAl) ?_
    have := (hX.tendsto _).comp hBl
    refine this.congr fun n => ?_
    simp only [Function.comp_apply]
    rw [hA, hB, hab]
  obtain ⟨k, hk⟩ := hemb s₀ s₁ heq
  have hB' : ∀ n, X ((b n).1, σ' n + k * L) = X (b n) := fun n => by
    rw [← hB n]
    have := hperZ (b n).1 (σ' n + k * L) k
    rw [zsmul_eq_mul, add_sub_cancel_right] at this
    exact this.symm
  have hBl' : Tendsto (fun n => ((b (φ n)).1, σ' (φ n) + k * L)) atTop (𝓝 ((0 : ℝ), s₀)) := by
    have : s₀ = s₁ + k * L := by linarith
    rw [this]
    exact ((hfst b hb).comp hφt).prodMk_nhds (hl1.add_const _)
  obtain ⟨N, hN, hinj⟩ := hloc s₀
  obtain ⟨n, hnA, hnB⟩ := ((hAl.eventually (eventually_mem_nhds_iff.2 hN |>.mono
    fun _ h => mem_of_mem_nhds h)).and (hBl'.eventually
      (eventually_mem_nhds_iff.2 hN |>.mono fun _ h => mem_of_mem_nhds h))).exists
  set m := φ n
  have hXe : X ((a m).1, σ m) = X ((b m).1, σ' m + k * L) := by rw [hA, hB', hab]
  have hpq := hinj hnA hnB hXe
  simp only [Prod.mk.injEq] at hpq
  refine hbad m hpq.1 (k + toIcoDiv hL 0 (a m).2 - toIcoDiv hL 0 (b m).2) ?_
  have e1 : σ m = (a m).2 - toIcoDiv hL 0 (a m).2 • L := rfl
  have e2 : σ' m = (b m).2 - toIcoDiv hL 0 (b m).2 • L := rfl
  rw [zsmul_eq_mul] at e1 e2
  push_cast
  linarith [hpq.2]

end QS.CK
