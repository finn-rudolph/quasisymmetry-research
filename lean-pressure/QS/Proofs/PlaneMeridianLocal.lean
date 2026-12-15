module

public import Mathlib.Analysis.Calculus.ContDiff.Defs
public import Mathlib.Analysis.Complex.Basic
public import Mathlib.Topology.Connected.PathConnected
import Mathlib.Analysis.Calculus.ContDiff.RCLike
import Mathlib.Analysis.Calculus.Implicit
import Mathlib.Topology.Connected.Clopen

/-! The level curve of `QS.PreferredPlane_meridian` is locally path connected, by the implicit
function theorem, hence path connected; and it contains the frontier of the sublevel region. -/

namespace QS

open Set Metric Topology Filter

/-- **Local path connectivity** of a regular level set: points of the level set near `b` are
joined to `b` inside the level set and inside any prescribed neighbourhood of `b`. -/
public theorem PlaneMeridian_local {Ω : Set ℂ} {σ : ℂ → ℝ} {t : ℝ} (hΩ : IsOpen Ω)
    (hσ : ContDiffOn ℝ 1 σ Ω) (hreg : ∀ w ∈ Ω, σ w = t → fderiv ℝ σ w ≠ 0)
    {b : ℂ} (hb : b ∈ Ω) (hbt : σ b = t) {V : Set ℂ} (hV : V ∈ 𝓝 b) :
    ∀ᶠ w in 𝓝 b, w ∈ Ω → σ w = t → JoinedIn ({w | w ∈ Ω ∧ σ w = t} ∩ V) b w := by
  set f' := fderiv ℝ σ b with hf'
  have hcd : ContDiffAt ℝ 1 σ b := hσ.contDiffAt (hΩ.mem_nhds hb)
  have hdiff : DifferentiableAt ℝ σ b := hcd.differentiableAt one_ne_zero
  have hstrict : HasStrictFDerivAt σ f' b := hcd.hasStrictFDerivAt hdiff.hasFDerivAt one_ne_zero
  have hsurj : f'.range = ⊤ := by
    have hne := hreg b hb hbt
    obtain ⟨v, hv⟩ : ∃ v, f' v ≠ 0 := by
      by_contra h
      push Not at h
      exact hne (ContinuousLinearMap.ext h)
    rw [eq_top_iff]
    intro y _
    refine ⟨((y / f' v : ℝ) • v), ?_⟩
    show f' ((y / f' v) • v) = y
    rw [map_smul, smul_eq_mul, div_mul_cancel₀ _ hv]
  set φ := hstrict.implicitToOpenPartialHomeomorph σ f' hsurj with hφ
  have hφb : φ b = (t, 0) := by
    rw [hφ, hstrict.implicitToOpenPartialHomeomorph_self, hbt]
  have hbsrc : b ∈ φ.source := hstrict.mem_implicitToOpenPartialHomeomorph_source hsurj
  have htgt : ((t, 0) : ℝ × f'.ker) ∈ φ.target := hφb ▸ φ.map_source hbsrc
  have hT : φ.target ∩ φ.symm ⁻¹' (Ω ∩ V) ∈ 𝓝 ((t, 0) : ℝ × f'.ker) := by
    apply inter_mem (φ.open_target.mem_nhds htgt)
    apply φ.continuousAt_symm htgt
    rw [← hφb, φ.left_inv hbsrc]
    exact inter_mem (hΩ.mem_nhds hb) hV
  obtain ⟨ε, hε, hball⟩ := Metric.mem_nhds_iff.1 hT
  have hev : ∀ᶠ w in 𝓝 b, w ∈ φ.source ∧ φ w ∈ ball ((t, 0) : ℝ × f'.ker) ε := by
    have h1 : ∀ᶠ w in 𝓝 b, w ∈ φ.source := φ.open_source.mem_nhds hbsrc
    have hc := φ.continuousAt hbsrc
    rw [ContinuousAt, hφb] at hc
    exact h1.and (hc (ball_mem_nhds _ hε))
  filter_upwards [hev] with w ⟨hws, hwb⟩ hwΩ hwt
  set k : f'.ker := (φ w).2 with hk
  have hφw : φ w = (t, k) := by
    refine Prod.ext ?_ rfl
    rw [hφ, hstrict.implicitToOpenPartialHomeomorph_fst, hwt]
  have hkε : ‖k‖ < ε := by
    rw [hφw, mem_ball, Prod.dist_eq, dist_self, dist_zero_right] at hwb
    exact lt_of_le_of_lt (le_max_right _ _) hwb
  have hmem : ∀ s ∈ unitInterval, ((t, s • k) : ℝ × f'.ker) ∈ φ.target ∩ φ.symm ⁻¹' (Ω ∩ V) := by
    intro s hs
    apply hball
    rw [mem_ball, Prod.dist_eq, dist_self, dist_zero_right, norm_smul, Real.norm_eq_abs,
      abs_of_nonneg hs.1]
    refine max_lt hε (lt_of_le_of_lt ?_ hkε)
    calc s * ‖k‖ ≤ 1 * ‖k‖ := mul_le_mul_of_nonneg_right hs.2 (norm_nonneg _)
      _ = ‖k‖ := one_mul _
  refine JoinedIn.ofLine (f := fun s : ℝ => φ.symm (t, s • k)) ?_ ?_ ?_ ?_
  · refine φ.continuousOn_symm.comp (by fun_prop) (fun s hs => (hmem s hs).1)
  · simp only [zero_smul]
    rw [← hφb, φ.left_inv hbsrc]
  · simp only [one_smul]
    rw [← hφw, φ.left_inv hws]
  · rintro _ ⟨s, hs, rfl⟩
    obtain ⟨htg, hΩV⟩ := hmem s hs
    refine ⟨⟨hΩV.1, ?_⟩, hΩV.2⟩
    have h1 := φ.right_inv htg
    have h2 := congrArg Prod.fst h1
    rw [hφ, hstrict.implicitToOpenPartialHomeomorph_fst] at h2
    exact h2

/-- A connected regular level set is path connected. -/
public theorem PlaneMeridian_joined {Ω : Set ℂ} {σ : ℂ → ℝ} {t : ℝ} (hΩ : IsOpen Ω)
    (hσ : ContDiffOn ℝ 1 σ Ω) (hreg : ∀ w ∈ Ω, σ w = t → fderiv ℝ σ w ≠ 0)
    (hconn : IsPreconnected {w | w ∈ Ω ∧ σ w = t}) {x y : ℂ}
    (hx : x ∈ {w | w ∈ Ω ∧ σ w = t}) (hy : y ∈ {w | w ∈ Ω ∧ σ w = t}) :
    JoinedIn {w | w ∈ Ω ∧ σ w = t} x y := by
  refine hconn.induction₂ (fun a b => JoinedIn {w | w ∈ Ω ∧ σ w = t} a b) ?_
    (fun _ _ _ _ _ _ h1 h2 => h1.trans h2) (fun _ _ _ _ h => h.symm) hx hy
  intro a ha
  have h := PlaneMeridian_local hΩ hσ hreg ha.1 ha.2 (univ_mem (f := 𝓝 a))
  rw [eventually_nhdsWithin_iff]
  filter_upwards [h] with w hw hwL
  exact (hw hwL.1 hwL.2).mono inter_subset_left

/-- The frontier of the sublevel region lies on the level set. -/
public theorem PlaneMeridian_frontier {Ω : Set ℂ} {σ : ℂ → ℝ} {t : ℝ} (hΩ : IsOpen Ω)
    (hσ : ContinuousOn σ Ω) (hcpt : IsCompact (insert 0 {w | w ∈ Ω ∧ σ w ≤ t}))
    (hnhds : insert 0 {w | w ∈ Ω ∧ σ w ≤ t} ∈ 𝓝 (0 : ℂ)) :
    frontier (insert 0 {w | w ∈ Ω ∧ σ w ≤ t}) ⊆ {w | w ∈ Ω ∧ σ w = t} := by
  intro p hp
  have hpK : p ∈ insert (0 : ℂ) {w | w ∈ Ω ∧ σ w ≤ t} :=
    hcpt.isClosed.closure_subset (frontier_subset_closure hp)
  have hpint : p ∉ interior (insert (0 : ℂ) {w | w ∈ Ω ∧ σ w ≤ t}) := hp.2
  rcases hpK with rfl | ⟨hpΩ, hpt⟩
  · exact (hpint (mem_interior_iff_mem_nhds.2 hnhds)).elim
  · refine ⟨hpΩ, le_antisymm hpt ?_⟩
    by_contra hlt
    push Not at hlt
    apply hpint
    rw [mem_interior_iff_mem_nhds]
    have hc : ContinuousAt σ p := hσ.continuousAt (hΩ.mem_nhds hpΩ)
    filter_upwards [hΩ.mem_nhds hpΩ, hc.eventually (gt_mem_nhds hlt)] with w hw1 hw2
    exact Or.inr ⟨hw1, hw2.le⟩

end QS
