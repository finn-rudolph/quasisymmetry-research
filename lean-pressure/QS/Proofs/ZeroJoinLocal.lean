module

public import QS.Proofs.ZeroJoinEstimates
public import QS.Proofs.ZeroJoinFixed
public import QS.Proofs.ZeroJoinHigh
import QS.Proofs.ZeroJoinMean
import Mathlib.Order.Filter.Finite
import Mathlib.Topology.Order.LeftRightNhds
import Mathlib.Topology.MetricSpace.Thickening

/-! Lane M250, companion 34 (`statements/ZeroPairingJoin.md`). The global estimate of
X155/continuation §4, last paragraph, and the local conclusion.

`eq_zero_on_slab_of_modes` is the summation: the zero mode, the finitely many fixed modes
`0 < |n| ≤ n₀` and the high modes `|n| > n₀`, each `o(F)` with the summable weight
`1/(1+n²)`, give `sup_{D_ε} |v| ≤ F/2` for one small `ε`, hence `v = 0` there. It is stated
for any field `v` and any invariant compact leaf, with the three estimates as hypotheses.
`zeroJoin_local` feeds it `zeroJoin_mean_mode` (`ZeroJoinMean`, proved from
`zeroJoin_orbit_comparison`) and `zeroJoin_fixed_mode`, `zeroJoin_high_modes` on both
sides, and returns an open neighbourhood of the joining leaf on which `K = R`. -/

public section

namespace QS

open Filter Topology Set Metric Real

/-- **The global estimate.** The three mode estimates at one side force `v = 0` on a slab. -/
theorem eq_zero_on_slab_of_modes {o e : E3} (he : ‖e‖ = 1) {S : Set E3} (hScpt : IsCompact S)
    (hS : ∀ x ∈ S, ∀ φ, rotatePoint o e φ x ∈ S) {Ψ : E3 → ℝ} {c r τ : ℝ} {v : E3 → E3}
    (hv : ContinuousOn v (cthickening r S)) {n₀ : ℕ}
    (h0 : ∀ η > 0, ∃ ε₀ > 0, ∀ ε ∈ Ioc 0 ε₀, ∀ M : ℝ,
      (∀ y ∈ joinSlab S o e Ψ c r τ ε, ∀ i, |v y i| ≤ M) →
      ∀ x ∈ joinSlab S o e Ψ c r τ ε, ∀ i, ‖azimuthalMode o e v x i 0‖ ≤ η * M)
    (h1 : ∀ n : ℤ, n ≠ 0 → ∀ η > 0, ∃ ε₀ > 0, ∀ ε ∈ Ioc 0 ε₀, ∀ M : ℝ,
      (∀ y ∈ joinSlab S o e Ψ c r τ ε, ∀ i, |v y i| ≤ M) →
      ∀ x ∈ joinSlab S o e Ψ c r τ ε, ∀ i, ‖azimuthalMode o e v x i n‖ ≤ η * M)
    (h2 : ∀ η > 0, ∃ ε₀ > 0, ∀ ε ∈ Ioc 0 ε₀, ∀ M : ℝ,
      (∀ y ∈ joinSlab S o e Ψ c r τ ε, ∀ i, |v y i| ≤ M) →
      ∀ x ∈ joinSlab S o e Ψ c r τ ε, ∀ i, ∀ n : ℤ, n ≠ 0 → (n₀ : ℤ) ≤ |n| →
        ‖azimuthalMode o e v x i n‖ ≤ η * M / (n : ℝ) ^ 2) :
    ∃ ε > 0, ∀ x ∈ joinSlab S o e Ψ c r τ ε, v x = 0 := by
  set Wt := ∑' n : ℤ, modeWeight n with hWt
  have hWt0 : 0 ≤ Wt := tsum_nonneg fun n => (modeWeight_pos n).le
  set b := 1 / (2 * (Wt + 1)) with hbdef
  have hb : 0 < b := by positivity
  have hsmall : b * Wt ≤ 1 / 2 := by
    rw [hbdef, one_div_mul_eq_div, div_le_div_iff₀ (by positivity) (by norm_num)]
    linarith
  have ev : ∀ {Q : ℝ → Prop}, (∃ ε₀ > 0, ∀ ε ∈ Ioc 0 ε₀, Q ε) → ∀ᶠ ε in 𝓝[>] (0 : ℝ), Q ε :=
    fun ⟨_, hε₀, hQ⟩ => Filter.mem_of_superset (Ioc_mem_nhdsGT hε₀) hQ
  have hη₁ : 0 < b / (1 + (n₀ : ℝ) ^ 2) := by positivity
  have hη₂ : 0 < b / 2 := by positivity
  have E0 := ev (h0 b hb)
  have E1 : ∀ᶠ ε in 𝓝[>] (0 : ℝ), ∀ n ∈ Finset.Icc (-(n₀ : ℤ)) n₀, n ≠ 0 →
      ∀ M : ℝ, (∀ y ∈ joinSlab S o e Ψ c r τ ε, ∀ i, |v y i| ≤ M) →
      ∀ x ∈ joinSlab S o e Ψ c r τ ε, ∀ i,
        ‖azimuthalMode o e v x i n‖ ≤ b / (1 + (n₀ : ℝ) ^ 2) * M := by
    refine (Filter.eventually_all_finset _).2 fun n _ => ?_
    by_cases hn : n = 0
    · exact Filter.Eventually.of_forall fun _ h => absurd hn h
    · filter_upwards [ev (h1 n hn _ hη₁)] with ε hε _ using hε
  have E2 := ev (h2 (b / 2) hη₂)
  obtain ⟨ε, hε0, hε1, hε2, hεpos⟩ :=
    (E0.and (E1.and (E2.and (self_mem_nhdsWithin : ∀ᶠ ε in 𝓝[>] (0 : ℝ), ε ∈ Ioi 0)))).exists
  refine ⟨ε, hεpos, ?_⟩
  have hDsub : joinSlab S o e Ψ c r τ ε ⊆ cthickening r S := fun x hx => hx.1
  obtain ⟨C, hC⟩ := hScpt.cthickening.exists_bound_of_continuousOn hv
  refine eq_zero_of_mode_bounds (fun x hx φ => rotatePoint_mem_joinSlab he hS hx φ)
    (hv.mono hDsub) ⟨C, fun y hy i => ?_⟩ (b := b) hsmall ?_
  · exact (PiLp.norm_apply_le (v y) i).trans (hC y (hDsub hy))
  intro M hM x hx i n
  have hM0 : 0 ≤ M := (abs_nonneg _).trans (hM x hx i)
  rcases eq_or_ne n 0 with rfl | hn
  · rw [modeWeight_zero, mul_one]
    exact hε0 M hM x hx i
  rcases le_or_gt |n| n₀ with hle | hlt
  · have hmem : n ∈ Finset.Icc (-(n₀ : ℤ)) n₀ := Finset.mem_Icc.2 (abs_le.1 hle)
    calc ‖azimuthalMode o e v x i n‖ ≤ b / (1 + (n₀ : ℝ) ^ 2) * M := hε1 n hmem hn M hM x hx i
      _ = b * M * (1 / (1 + (n₀ : ℝ) ^ 2)) := by ring
      _ ≤ b * M * modeWeight n :=
        mul_le_mul_of_nonneg_left (le_modeWeight_of_abs_le hle) (by positivity)
  · calc ‖azimuthalMode o e v x i n‖ ≤ b / 2 * M / (n : ℝ) ^ 2 := hε2 M hM x hx i n hn hlt.le
      _ = b * M / 2 * (1 / (n : ℝ) ^ 2) := by ring
      _ ≤ b * M / 2 * (2 * modeWeight n) :=
        mul_le_mul_of_nonneg_left (inv_sq_le_two_modeWeight hn) (by positivity)
      _ = b * M * modeWeight n := by ring

