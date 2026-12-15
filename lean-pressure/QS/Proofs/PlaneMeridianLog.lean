module

public import Mathlib.Analysis.SpecialFunctions.Complex.Log
public import Mathlib.Topology.Connected.LocallyConnected
public import Mathlib.Topology.Connected.PathConnected
import Mathlib.Analysis.SpecialFunctions.Complex.LogBounds
import Mathlib.Analysis.Complex.Tietze
import Mathlib.Analysis.Complex.CoveringMap
import Mathlib.Topology.Homotopy.Lifting
import Mathlib.Analysis.Convex.Contractible
import Mathlib.AlgebraicTopology.FundamentalGroupoid.SimplyConnected
import Mathlib.Analysis.Normed.Module.Convex

/-! Planar lemmas on continuous logarithms, for `QS.PreferredPlane_meridian`.

* `PlaneMeridian_two_loops`: two disjoint compact connected sets `A` and `c A` with `|c| = 1`,
  on which the identity has no continuous logarithm, do not exist.
* `PlaneMeridian_no_log`: the identity has no continuous logarithm on a closed set containing
  the frontier of a compact neighbourhood of `0` (Tietze extension and lifting on `ℂ`). -/

namespace QS

open Complex Set Metric Topology
open scoped Real

/-- A continuous function on a preconnected space whose exponential is constant is constant. -/
public theorem PlaneMeridian_exp_const {X : Type*} [TopologicalSpace X] [PreconnectedSpace X]
    {F : X → ℂ} (hF : Continuous F) (h : ∀ x y, exp (F x) = exp (F y)) (x y : X) :
    F x = F y :=
  Complex.isCoveringMap_exp.const_of_comp hF (fun a a' => Subtype.ext (h a a')) x y

