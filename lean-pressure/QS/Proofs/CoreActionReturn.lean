module

public import QS.Defs.Space
public import Mathlib.Analysis.Calculus.ContDiff.Defs
import QS.Lib.SmoothFlowBasic
import QS.Lib.SmoothFlowGlobal
import QS.Lib.SmoothFlowProps
import Mathlib.Analysis.Calculus.ImplicitContDiff
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.FDeriv.Prod
import Mathlib.Analysis.Calculus.Deriv.Prod
import Mathlib.Analysis.Calculus.FDeriv.Comp
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.MetricSpace.HausdorffDimension
import Mathlib.Analysis.Calculus.Deriv.Shift
import Mathlib.Analysis.InnerProductSpace.Calculus
import QS.Proofs.CoreActionOpen
import QS.Proofs.CoreActionPrimitive

/-! Lane M208, companion 05. Return times near a periodic orbit (towards the open step
`exists_smooth_period`).

* `exists_implicit_root`: a smooth root `τ(y)` of `f(y, ·)` near a simple root, unique in a box.
* `exists_local_extension_invariant`: a local smooth extension of a function constant along
  solution curves off a periodic orbit is carried along the orbit by the flow.
* `exists_smooth_period`: the period extends smoothly across the periodic orbit, from the open
  `period_tendsto` (the period tends to `T₀` at one point of the orbit): there the period is the
  smooth return time to the plane through the point orthogonal to the field, and the extension is
  transported around the orbit and glued.
-/

public section

namespace QS.CoreAction

open Set Filter Topology Metric
open scoped ContDiff

/-- A nonzero scalar map is invertible. -/
theorem isInvertible_of_apply_one_ne_zero {L : ℝ →L[ℝ] ℝ} (h : L 1 ≠ 0) : L.IsInvertible := by
  have hL : ∀ x, L x = x * L 1 := fun x => by
    rw [← smul_eq_mul, ← map_smul, smul_eq_mul, mul_one]
  refine ContinuousLinearMap.IsInvertible.of_inverse (g := (L 1)⁻¹ • ContinuousLinearMap.id ℝ ℝ)
    ?_ ?_
  · ext
    simp only [ContinuousLinearMap.comp_apply, smul_apply,
      ContinuousLinearMap.id_apply, smul_eq_mul, ContinuousLinearMap.id_apply]
    rw [hL]
    field_simp
  · ext
    simp only [ContinuousLinearMap.comp_apply, smul_apply,
      ContinuousLinearMap.id_apply, smul_eq_mul]
    rw [hL 1, one_mul]
    field_simp