variable {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {o e : E3} {t₀ : ℝ}

/-- **Local vanishing.** Under the hypotheses of 34, `K = R` on an open set containing the
joining leaf (X155: "K = R on a whole collar"). Uses `zeroJoin_mean_mode`,
`zeroJoin_fixed_mode` and `zeroJoin_high_modes` on both sides. -/
theorem zeroJoin_local (h : ZeroJoinSetting V B p s I Φ K Ψ A a o e t₀) :
    ∃ W : Set E3, IsOpen W ∧ leaf V s t₀ ⊆ W ∧ W ⊆ V ∧
      ∀ x ∈ W, K x = rotationField o e x := by
  set S := leaf V s t₀ with hSdef
  have hKS := eqOn_of_matchesRotationToAllOrders h.flat
  have hSinv : ∀ x ∈ S, ∀ φ, rotatePoint o e φ x ∈ S :=
    rotatePoint_mem_leaf h.action.action h.unit h.action.label_invariant hKS
  have hScpt : IsCompact S := h.band.label.compact t₀ h.mem
  obtain ⟨ψr, -, -, hψr⟩ := h.action.radial
  have hc : ∀ x ∈ S, Ψ x = ψr t₀ := fun x hx => by rw [hψr x hx.1, hx.2]
  have hΨ : ContinuousOn Ψ V := h.action.primitive.smooth.continuousOn
  have hV : IsOpen V := h.band.label.isOpen
  obtain ⟨r₁, hr₁, hr₁V⟩ := hScpt.exists_cthickening_subset_open hV fun x hx => hx.1
  obtain ⟨r₂, hr₂, H0⟩ := zeroJoin_mean_mode h hc
  obtain ⟨r₃, hr₃, H1⟩ := zeroJoin_fixed_mode h hc
  obtain ⟨r₄, hr₄, H2⟩ := zeroJoin_high_modes h hc
  set r := min r₁ (min r₂ (min r₃ r₄)) with hrdef
  have hr : 0 < r := lt_min hr₁ (lt_min hr₂ (lt_min hr₃ hr₄))
  have hrV : cthickening r S ⊆ V := (cthickening_mono (min_le_left _ _) S).trans hr₁V
  have hr2 : r ∈ Ioc 0 r₂ := ⟨hr, (min_le_right _ _).trans (min_le_left _ _)⟩
  have hr3 : r ∈ Ioc 0 r₃ :=
    ⟨hr, (min_le_right _ _).trans ((min_le_right _ _).trans (min_le_left _ _))⟩
  have hr4 : r ∈ Ioc 0 r₄ :=
    ⟨hr, (min_le_right _ _).trans ((min_le_right _ _).trans (min_le_right _ _))⟩
  have hv : ContinuousOn (K - rotationField o e) (cthickening r S) :=
    (h.action.action.generator_smooth.continuousOn.sub
      (contDiff_rotationField o e).continuous.continuousOn).mono hrV
  obtain ⟨W, hWo, hSW, hWV, hW⟩ := exists_open_of_slabs h.unit hΨ hSinv hr hrV hc
    (v := K - rotationField o e) fun τ hτ => by
      obtain ⟨n₀, hn₀⟩ := H2 r hr4 τ hτ
      exact eq_zero_on_slab_of_modes h.unit hScpt hSinv hv (H0 r hr2 τ hτ)
        (H1 r hr3 τ hτ) hn₀
  exact ⟨W, hWo, hSW, hWV, fun x hx => sub_eq_zero.1 (hW x hx)⟩

end QS