/-- A continuous logarithm passes to a nearby function. -/
public theorem PlaneMeridian_log_step {A : Set ℂ} {f f' : ℂ → ℂ} (hf : ContinuousOn f A)
    (hf' : ContinuousOn f' A) (hlog : ∃ g : ℂ → ℂ, ContinuousOn g A ∧ ∀ z ∈ A, exp (g z) = f z)
    (hclose : ∀ z ∈ A, ‖f' z - f z‖ < ‖f z‖) :
    ∃ g : ℂ → ℂ, ContinuousOn g A ∧ ∀ z ∈ A, exp (g z) = f' z := by
  obtain ⟨g, hg, hgf⟩ := hlog
  have hf0 : ∀ z ∈ A, f z ≠ 0 := by
    intro z hz h
    have := hclose z hz
    rw [h, norm_zero] at this
    exact (norm_nonneg _).not_gt this
  have hre : ∀ z ∈ A, 0 < (f' z / f z).re := by
    intro z hz
    have h1 : ‖f' z / f z - 1‖ < 1 := by
      rw [show f' z / f z - 1 = (f' z - f z) / f z by field_simp [hf0 z hz], norm_div,
        div_lt_one (norm_pos_iff.2 (hf0 z hz))]
      exact hclose z hz
    have h2 := Complex.abs_re_le_norm (f' z / f z - 1)
    rw [sub_re, one_re] at h2
    have := neg_abs_le ((f' z / f z).re - 1)
    linarith
  have hne : ∀ z ∈ A, f' z / f z ≠ 0 := fun z hz h => by
    have := hre z hz; rw [h, zero_re] at this; exact lt_irrefl _ this
  refine ⟨fun z => g z + log (f' z / f z), hg.add ?_, ?_⟩
  · exact ContinuousOn.clog (hf'.div hf hf0) (fun z hz => Or.inl (hre z hz))
  · intro z hz
    rw [exp_add, exp_log (hne z hz), hgf z hz]
    field_simp [hf0 z hz]

/-- Moving the base point by less than its distance to `A` keeps a logarithm of `z - p`. -/
public theorem PlaneMeridian_log_shift {A : Set ℂ} {p p' : ℂ} (h : ∀ z ∈ A, ‖p' - p‖ < ‖z - p‖)
    (hlog : ∃ g : ℂ → ℂ, ContinuousOn g A ∧ ∀ z ∈ A, exp (g z) = z - p) :
    ∃ g : ℂ → ℂ, ContinuousOn g A ∧ ∀ z ∈ A, exp (g z) = z - p' := by
  refine PlaneMeridian_log_step (f := fun z => z - p) (by fun_prop) (by fun_prop) hlog ?_
  intro z hz
  rw [show z - p' - (z - p) = -(p' - p) by ring, norm_neg]
  exact h z hz

/-- On a preconnected set avoiding the closed set `A`, the existence of a logarithm of `z - p`
on `A` does not depend on `p`. -/
public theorem PlaneMeridian_log_const {A D : Set ℂ} (hA : IsClosed A) (hD : IsPreconnected D)
    (hDA : D ⊆ Aᶜ) {x y : ℂ} (hx : x ∈ D) (hy : y ∈ D)
    (hlog : ∃ g : ℂ → ℂ, ContinuousOn g A ∧ ∀ z ∈ A, exp (g z) = z - x) :
    ∃ g : ℂ → ℂ, ContinuousOn g A ∧ ∀ z ∈ A, exp (g z) = z - y := by
  let P : ℂ → Prop := fun p => ∃ g : ℂ → ℂ, ContinuousOn g A ∧ ∀ z ∈ A, exp (g z) = z - p
  have key := hD.induction₂ (fun a b => P a ↔ P b) ?_ ?_ ?_ hx hy
  · exact key.1 hlog
  · intro a ha
    obtain ⟨r, hr, hball⟩ := Metric.isOpen_iff.1 hA.isOpen_compl a (hDA ha)
    have hfar : ∀ z ∈ A, r ≤ ‖z - a‖ := by
      intro z hz
      by_contra hlt
      push Not at hlt
      exact hball (mem_ball_iff_norm.2 hlt) hz
    apply mem_nhdsWithin_of_mem_nhds
    filter_upwards [ball_mem_nhds a (half_pos hr)] with b hb
    rw [mem_ball_iff_norm] at hb
    constructor
    · intro hP
      exact PlaneMeridian_log_shift (fun z hz => by linarith [hfar z hz]) hP
    · intro hP
      refine PlaneMeridian_log_shift (fun z hz => ?_) hP
      have h1 := hfar z hz
      have h2 : ‖z - a‖ ≤ ‖z - b‖ + ‖b - a‖ := by
        calc ‖z - a‖ = ‖(z - b) + (b - a)‖ := by ring_nf
          _ ≤ ‖z - b‖ + ‖b - a‖ := norm_add_le _ _
      rw [show a - b = -(b - a) by ring, norm_neg]
      linarith
  · intro a b c _ _ _ h1 h2
    exact h1.trans h2
  · intro a b _ _ h
    exact h.symm

/-- Far from `A` the function `z - q` has a logarithm on `A`. -/
public theorem PlaneMeridian_log_far {A : Set ℂ} {q : ℂ} (h : ∀ z ∈ A, 2 * ‖z‖ < ‖q‖) :
    ∃ g : ℂ → ℂ, ContinuousOn g A ∧ ∀ z ∈ A, exp (g z) = z - q := by
  by_cases hA : A.Nonempty
  swap
  · refine ⟨fun _ => 0, continuousOn_const, fun z hz => (hA ⟨z, hz⟩).elim⟩
  obtain ⟨z₀, hz₀⟩ := hA
  have hq : q ≠ 0 := by
    intro h0
    have := h z₀ hz₀
    rw [h0, norm_zero] at this
    linarith [norm_nonneg z₀]
  have hre : ∀ z ∈ A, 0 < (1 - z / q).re := by
    intro z hz
    have h1 : ‖z / q‖ < 1 := by
      rw [norm_div, div_lt_one (norm_pos_iff.2 hq)]
      linarith [h z hz, norm_nonneg z]
    have h2 := Complex.abs_re_le_norm (z / q)
    rw [sub_re, one_re]
    have := le_abs_self (z / q).re
    linarith
  refine ⟨fun z => log (-q) + log (1 - z / q), continuousOn_const.add ?_, ?_⟩
  · exact ContinuousOn.clog (by fun_prop) (fun z hz => Or.inl (hre z hz))
  · intro z hz
    have hne : 1 - z / q ≠ 0 := fun h0 => by
      have := hre z hz; rw [h0, zero_re] at this; exact lt_irrefl _ this
    rw [exp_add, exp_log (neg_ne_zero.2 hq), exp_log hne]
    field_simp
    ring

/-- A point of the closure of a component of an open set, lying in the open set, lies in the
component. -/
theorem PlaneMeridian_closure_component {F : Set ℂ} (hF : IsOpen F) {x p : ℂ} (hp : p ∈ F)
    (hcl : p ∈ closure (connectedComponentIn F x)) : p ∈ connectedComponentIn F x := by
  have hnhds : connectedComponentIn F p ∈ 𝓝 p := connectedComponentIn_mem_nhds (hF.mem_nhds hp)
  obtain ⟨y, hy1, hy2⟩ := mem_closure_iff_nhds.1 hcl _ hnhds
  rw [connectedComponentIn_eq hy2, ← connectedComponentIn_eq hy1]
  exact mem_connectedComponentIn hp

/-- A connected set meeting `{|z| ≥ max_A |z|}` lies outside the component of `0` in the
complement of `A`, when the identity has no logarithm on `A`. -/
theorem PlaneMeridian_outside {A B : Set ℂ} (hA : IsClosed A)
    (hlog : ¬ ∃ g : ℂ → ℂ, ContinuousOn g A ∧ ∀ z ∈ A, exp (g z) = z)
    (hAB : Disjoint A B) (hB : IsPreconnected B) {b : ℂ} (hb : b ∈ B)
    (hbig : ∀ z ∈ A, ‖z‖ ≤ ‖b‖) (h0 : (0 : ℂ) ∉ A) :
    ∀ x ∈ B, x ∉ connectedComponentIn Aᶜ 0 := by
  intro x hxB hxU
  have hBA : B ⊆ Aᶜ := fun y hy hyA => hAB.ne_of_mem hyA hy rfl
  have hBU : B ⊆ connectedComponentIn Aᶜ 0 := by
    rw [connectedComponentIn_eq hxU]
    exact hB.subset_connectedComponentIn hxB hBA
  have hbU := hBU hb
  -- `A` is nonempty, so `b ≠ 0`
  have hAne : A.Nonempty := by
    by_contra hne
    exact hlog ⟨fun _ => 0, continuousOn_const, fun z hz => (hne ⟨z, hz⟩).elim⟩
  obtain ⟨a, ha⟩ := hAne
  have hapos : 0 < ‖a‖ := norm_pos_iff.2 (fun h => h0 (h ▸ ha))
  have hbpos : 0 < ‖b‖ := lt_of_lt_of_le hapos (hbig a ha)
  -- the segment from `b` to `3 b` avoids `A`
  have hseg : segment ℝ b ((3 : ℂ) * b) ⊆ Aᶜ := by
    intro y hy hyA
    obtain ⟨s, u, hs, hu, hsu, rfl⟩ := hy
    have hyb : s • b + u • ((3 : ℂ) * b) = ((s + 3 * u : ℝ) : ℂ) * b := by
      rw [Complex.real_smul, Complex.real_smul]; push_cast; ring
    rw [hyb] at hyA
    have hle := hbig _ hyA
    rw [norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (by linarith)] at hle
    have hu0 : u = 0 := by nlinarith
    have hs1 : s = 1 := by linarith
    rw [hu0, hs1] at hyA
    have : ((1 + 3 * 0 : ℝ) : ℂ) * b = b := by push_cast; ring
    rw [this] at hyA
    exact (hBA hb) hyA
  have hD : IsPreconnected (connectedComponentIn Aᶜ 0 ∪ segment ℝ b ((3 : ℂ) * b)) :=
    IsPreconnected.union b hbU (left_mem_segment ℝ _ _) isPreconnected_connectedComponentIn
      (convex_segment _ _).isPreconnected
  have hDA : connectedComponentIn Aᶜ 0 ∪ segment ℝ b ((3 : ℂ) * b) ⊆ Aᶜ :=
    union_subset (connectedComponentIn_subset _ _) hseg
  have hfar := PlaneMeridian_log_far (A := A) (q := (3 : ℂ) * b) (fun z hz => by
    rw [norm_mul, show ‖(3 : ℂ)‖ = 3 by simp]
    linarith [hbig z hz])
  have h0' := PlaneMeridian_log_const hA hD hDA (Or.inr (right_mem_segment ℝ _ _))
    (Or.inl (mem_connectedComponentIn (show (0 : ℂ) ∈ Aᶜ from h0))) hfar
  apply hlog
  simpa using h0'

/-- **Two loops.** There are no two disjoint compact connected sets `A` and `c A` with
`|c| = 1` on which the identity has no continuous logarithm. -/
public theorem PlaneMeridian_two_loops {A : Set ℂ} (hA : IsCompact A) (hAc : IsPreconnected A)
    (hlog : ¬ ∃ g : ℂ → ℂ, ContinuousOn g A ∧ ∀ z ∈ A, exp (g z) = z) {c : ℂ} (hc : ‖c‖ = 1)
    (hdisj : ∀ a ∈ A, ∀ a' ∈ A, a ≠ c * a') : False := by
  have hc0 : c ≠ 0 := fun h => by rw [h, norm_zero] at hc; exact zero_ne_one hc
  have hAne : A.Nonempty := by
    by_contra hne
    exact hlog ⟨fun _ => 0, continuousOn_const, fun z hz => (hne ⟨z, hz⟩).elim⟩
  obtain ⟨a₀, ha₀, hmax⟩ := hA.exists_isMaxOn hAne continuous_norm.continuousOn
  have h0A : (0 : ℂ) ∉ A := fun h => hdisj 0 h 0 h (by ring)
  set B : Set ℂ := (fun z => c * z) '' A with hBdef
  have hBc : IsCompact B := hA.image (by fun_prop)
  have hBp : IsPreconnected B := hAc.image _ (by fun_prop)
  have hAB : Disjoint A B := by
    rw [Set.disjoint_left]
    rintro x hx ⟨a', ha', hxa⟩
    exact hdisj x hx a' ha' hxa.symm
  have h0B : (0 : ℂ) ∉ B := by
    rintro ⟨a, ha, h⟩
    exact h0A ((mul_eq_zero.1 h).resolve_left hc0 ▸ ha)
  have hlogB : ¬ ∃ g : ℂ → ℂ, ContinuousOn g B ∧ ∀ z ∈ B, exp (g z) = z := by
    rintro ⟨g, hg, hgz⟩
    apply hlog
    refine ⟨fun z => g (c * z) - log c, ?_, ?_⟩
    · exact (hg.comp (by fun_prop) (fun z hz => ⟨z, hz, rfl⟩)).sub continuousOn_const
    · intro z hz
      rw [exp_sub, hgz _ ⟨z, hz, rfl⟩, exp_log hc0]
      field_simp
  have hnormB : ∀ z ∈ B, ‖z‖ ≤ ‖a₀‖ := by
    rintro _ ⟨a, ha, rfl⟩
    rw [norm_mul, hc, one_mul]
    exact hmax ha
  have hca₀ : c * a₀ ∈ B := ⟨a₀, ha₀, rfl⟩
  have hBout := PlaneMeridian_outside hA.isClosed hlog hAB hBp hca₀
    (fun z hz => by rw [norm_mul, hc, one_mul]; exact hmax hz) h0A
  have hAout := PlaneMeridian_outside hBc.isClosed hlogB hAB.symm hAc ha₀ hnormB h0B
  set U := connectedComponentIn Aᶜ 0 with hU
  set U' := connectedComponentIn Bᶜ 0 with hU'
  have hUU' : U ⊆ U' := by
    refine isPreconnected_connectedComponentIn.subset_connectedComponentIn
      (mem_connectedComponentIn (show (0 : ℂ) ∈ Aᶜ from h0A)) ?_
    intro y hyU hyB
    exact hBout y hyB hyU
  have hU'U : U' ⊆ U := by
    refine isPreconnected_connectedComponentIn.subset_connectedComponentIn
      (mem_connectedComponentIn (show (0 : ℂ) ∈ Bᶜ from h0B)) ?_
    intro y hyU hyA
    exact hAout y hyA hyU
  have hUeq : U = U' := hUU'.antisymm hU'U
  have hUopen : IsOpen U := hA.isClosed.isOpen_compl.connectedComponentIn
  have hUclosed : IsClosed U := by
    refine closure_subset_iff_isClosed.1 (fun p hp => ?_)
    by_cases hpA : p ∈ A
    · have hpB : p ∉ B := fun h => hAB.ne_of_mem hpA h rfl
      rw [hUeq] at hp ⊢
      exact PlaneMeridian_closure_component hBc.isClosed.isOpen_compl hpB hp
    · exact PlaneMeridian_closure_component hA.isClosed.isOpen_compl hpA hp
  have hUuniv : U = univ :=
    (IsClopen.eq_univ ⟨hUclosed, hUopen⟩ ⟨0, mem_connectedComponentIn (show (0 : ℂ) ∈ Aᶜ from h0A)⟩)
  have : a₀ ∈ U := hUuniv ▸ mem_univ a₀
  exact (connectedComponentIn_subset _ _ this) ha₀

/-- **No logarithm on a separating frontier.** If `K` is a compact neighbourhood of `0` and the
closed set `F` contains its frontier, the identity has no continuous logarithm on `F`. -/
public theorem PlaneMeridian_no_log {K F : Set ℂ} (hK : IsCompact K) (h0 : K ∈ 𝓝 (0 : ℂ))
    (hF : IsClosed F) (hfr : frontier K ⊆ F)
    (hlog : ∃ g : ℂ → ℂ, ContinuousOn g F ∧ ∀ z ∈ F, exp (g z) = z) : False := by
  obtain ⟨g, hg, hgz⟩ := hlog
  obtain ⟨G, hG⟩ := ContinuousMap.exists_restrict_eq hF ⟨F.domRestrict g, hg.domRestrict⟩
  have hGg : ∀ z ∈ F, G z = g z := fun z hz => by
    have := congrArg (fun f : C(F, ℂ) => f ⟨z, hz⟩) hG
    exact this
  classical
  let u : ℂ → ℂ := fun z => if z ∈ K then exp (G z) else z
  have hu : Continuous u := by
    refine Continuous.if (fun z hz => ?_) (by fun_prop) continuous_id
    have hzF : z ∈ F := hfr hz
    rw [hGg z hzF, hgz z hzF]
  have hK0 : (0 : ℂ) ∈ K := mem_of_mem_nhds h0
  have hu0 : ∀ z, u z ≠ 0 := by
    intro z
    simp only [u]
    split_ifs with hz
    · exact exp_ne_zero _
    · rintro rfl; exact hz hK0
  obtain ⟨L, ⟨-, hL⟩, -⟩ := Complex.isCoveringMapOn_exp.existsUnique_continuousMap_lifts
    ⟨u, hu⟩ (a₀ := 0) (e₀ := log (u 0)) (by simp [exp_log (hu0 0)]) (fun a => hu0 a)
  have hLu : ∀ z, exp (L z) = u z := fun z => congrFun hL z
  obtain ⟨R₀, hR₀⟩ := hK.isBounded.subset_ball 0
  set R : ℝ := max R₀ 1 with hRdef
  have hR : 0 < R := lt_of_lt_of_le one_pos (le_max_right _ _)
  have hout : ∀ θ : ℝ, (R : ℂ) * exp (θ * I) ∉ K := by
    intro θ hmem
    have := hR₀ hmem
    rw [mem_ball_zero_iff, norm_mul, norm_exp_ofReal_mul_I, mul_one, Complex.norm_real,
      Real.norm_eq_abs, abs_of_pos hR] at this
    linarith [le_max_left R₀ 1]
  let Φ : ℝ → ℂ := fun θ => L ((R : ℂ) * exp (θ * I)) - (Real.log R + θ * I)
  have hΦc : Continuous Φ := by fun_prop
  have hΦ : ∀ θ, exp (Φ θ) = 1 := by
    intro θ
    simp only [Φ]
    rw [exp_sub, hLu]
    simp only [u, hout θ, ↓reduceIte]
    rw [exp_add, ← ofReal_exp, Real.exp_log hR]
    exact div_self (mul_ne_zero (ofReal_ne_zero.2 hR.ne') (exp_ne_zero _))
  have h := PlaneMeridian_exp_const hΦc (fun x y => by rw [hΦ, hΦ]) 0 (2 * π)
  simp only [Φ] at h
  have e1 : exp (((2 * π : ℝ) : ℂ) * I) = 1 := by push_cast; exact exp_two_pi_mul_I
  rw [e1, ofReal_zero, zero_mul, Complex.exp_zero] at h
  have h2 : ((2 * π : ℝ) : ℂ) * I = 0 := by linear_combination h
  rcases mul_eq_zero.1 h2 with h3 | h3
  · rw [ofReal_eq_zero] at h3; linarith [Real.pi_pos]
  · exact I_ne_zero h3

end QS