/-- **Implicit root.** If `f` is smooth on an open set of `E3 × ℝ` and `∂ₜ f > 0` at a root
`(y₀, t₀)`, there is a smooth root `τ` near `y₀`, unique in a box around `t₀`. -/
theorem exists_implicit_root {O : Set (E3 × ℝ)} (hO : IsOpen O) {f : E3 × ℝ → ℝ}
    (hf : ContDiffOn ℝ ∞ f O) {y₀ : E3} {t₀ : ℝ} (hu : (y₀, t₀) ∈ O) (h0 : f (y₀, t₀) = 0)
    (hd : 0 < fderiv ℝ f (y₀, t₀) (0, 1)) :
    ∃ ε > 0, ∃ W : Set E3, IsOpen W ∧ y₀ ∈ W ∧ ∃ τ : E3 → ℝ, ContDiffOn ℝ ∞ τ W ∧ τ y₀ = t₀ ∧
      ∀ y ∈ W, τ y ∈ Ioo (t₀ - ε) (t₀ + ε) ∧ f (y, τ y) = 0 ∧
        ∀ t ∈ Ioo (t₀ - ε) (t₀ + ε), f (y, t) = 0 → t = τ y := by
  -- a box where `∂ₜ f > 0`
  have hgc : ContinuousOn (fun q => fderiv ℝ f q (0, 1)) O :=
    (hf.continuousOn_fderiv_of_isOpen hO (by simp)).clm_apply continuousOn_const
  have hOg : IsOpen (O ∩ (fun q => fderiv ℝ f q (0, 1)) ⁻¹' Ioi 0) :=
    hgc.isOpen_inter_preimage hO isOpen_Ioi
  obtain ⟨ρ, hρ, hball⟩ := Metric.isOpen_iff.1 hOg (y₀, t₀) ⟨hu, hd⟩
  set ε := ρ / 2 with hε
  have hε0 : 0 < ε := by positivity
  have hbox : ∀ y ∈ ball y₀ ε, ∀ t ∈ Icc (t₀ - ε) (t₀ + ε),
      (y, t) ∈ O ∧ 0 < fderiv ℝ f (y, t) (0, 1) := by
    intro y hy t ht
    have : (y, t) ∈ ball (y₀, t₀) ρ := by
      rw [mem_ball, Prod.dist_eq, Real.dist_eq]
      refine max_lt (by linarith [mem_ball.1 hy]) ?_
      rw [abs_lt]
      constructor <;> linarith [ht.1, ht.2]
    exact hball this
  -- strict monotonicity in `t`
  have hderiv : ∀ y ∈ ball y₀ ε, ∀ t ∈ Icc (t₀ - ε) (t₀ + ε),
      HasDerivAt (fun t => f (y, t)) (fderiv ℝ f (y, t) (0, 1)) t := by
    intro y hy t ht
    have hfd : HasFDerivAt f (fderiv ℝ f (y, t)) (y, t) :=
      ((hf.contDiffAt (hO.mem_nhds (hbox y hy t ht).1)).differentiableAt (by simp)).hasFDerivAt
    have hl : HasDerivAt (fun t : ℝ => (y, t)) ((0 : E3), (1 : ℝ)) t :=
      (hasDerivAt_const t y).prodMk (hasDerivAt_id t)
    exact hfd.comp_hasDerivAt t hl
  have hmono : ∀ y ∈ ball y₀ ε, StrictMonoOn (fun t => f (y, t)) (Icc (t₀ - ε) (t₀ + ε)) := by
    intro y hy
    refine strictMonoOn_of_deriv_pos (convex_Icc _ _) (fun t ht =>
      (hderiv y hy t ht).continuousAt.continuousWithinAt) fun t ht => ?_
    rw [interior_Icc] at ht
    rw [(hderiv y hy t (Ioo_subset_Icc_self ht)).deriv]
    exact (hbox y hy t (Ioo_subset_Icc_self ht)).2
  -- signs at the ends of the box near `y₀`
  have hlo : f (y₀, t₀ - ε / 2) < 0 := by
    rw [← h0]
    exact hmono y₀ (mem_ball_self hε0) ⟨by linarith, by linarith⟩ ⟨by linarith, by linarith⟩
      (by linarith)
  have hhi : 0 < f (y₀, t₀ + ε / 2) := by
    rw [← h0]
    exact hmono y₀ (mem_ball_self hε0) ⟨by linarith, by linarith⟩ ⟨by linarith, by linarith⟩
      (by linarith)
  have hcont : ∀ t ∈ Icc (t₀ - ε) (t₀ + ε), ContinuousAt (fun y => f (y, t)) y₀ := fun t ht =>
    (hf.continuousOn.continuousAt (hO.mem_nhds (hbox y₀ (mem_ball_self hε0) t ht).1)).comp
      (f := fun y => (y, t)) (continuousAt_id.prodMk continuousAt_const)
  obtain ⟨r₁, hr₁, hr₁lo⟩ := Metric.eventually_nhds_iff.1
    ((hcont (t₀ - ε / 2) ⟨by linarith, by linarith⟩).eventually (gt_mem_nhds hlo))
  obtain ⟨r₂, hr₂, hr₂hi⟩ := Metric.eventually_nhds_iff.1
    ((hcont (t₀ + ε / 2) ⟨by linarith, by linarith⟩).eventually (lt_mem_nhds hhi))
  set r := min ε (min r₁ r₂) with hr
  have hr0 : 0 < r := lt_min hε0 (lt_min hr₁ hr₂)
  have hrε : ∀ y ∈ ball y₀ r, y ∈ ball y₀ ε := fun y hy =>
    ball_subset_ball (min_le_left _ _) hy
  -- the root
  have hex : ∀ y, ∃ t, y ∈ ball y₀ r → t ∈ Ioo (t₀ - ε / 2) (t₀ + ε / 2) ∧ f (y, t) = 0 := by
    intro y
    by_cases hy : y ∈ ball y₀ r
    · have hy1 : dist y y₀ < r₁ := lt_of_lt_of_le hy ((min_le_right _ _).trans (min_le_left _ _))
      have hy2 : dist y y₀ < r₂ := lt_of_lt_of_le hy ((min_le_right _ _).trans (min_le_right _ _))
      have hc : ContinuousOn (fun t => f (y, t)) (Icc (t₀ - ε / 2) (t₀ + ε / 2)) := fun t ht =>
        (hderiv y (hrε y hy) t ⟨by linarith [ht.1], by linarith [ht.2]⟩).continuousAt.continuousWithinAt
      obtain ⟨t, ht, ht0⟩ := intermediate_value_Ioo (by linarith) hc
        (show (0 : ℝ) ∈ Ioo (f (y, t₀ - ε / 2)) (f (y, t₀ + ε / 2)) from
          ⟨hr₁lo hy1, hr₂hi hy2⟩)
      exact ⟨t, fun _ => ⟨ht, ht0⟩⟩
    · exact ⟨0, fun h => absurd h hy⟩
  choose τ hτ using hex
  have huniq : ∀ y ∈ ball y₀ r, ∀ t ∈ Ioo (t₀ - ε) (t₀ + ε), f (y, t) = 0 → t = τ y := by
    intro y hy t ht hft
    obtain ⟨hτI, hτ0⟩ := hτ y hy
    exact (hmono y (hrε y hy)).injOn (Ioo_subset_Icc_self ht)
      ⟨by linarith [hτI.1], by linarith [hτI.2]⟩ (show f (y, t) = f (y, τ y) by rw [hft, hτ0])
  have hτy₀ : τ y₀ = t₀ :=
    (huniq y₀ (mem_ball_self hr0) t₀ ⟨by linarith, by linarith⟩ h0).symm
  refine ⟨ε, hε0, ball y₀ r, isOpen_ball, mem_ball_self hr0, τ, ?_, hτy₀, fun y hy =>
    ⟨⟨by linarith [(hτ y hy).1.1], by linarith [(hτ y hy).1.2]⟩, (hτ y hy).2, huniq y hy⟩⟩
  -- smoothness from the implicit function theorem at each point
  intro y' hy'
  refine ContDiffAt.contDiffWithinAt ?_
  obtain ⟨hτI, hτ0⟩ := hτ y' hy'
  have hbox' := hbox y' (hrε y' hy') (τ y') ⟨by linarith [hτI.1], by linarith [hτI.2]⟩
  have cdf : ContDiffAt ℝ ∞ f (y', τ y') := hf.contDiffAt (hO.mem_nhds hbox'.1)
  have hinv : (fderiv ℝ f (y', τ y') ∘L ContinuousLinearMap.inr ℝ E3 ℝ).IsInvertible :=
    isInvertible_of_apply_one_ne_zero (by simpa using hbox'.2.ne')
  set ψ := cdf.implicitFunction (by simp) hinv with hψ
  have hψ0 : ψ y' = τ y' := cdf.implicitFunction_apply_self (by simp) hinv
  have hψc : ContDiffAt ℝ ∞ ψ y' := cdf.contDiffAt_implicitFunction (by simp) hinv
  have hev1 := cdf.eventually_apply_implicitFunction (by simp) hinv
  have hev2 : ∀ᶠ y in 𝓝 y', ψ y ∈ Ioo (t₀ - ε) (t₀ + ε) :=
    hψc.continuousAt.eventually (isOpen_Ioo.mem_nhds (by
      rw [hψ0]; exact ⟨by linarith [hτI.1], by linarith [hτI.2]⟩))
  have hev3 : ∀ᶠ y in 𝓝 y', y ∈ ball y₀ r := isOpen_ball.mem_nhds hy'
  refine hψc.congr_of_eventuallyEq ?_
  filter_upwards [hev1, hev2, hev3] with y h1 h2 h3
  exact (huniq y h3 (ψ y) h2 (by rw [h1]; exact hτ0)).symm

/-! ### Transport along a periodic orbit -/

/-- **Transport along the flow.** Let `γ` be a periodic orbit of a smooth field `W` on an open
`Ω`, and `g` a function constant along solution curves in `Ω \ range γ`. A smooth extension of
`g` near one point `x₀` of the orbit gives one near every point `x`, with the same value at `x`
as at `x₀`. -/
theorem exists_local_extension_invariant {Ω : Set E3} (hΩ : IsOpen Ω) {W : E3 → E3}
    (hW : ContDiffOn ℝ ∞ W Ω) {γ : ℝ → E3} {L : ℝ} (hL : 0 < L) (hper : Function.Periodic γ L)
    (hΓΩ : range γ ⊆ Ω) (hder : ∀ t, HasDerivAt γ (W (γ t)) t) {g : E3 → ℝ}
    (hinv : ∀ (a b : ℝ) (ζ : ℝ → E3), a < 0 → 0 < b →
      (∀ t ∈ Ioo a b, HasDerivAt ζ (W (ζ t)) t ∧ ζ t ∈ Ω \ range γ) →
        ∀ t ∈ Ioo a b, g (ζ t) = g (ζ 0))
    {x₀ : E3} {U₀ : Set E3} (hU₀ : IsOpen U₀) (hx₀U₀ : x₀ ∈ U₀) (hx₀ : x₀ ∈ range γ)
    {f : E3 → ℝ} (hf : ContDiffOn ℝ ∞ f U₀) (hfU : ∀ z ∈ U₀ \ range γ, f z = g z) {x : E3}
    (hx : x ∈ range γ) :
    ∃ U' : Set E3, IsOpen U' ∧ x ∈ U' ∧ U' ⊆ Ω ∧ ∃ f' : E3 → ℝ, ContDiffOn ℝ ∞ f' U' ∧
      f' x = f x₀ ∧ ∀ z ∈ U' \ range γ, f' z = g z := by
  obtain ⟨τ₀, rfl⟩ := hx₀
  obtain ⟨σ, rfl⟩ := hx
  obtain ⟨n, hn⟩ := exists_nat_ge ((σ - τ₀) / L)
  have hγτ : γ (τ₀ + n * L) = γ τ₀ := hper.nat_mul n τ₀
  have hS : 0 ≤ τ₀ + n * L - σ := by
    have := (div_le_iff₀ hL).1 hn
    linarith
  obtain ⟨S, hSdef⟩ : ∃ S, S = τ₀ + n * L - σ := ⟨_, rfl⟩
  rw [← hSdef] at hS
  have hW1 : ∀ y ∈ Ω, ContDiffAt ℝ 1 W y := fun y hy =>
    (hW.contDiffAt (hΩ.mem_nhds hy)).of_le (WithTop.coe_le_coe.2 le_top)
  have hmem : ∀ u, γ u ∈ Ω := fun u => hΓΩ (mem_range_self u)
  have hshift : ∀ a t, HasDerivAt (fun t => γ (a + t)) (W (γ (a + t))) t := fun a t =>
    (hder (a + t)).comp_const_add a t
  obtain ⟨N', hN', hxN', δ, hδ, φ, hφ, -⟩ := SmoothFlow.exists_flow_along 0 hΩ hW hS
    (x₀ := γ σ) (γ := fun t => γ (σ + t))
    (fun τ _ => ⟨(hshift σ τ).hasDerivWithinAt, hmem _⟩) (by simp only [add_zero])
  have hφs : ContDiffOn ℝ ∞ φ (Ioo (-δ) (S + δ) ×ˢ N') :=
    SmoothFlow.contDiffOn_infty_of_isFlow hΩ hW hN' ⟨by linarith, by linarith⟩ hφ
  have hSI : S ∈ Ioo (-δ) (S + δ) := ⟨by linarith, by linarith⟩
  have h0I : (0 : ℝ) ∈ Ioo (-δ) (S + δ) := ⟨by linarith, by linarith⟩
  have hφx : φ (S, γ σ) = γ τ₀ := by
    have := SmoothFlow.eqOn_Ioo_of_ode hW1 h0I (f := fun t => φ (t, γ σ))
      (g := fun t => γ (σ + t))
      (fun t ht => ⟨((hφ _ hxN').2 t ht).2, ((hφ _ hxN').2 t ht).1⟩)
      (fun t _ => ⟨hshift σ t, hmem _⟩) (by simp only [(hφ _ hxN').1, add_zero]) hSI
    simp only at this
    rw [this, hSdef, add_sub_cancel, hγτ]
  have hoff : ∀ z ∈ N', z ∉ range γ → ∀ t ∈ Ioo (-δ) (S + δ), φ (t, z) ∉ range γ := by
    rintro z hz hzΓ t ht ⟨u, hu⟩
    have := SmoothFlow.eqOn_Ioo_of_ode hW1 ht (f := fun t => φ (t, z))
      (g := fun t' => γ (u - t + t'))
      (fun t' ht' => ⟨((hφ _ hz).2 t' ht').2, ((hφ _ hz).2 t' ht').1⟩)
      (fun t' _ => ⟨hshift (u - t) t', hmem _⟩) (by simp only [sub_add_cancel, hu]) h0I
    simp only [(hφ _ hz).1, add_zero] at this
    exact hzΓ ⟨u - t, this.symm⟩
  have hginv : ∀ z ∈ N', z ∉ range γ → g (φ (S, z)) = g z := by
    intro z hz hzΓ
    have := hinv (-δ) (S + δ) (fun t => φ (t, z)) (by linarith) (by linarith)
      (fun t ht => ⟨((hφ _ hz).2 t ht).2, ((hφ _ hz).2 t ht).1, hoff z hz hzΓ t ht⟩) S hSI
    simp only [(hφ _ hz).1] at this
    exact this
  have hgs : ContDiffOn ℝ ∞ (fun z => φ (S, z)) N' :=
    hφs.comp (contDiffOn_const.prodMk contDiffOn_id) fun z hz => ⟨hSI, hz⟩
  refine ⟨N' ∩ (fun z => φ (S, z)) ⁻¹' U₀, hgs.continuousOn.isOpen_inter_preimage hN' hU₀,
    ⟨hxN', ?_⟩, fun z hz => ?_, f ∘ (fun z => φ (S, z)),
    hf.comp (hgs.mono inter_subset_left) fun z hz => hz.2, ?_, fun z hz => ?_⟩
  · show φ (S, γ σ) ∈ U₀
    rw [hφx]
    exact hx₀U₀
  · have := ((hφ _ hz.1).2 0 h0I).1
    rwa [(hφ _ hz.1).1] at this
  · show f (φ (S, γ σ)) = f (γ τ₀)
    rw [hφx]
  · show f (φ (S, z)) = g z
    rw [hfU _ ⟨hz.1.2, hoff z hz.1.1 hz.2 S hSI⟩, hginv z hz.1.1 hz.2]

/-! ### The smooth period -/

/-- Two solutions of a `C¹` field in `Ω` that agree at one time agree at all times. -/
theorem eq_of_ode {Ω : Set E3} {W : E3 → E3} (hW : ∀ x ∈ Ω, ContDiffAt ℝ 1 W x) {f g : ℝ → E3}
    (hf : ∀ t, HasDerivAt f (W (f t)) t ∧ f t ∈ Ω) (hg : ∀ t, HasDerivAt g (W (g t)) t ∧ g t ∈ Ω)
    {t₀ : ℝ} (h0 : f t₀ = g t₀) (t : ℝ) : f t = g t :=
  SmoothFlow.eqOn_Ioo_of_ode hW (a := -(|t| + |t₀| + 1)) (b := |t| + |t₀| + 1) (t₀ := t₀)
    ⟨by linarith [neg_abs_le t₀, abs_nonneg t], by linarith [le_abs_self t₀, abs_nonneg t]⟩
    (fun s _ => hf s) (fun s _ => hg s) h0
    ⟨by linarith [neg_abs_le t, abs_nonneg t₀], by linarith [le_abs_self t, abs_nonneg t₀]⟩

/-- **Open (H1b-lim), restated here for the assembly.** See `CoreAction.period_tendsto`. -/
theorem exists_smooth_period (N : Set E3) (V : E3 → E3) (F T : E3 → ℝ) (Θ : ℝ → E3 → E3)
    (c : ℝ → E3) (T₀ : ℝ) (hN : IsOpen N) (hV : ContDiffOn ℝ ∞ V N) (hF : ContDiffOn ℝ ∞ F N)
    (hT₀ : 0 < T₀) (hc : ∀ t, HasDerivAt c (V (c t)) t) (hper : Function.Periodic c T₀)
    (hinj : Set.InjOn c (Set.Ico 0 T₀)) (hcN : Set.range c ⊆ N)
    (hFV : ∀ y ∈ N, fderiv ℝ F y (V y) = 0) (hdF : ∃ x ∈ Set.range c, fderiv ℝ F x ≠ 0)
    (hTc : ContinuousOn T (N \ Set.range c))
    (horb : ∀ y ∈ N \ Set.range c, 0 < T y ∧ Θ 0 y = y ∧
      (∀ t, Θ t y ∈ N \ Set.range c ∧ HasDerivAt (fun t => Θ t y) (V (Θ t y)) t) ∧
      ∀ t, Θ t y = y ↔ ∃ k : ℤ, t = k * T y)
    (hstab : ∀ W : Set E3, IsOpen W → Set.range c ⊆ W → ∃ W' : Set E3, IsOpen W' ∧
      Set.range c ⊆ W' ∧ ∀ y ∈ W' ∩ N, y ∉ Set.range c → ∀ t, Θ t y ∈ W) :
    ∃ (N' : Set E3) (T' : E3 → ℝ), IsOpen N' ∧ Set.range c ⊆ N' ∧ N' ⊆ N ∧
      ContDiffOn ℝ ∞ T' N' ∧ (∀ y ∈ N' \ Set.range c, T' y = T y) ∧
      ∀ x ∈ Set.range c, T' x = T₀ := by
  obtain ⟨x₀, hx₀, hlim⟩ := period_tendsto N V F T Θ c T₀ hN hV hF hT₀ hc hper hinj hcN hFV hdF
    hTc horb hstab
  have hcd : Differentiable ℝ c := fun t => (hc t).differentiableAt
  have hΓc : IsClosed (range c) := (hper.compact_of_continuous hT₀.ne' hcd.continuous).isClosed
  have hdense : Dense (range c)ᶜ :=
    hcd.dense_compl_range_of_finrank_lt_finrank (by simp [finrank_euclideanSpace])
  have hV1 : ∀ y ∈ N, ContDiffAt ℝ 1 V y := fun y hy =>
    (hV.contDiffAt (hN.mem_nhds hy)).of_le (WithTop.coe_le_coe.2 le_top)
  have hshift : ∀ a t, HasDerivAt (fun t => c (a + t)) (V (c (a + t))) t := fun a t =>
    (hc (a + t)).comp_const_add a t
  -- the orbits off the core: uniqueness and invariance of the period
  have hΘsol : ∀ y ∈ N \ range c, ∀ t, HasDerivAt (fun t => Θ t y) (V (Θ t y)) t ∧ Θ t y ∈ N :=
    fun y hy t => ⟨((horb y hy).2.2.1 t).2, ((horb y hy).2.2.1 t).1.1⟩
  have hΘshift : ∀ y ∈ N \ range c, ∀ s t, Θ t (Θ s y) = Θ (s + t) y := by
    intro y hy s t
    have hz := ((horb y hy).2.2.1 s).1
    refine eq_of_ode hV1 (hΘsol _ hz) (fun t => ⟨?_, ((horb y hy).2.2.1 (s + t)).1.1⟩)
      (t₀ := 0) (by rw [(horb _ hz).2.1, add_zero]) t
    exact ((horb y hy).2.2.1 (s + t)).2.comp_const_add s t
  have hΘret : ∀ y ∈ N \ range c, ∀ s t, Θ (s + t) y = Θ s y ↔ Θ t y = y := by
    intro y hy s t
    constructor
    · intro h
      have := eq_of_ode hV1 (f := fun r => Θ (r + t) y) (g := fun r => Θ r y)
        (fun r => ⟨((horb y hy).2.2.1 (r + t)).2.comp_add_const r t,
          ((horb y hy).2.2.1 (r + t)).1.1⟩) (hΘsol y hy) (t₀ := s)
        h 0
      simpa [(horb y hy).2.1] using this
    · intro h
      have := eq_of_ode hV1 (f := fun r => Θ (r + t) y) (g := fun r => Θ r y)
        (fun r => ⟨((horb y hy).2.2.1 (r + t)).2.comp_add_const r t,
          ((horb y hy).2.2.1 (r + t)).1.1⟩) (hΘsol y hy) (t₀ := 0)
        (by simp only [zero_add, (horb y hy).2.1]; exact h) s
      simpa [add_comm] using this
  have hTinv : ∀ y ∈ N \ range c, ∀ s, T (Θ s y) = T y := by
    intro y hy s
    have hz := ((horb y hy).2.2.1 s).1
    have hiff : ∀ t, Θ t (Θ s y) = Θ s y ↔ Θ t y = y := fun t => by
      rw [hΘshift y hy, hΘret y hy]
    have hTz := (horb _ hz).1
    have hTy := (horb y hy).1
    obtain ⟨k, hk⟩ := ((horb y hy).2.2.2 (T (Θ s y))).1
      ((hiff _).1 (((horb _ hz).2.2.2 _).2 ⟨1, by simp⟩))
    obtain ⟨k', hk'⟩ := ((horb _ hz).2.2.2 (T y)).1
      ((hiff _).2 (((horb y hy).2.2.2 _).2 ⟨1, by simp⟩))
    have hk1 : (1 : ℝ) ≤ k := by
      have : (0 : ℝ) < k := by
        by_contra h
        push Not at h
        nlinarith
      exact_mod_cast (show (0 : ℤ) < k by exact_mod_cast this)
    have hk'1 : (1 : ℝ) ≤ k' := by
      have : (0 : ℝ) < k' := by
        by_contra h
        push Not at h
        nlinarith
      exact_mod_cast (show (0 : ℤ) < k' by exact_mod_cast this)
    nlinarith
  -- the point `x₀` and the field there
  obtain ⟨u, rfl⟩ := hx₀
  obtain ⟨t₀', ht₀', hct⟩ := hper.exists_mem_Ico₀ hT₀ u
  have he : V (c u) ≠ 0 := by
    intro h0
    have hconst : ∀ s, c (t₀' + s) = c t₀' := fun s =>
      eq_of_ode hV1 (fun t => ⟨hshift t₀' t, hcN (mem_range_self _)⟩)
        (fun t => ⟨by rw [← hct, h0]; exact hasDerivAt_const t (c u), hcN (mem_range_self _)⟩)
        (t₀ := 0) (by simp only [add_zero]) s
    rcases lt_or_ge t₀' (T₀ / 2) with hlt | hge
    · have := hinj ⟨by linarith [ht₀'.1], by linarith⟩ ht₀' (hconst (T₀ / 2))
      linarith
    · have := hinj ⟨by linarith, by linarith [ht₀'.2]⟩ ht₀' (hconst (-(T₀ / 2)))
      linarith
  -- the flow along the orbit through `x₀` for one period
  obtain ⟨N₀, hN₀, hx₀N₀, δ, hδ, ψ, hψ, -⟩ := SmoothFlow.exists_flow_along 0 hN hV hT₀.le
    (x₀ := c u) (γ := fun t => c (u + t)) (fun τ _ => ⟨(hshift u τ).hasDerivWithinAt,
      hcN (mem_range_self _)⟩) (by simp only [add_zero])
  have hψs : ContDiffOn ℝ ∞ ψ (Ioo (-δ) (T₀ + δ) ×ˢ N₀) :=
    SmoothFlow.contDiffOn_infty_of_isFlow hN hV hN₀ ⟨by linarith, by linarith⟩ hψ
  have hTI : T₀ ∈ Ioo (-δ) (T₀ + δ) := ⟨by linarith, by linarith⟩
  have h0I : (0 : ℝ) ∈ Ioo (-δ) (T₀ + δ) := ⟨by linarith, by linarith⟩
  have hψT : ψ (T₀, c u) = c u := by
    have := SmoothFlow.eqOn_Ioo_of_ode hV1 h0I (f := fun t => ψ (t, c u))
      (g := fun t => c (u + t))
      (fun t ht => ⟨((hψ _ hx₀N₀).2 t ht).2, ((hψ _ hx₀N₀).2 t ht).1⟩)
      (fun t _ => ⟨hshift u t, hcN (mem_range_self _)⟩)
      (by simp only [(hψ _ hx₀N₀).1, add_zero]) hTI
    simp only at this
    rw [this, hper u]
  -- the return time to the plane through `y` orthogonal to `e = V x₀`
  set e := V (c u) with he_def
  set h : E3 × ℝ → ℝ := fun q => inner ℝ e (ψ (q.2, q.1) - q.1) with hh
  set O : Set (E3 × ℝ) := {q | q.2 ∈ Ioo (-δ) (T₀ + δ) ∧ q.1 ∈ N₀} with hO
  have hOo : IsOpen O :=
    (isOpen_Ioo.preimage continuous_snd).inter (hN₀.preimage continuous_fst)
  have hhs : ContDiffOn ℝ ∞ h O := by
    have h1 : ContDiffOn ℝ ∞ (fun q : E3 × ℝ => ψ (q.2, q.1)) O :=
      hψs.comp (contDiff_snd.prodMk contDiff_fst).contDiffOn fun q hq => ⟨hq.1, hq.2⟩
    exact contDiffOn_const.inner ℝ (h1.sub contDiffOn_fst)
  have hu₀ : (c u, T₀) ∈ O := ⟨hTI, hx₀N₀⟩
  have hh0 : h (c u, T₀) = 0 := by
    simp only [hh, hψT, sub_self, inner_zero_right]
  have hhd : 0 < fderiv ℝ h (c u, T₀) (0, 1) := by
    have hdiff : DifferentiableAt ℝ h (c u, T₀) :=
      (hhs.contDiffAt (hOo.mem_nhds hu₀)).differentiableAt (by simp)
    have hd2 := hdiff.hasFDerivAt.comp_hasDerivAt T₀
      (HasDerivAt.prodMk (hasDerivAt_const T₀ (c u)) (hasDerivAt_id T₀))
    have hd1 : HasDerivAt (fun t => h (c u, t)) (inner ℝ e (V (ψ (T₀, c u)))) T₀ := by
      have := ((innerSL ℝ e).hasFDerivAt.comp_hasDerivAt T₀
        (((hψ _ hx₀N₀).2 T₀ hTI).2.sub_const (c u)))
      simpa [hh, Function.comp_def] using this
    have := hd2.unique hd1
    rw [show fderiv ℝ h (c u, T₀) (0, 1) = inner ℝ e (V (ψ (T₀, c u))) from this, hψT,
      real_inner_self_eq_norm_sq]
    exact pow_pos (norm_pos_iff.2 he) 2
  obtain ⟨ε₁, hε₁, W₁, hW₁, hx₀W₁, τ, hτs, hτ0, hτ⟩ := exists_implicit_root hOo hhs hu₀ hh0 hhd
  -- near `x₀` the period is the return time
  obtain ⟨δ₂, hδ₂, hδ₂T⟩ := hlim (min ε₁ δ) (lt_min hε₁ hδ)
  set U₀ := W₁ ∩ ball (c u) δ₂ ∩ N₀ ∩ N with hU₀
  have hU₀o : IsOpen U₀ := ((hW₁.inter isOpen_ball).inter hN₀).inter hN
  have hx₀U₀ : c u ∈ U₀ := ⟨⟨⟨hx₀W₁, mem_ball_self hδ₂⟩, hx₀N₀⟩, hcN (mem_range_self u)⟩
  have hτT : ∀ z ∈ U₀ \ range c, τ z = T z := by
    intro z hz
    have hzN : z ∈ N \ range c := ⟨hz.1.2, hz.2⟩
    have hT := hδ₂T z hzN hz.1.1.1.2
    have hTε : |T z - T₀| < ε₁ := lt_of_lt_of_le hT (min_le_left _ _)
    have hTδ : |T z - T₀| < δ := lt_of_lt_of_le hT (min_le_right _ _)
    rw [abs_lt] at hTε hTδ
    have hTI' : T z ∈ Ioo (-δ) (T₀ + δ) := ⟨by linarith, by linarith⟩
    have hΘψ : Θ (T z) z = ψ (T z, z) :=
      SmoothFlow.eqOn_Ioo_of_ode hV1 h0I (f := fun t => Θ t z) (g := fun t => ψ (t, z))
        (fun t _ => hΘsol z hzN t)
        (fun t ht => ⟨((hψ _ hz.1.1.2).2 t ht).2, ((hψ _ hz.1.1.2).2 t ht).1⟩)
        (by simp only [(horb z hzN).2.1, (hψ _ hz.1.1.2).1]) hTI'
    have hret : Θ (T z) z = z := ((horb z hzN).2.2.2 _).2 ⟨1, by simp⟩
    have hroot : h (z, T z) = 0 := by
      simp only [hh]
      rw [← hΘψ, hret, sub_self, inner_zero_right]
    exact ((hτ z hz.1.1.1.1).2.2 (T z) ⟨by linarith, by linarith⟩ hroot).symm
  -- transport around the orbit
  have hinv : ∀ (a b : ℝ) (ζ : ℝ → E3), a < 0 → 0 < b →
      (∀ t ∈ Ioo a b, HasDerivAt ζ (V (ζ t)) t ∧ ζ t ∈ N \ range c) →
        ∀ t ∈ Ioo a b, T (ζ t) = T (ζ 0) := by
    intro a b ζ ha hb hζ t ht
    have h0ab : (0 : ℝ) ∈ Ioo a b := ⟨ha, hb⟩
    have hy := (hζ 0 h0ab).2
    have := SmoothFlow.eqOn_Ioo_of_ode hV1 h0ab (f := ζ) (g := fun t => Θ t (ζ 0))
      (fun t ht => ⟨(hζ t ht).1, (hζ t ht).2.1⟩) (fun t _ => hΘsol _ hy t)
      (by simp only [(horb _ hy).2.1]) ht
    rw [this]
    exact hTinv _ hy t
  have hloc : ∀ x ∈ range c, ∃ U' : Set E3, IsOpen U' ∧ x ∈ U' ∧ U' ⊆ N ∧ ∃ f' : E3 → ℝ,
      ContDiffOn ℝ ∞ f' U' ∧ f' x = T₀ ∧ ∀ z ∈ U' \ range c, f' z = T z := by
    intro x hx
    obtain ⟨U', hU', hxU', hU'N, f', hf', hf'x, hf'T⟩ := exists_local_extension_invariant hN hV
      hT₀ hper hcN hc hinv hU₀o hx₀U₀ (mem_range_self u) (hτs.mono fun z hz => hz.1.1.1) hτT hx
    exact ⟨U', hU', hxU', hU'N, f', hf', by rw [hf'x, hτ0], hf'T⟩
  choose! U' hU' hxU' hU'N f' hf' hf'x hf'T using hloc
  -- glue
  obtain ⟨G, hGdef⟩ : ∃ G : E3 → ℝ, G = (range c).indicator
      (fun y => limUnder (𝓝[(range c)ᶜ] y) T) + (range c)ᶜ.indicator T := ⟨_, rfl⟩
  have hG : ∀ x ∈ range c, ∀ z ∈ U' x, G z = f' x z := by
    intro x hx z hz
    by_cases hzc : z ∈ range c
    · rw [hGdef, glue_of_mem hzc]
      have : (𝓝[(range c)ᶜ] z).NeBot :=
        mem_closure_iff_nhdsWithin_neBot.1 (hdense.closure_eq ▸ mem_univ z)
      refine Tendsto.limUnder_eq ?_
      have hcont : ContinuousAt (f' x) z :=
        (hf' x hx).continuousOn.continuousAt ((hU' x hx).mem_nhds hz)
      refine (hcont.tendsto.mono_left nhdsWithin_le_nhds).congr' ?_
      filter_upwards [inter_mem_nhdsWithin _ ((hU' x hx).mem_nhds hz)] with w hw
      exact hf'T x hx w ⟨hw.2, hw.1⟩
    · rw [hGdef, glue_of_not_mem hzc]
      exact (hf'T x hx z ⟨hz, hzc⟩).symm
  refine ⟨⋃ x ∈ range c, U' x, G, isOpen_biUnion hU', fun x hx => mem_biUnion hx (hxU' x hx),
    iUnion₂_subset hU'N, ?_, fun y hy => by rw [hGdef, glue_of_not_mem hy.2], fun x hx => ?_⟩
  · refine contDiffOn_of_locally_contDiffOn fun z hz => ?_
    obtain ⟨x, hx, hzx⟩ := mem_iUnion₂.1 hz
    exact ⟨U' x, hU' x hx, hzx, ((hf' x hx).mono inter_subset_right).congr fun w hw =>
      hG x hx w hw.2⟩
  · rw [hG x hx x (hxU' x hx), hf'x x hx]

end QS.CoreAction
