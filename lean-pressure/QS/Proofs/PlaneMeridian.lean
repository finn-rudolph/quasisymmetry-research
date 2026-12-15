module

public import QS.Defs.Marking
public import Mathlib.Analysis.Calculus.ContDiff.Defs
public import Mathlib.Analysis.Complex.Basic
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import QS.Proofs.PlaneMeridianLog
import QS.Proofs.PlaneMeridianLocal
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.Analysis.Complex.CoveringMap
import Mathlib.Topology.Homotopy.Lifting
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Equiv
import Mathlib.Topology.Connected.PathConnected

/-! Proof of the planar lemma `QS.PreferredPlane_meridian` (used for companion 42).

Work in `ℂ` and in the log plane `L̃ = exp⁻¹ L`. Fix `z₀ ∈ L̃` and let `S` be the subgroup of
`n ∈ ℤ` such that `z₀` and `z₀ + 2πi n` are joined in `L̃`. A path from `z₀` to `z₀ + 2πi`
in `L̃` is the required loop of winding one. Suppose `1 ∉ S`.

* `S = 0`: lifting paths of the (path connected) level curve gives a continuous logarithm of
  the identity on `L`, which contains the frontier of the compact neighbourhood `K` of `0`.
  This is impossible (`PlaneMeridian_no_log`).
* `n ∈ S`, `n ≥ 2`: the set `A = exp(γ/n)` along a joining path `γ` winds once, and `A` and
  `e^{2πi/n} A` meet (`PlaneMeridian_two_loops`). A meeting point gives `1 + n m ∈ S`, so
  `1 ∈ S`. -/

namespace QS

open Complex Set Metric Topology Filter
open scoped Real

/-- The level set in the log plane is invariant under `2πi ℤ`, and so is joinedness. -/
theorem PlaneMeridian_translate {Lt : Set ℂ} {c : ℂ}
    (hper : ∀ z ∈ Lt, ∀ k : ℤ, z + k * c ∈ Lt) {x y : ℂ} (k : ℤ)
    (h : JoinedIn Lt x y) : JoinedIn Lt (x + k * c) (y + k * c) := by
  have := h.map (f := fun z => z + k * c) (by fun_prop)
  refine this.mono ?_
  rintro _ ⟨z, hz, rfl⟩
  exact hper z hz k

/-- Lifting a path in a set avoiding `0` through `exp`. -/
theorem PlaneMeridian_lift {F : Set ℂ} (hF : (0 : ℂ) ∉ F) {x y : ℂ} (h : JoinedIn F x y)
    {z : ℂ} (hz : exp z = x) : ∃ ζ, exp ζ = y ∧ JoinedIn (exp ⁻¹' F) z ζ := by
  let γ := h.somePath
  have hγ := h.somePath_mem
  let γ' : C(unitInterval, {w : ℂ // w ≠ 0}) :=
    ⟨fun s => ⟨γ s, fun h0 => hF (h0 ▸ hγ s)⟩, by fun_prop⟩
  obtain ⟨Γ, hΓ, hΓ0⟩ := Complex.isCoveringMap_exp.exists_path_lifts γ' z
    (Subtype.ext (by simp [γ', γ, hz]))
  have hΓe : ∀ s, exp (Γ s) = γ s := fun s => congrArg Subtype.val (congrFun hΓ s)
  refine ⟨Γ 1, by rw [hΓe]; exact γ.target, ?_⟩
  refine ⟨{ toContinuousMap := Γ, source' := hΓ0, target' := rfl }, fun s => ?_⟩
  show exp (Γ s) ∈ F
  rw [hΓe]
  exact hγ s

/-- Points of a path in `F` are joined to its start in `F`. -/
theorem PlaneMeridian_joined_path {F : Set ℂ} {x y : ℂ} (γ : Path x y) (hγ : ∀ s, γ s ∈ F)
    (s : unitInterval) : JoinedIn F x (γ s) := by
  refine JoinedIn.ofLine (f := fun u : ℝ => γ.extend (u * s))
    (γ.continuous_extend.comp (continuous_id.mul continuous_const)).continuousOn
    (by simp) (by simp) ?_
  rintro _ ⟨u, -, rfl⟩
  simp only [Path.extend]
  exact hγ _

/-- The case `n ∈ S` with `n ≥ 2`: some `1 + n m` lies in `S`. -/
theorem PlaneMeridian_step {Lt : Set ℂ} (hper : ∀ z ∈ Lt, ∀ k : ℤ, z + k * (2 * π * I) ∈ Lt)
    {z₀ : ℂ} {n : ℤ} (hn : 2 ≤ n) (hJ : JoinedIn Lt z₀ (z₀ + n * (2 * π * I))) :
    ∃ m : ℤ, JoinedIn Lt z₀ (z₀ + ((1 + n * m : ℤ) : ℂ) * (2 * π * I)) := by
  by_contra hno
  push Not at hno
  have hc1 : exp (2 * π * I) = 1 := exp_two_pi_mul_I
  have hc0 : (2 * π * I : ℂ) ≠ 0 := by simp [Real.pi_ne_zero, I_ne_zero]
  generalize hc : 2 * π * I = c at hper hJ hno hc1 hc0
  let γ := hJ.somePath
  have hγ := hJ.somePath_mem
  have hn0 : (n : ℂ) ≠ 0 := by exact_mod_cast (show n ≠ 0 by omega)
  have hjoin : ∀ s, JoinedIn Lt z₀ (γ s) := PlaneMeridian_joined_path γ hγ
  refine PlaneMeridian_two_loops (A := range fun s => exp (γ s / n))
    (isCompact_range (by fun_prop)) (isPreconnected_range (by fun_prop)) ?_
    (c := exp (c / n)) ?_ ?_
  · rintro ⟨g, hg, hgz⟩
    let F : unitInterval → ℂ := fun s => g (exp (γ s / n)) - γ s / n
    have hFc : Continuous F :=
      (hg.comp_continuous (by fun_prop) (fun s => mem_range_self s)).sub (by fun_prop)
    have hFe : ∀ s, exp (F s) = 1 := by
      intro s
      simp only [F]
      rw [Complex.exp_sub, hgz _ (mem_range_self s)]
      exact div_self (exp_ne_zero _)
    have h01 := PlaneMeridian_exp_const hFc (fun x y => by rw [hFe, hFe]) 0 1
    simp only [F, γ.source, γ.target] at h01
    have e1 : (z₀ + n * c) / n = z₀ / n + c := by field_simp
    have e2 : exp (z₀ / n + c) = exp (z₀ / n) := by
      rw [Complex.exp_add, hc1, mul_one]
    rw [e1, e2] at h01
    exact hc0 (by linear_combination h01)
  · have : c / n = ((2 * π / n : ℝ) : ℂ) * I := by rw [← hc]; push_cast; ring
    rw [this, norm_exp_ofReal_mul_I]
  · rintro _ ⟨s, rfl⟩ _ ⟨s', rfl⟩ heq
    rw [← Complex.exp_add] at heq
    obtain ⟨m, hm⟩ := Complex.exp_eq_exp_iff_exists_int.1 heq
    rw [hc] at hm
    have hγs : γ s = γ s' + ((1 + n * m : ℤ) : ℂ) * c := by
      have h2 := congrArg (fun w => w * (n : ℂ)) hm
      simp only [add_mul, div_mul_cancel₀ _ hn0] at h2
      push_cast
      linear_combination h2
    have h1 := PlaneMeridian_translate hper (1 + n * m) (hjoin s')
    rw [← hγs] at h1
    exact hno m ((hjoin s).trans h1.symm)

/-- The case `S = 0` is impossible. -/
theorem PlaneMeridian_zero {Ω : Set ℂ} {σ : ℂ → ℝ} {t : ℝ} (hΩ : IsOpen Ω)
    (h0 : (0 : ℂ) ∉ Ω) (hσ : ContDiffOn ℝ 1 σ Ω)
    (hreg : ∀ w ∈ Ω, σ w = t → fderiv ℝ σ w ≠ 0)
    (hconn : IsConnected {w | w ∈ Ω ∧ σ w = t})
    (hcpt : IsCompact (insert 0 {w | w ∈ Ω ∧ σ w ≤ t}))
    (hnhds : insert 0 {w | w ∈ Ω ∧ σ w ≤ t} ∈ 𝓝 (0 : ℂ)) {z₀ : ℂ}
    (hz₀ : z₀ ∈ {z | exp z ∈ Ω ∧ σ (exp z) = t})
    (hS : ∀ n : ℤ, JoinedIn {z | exp z ∈ Ω ∧ σ (exp z) = t} z₀ (z₀ + n * (2 * π * I)) →
      n = 0) : False := by
  set L := {w | w ∈ Ω ∧ σ w = t} with hLdef
  set Lt := {z | exp z ∈ Ω ∧ σ (exp z) = t} with hLtdef
  have hper : ∀ z ∈ Lt, ∀ k : ℤ, z + k * (2 * π * I) ∈ Lt := by
    intro z hz k
    show exp (z + k * (2 * π * I)) ∈ Ω ∧ σ (exp (z + k * (2 * π * I))) = t
    rw [Complex.exp_add, exp_int_mul_two_pi_mul_I, mul_one]
    exact hz
  have hL0 : (0 : ℂ) ∉ L := fun h => h0 h.1
  have hlift : ∀ ω ∈ L, ∃ ζ, exp ζ = ω ∧ JoinedIn Lt z₀ ζ := by
    intro ω hω
    have hJ : JoinedIn L (exp z₀) ω :=
      PlaneMeridian_joined hΩ hσ hreg hconn.isPreconnected hz₀ hω
    exact PlaneMeridian_lift hL0 hJ rfl
  have huniq : ∀ ζ ζ', JoinedIn Lt z₀ ζ → JoinedIn Lt z₀ ζ' → exp ζ = exp ζ' → ζ = ζ' := by
    intro ζ ζ' h h' he
    obtain ⟨n, hn⟩ := Complex.exp_eq_exp_iff_exists_int.1 he
    have h2 := PlaneMeridian_translate hper n h'
    rw [← hn] at h2
    have hn0 := hS n (h.trans h2.symm)
    rw [hn, hn0]
    simp
  classical
  let g : ℂ → ℂ := fun ω => if h : ∃ ζ, exp ζ = ω ∧ JoinedIn Lt z₀ ζ then h.choose else 0
  have hg : ∀ ω ∈ L, exp (g ω) = ω ∧ JoinedIn Lt z₀ (g ω) := by
    intro ω hω
    simp only [g, dite_eq_left (hlift ω hω)]
    exact (hlift ω hω).choose_spec
  have hgc : ContinuousOn g L := by
    intro ω hω
    obtain ⟨hgω, hJω⟩ := hg ω hω
    have hω0 : ω ≠ 0 := fun h => h0 (h ▸ hω.1)
    let lf : ℂ → ℂ := fun ω' => g ω + log (ω' / ω)
    let V : Set ℂ := {ω' | 0 < (ω' / ω).re}
    have hVo : IsOpen V := isOpen_lt continuous_const (by fun_prop)
    have hωV : ω ∈ V := by simp [V, div_self hω0]
    have hlc : ContinuousOn lf V :=
      continuousOn_const.add (ContinuousOn.clog (by fun_prop) (fun z hz => Or.inl hz))
    have hlexp : ∀ u ∈ V, exp (lf u) = u := by
      intro u hu
      have hu0 : u / ω ≠ 0 := fun h => by
        have : (0 : ℝ) < (u / ω).re := hu
        rw [h, zero_re] at this
        exact lt_irrefl _ this
      simp only [lf]
      rw [Complex.exp_add, hgω, exp_log hu0]
      field_simp
    have hlω : lf ω = g ω := by simp [lf, div_self hω0]
    have hev := PlaneMeridian_local hΩ hσ hreg hω.1 hω.2 (hVo.mem_nhds hωV)
    have heq : g =ᶠ[𝓝[L] ω] lf := by
      rw [EventuallyEq, eventually_nhdsWithin_iff]
      filter_upwards [hev] with ω' hJ hω'L
      have hJ' := hJ hω'L.1 hω'L.2
      have hω'V : ω' ∈ V := hJ'.target_mem.2
      have hJl : JoinedIn Lt (lf ω) (lf ω') := by
        refine (hJ'.map (hlc.mono inter_subset_right)).mono ?_
        rintro _ ⟨u, ⟨huL, huV⟩, rfl⟩
        show exp (lf u) ∈ Ω ∧ σ (exp (lf u)) = t
        rw [hlexp u huV]
        exact huL
      rw [hlω] at hJl
      exact huniq _ _ (hg ω' hω'L).2 (hJω.trans hJl)
        ((hg ω' hω'L).1.trans (hlexp ω' hω'V).symm)
    exact ((hlc.continuousAt (hVo.mem_nhds hωV)).continuousWithinAt).congr_of_eventuallyEq
      heq hlω.symm
  have hfr := PlaneMeridian_frontier hΩ hσ.continuousOn hcpt hnhds
  exact PlaneMeridian_no_log hcpt hnhds isClosed_frontier subset_rfl
    ⟨g, hgc.mono hfr, fun z hz => (hg z (hfr hz)).1⟩

/-- The planar lemma in `ℂ`: the level curve lifts to a path from `z₀` to `z₀ + 2πi` in the
log plane. -/
public theorem PlaneMeridian_complex {Ω : Set ℂ} {σ : ℂ → ℝ} {t : ℝ} (hΩ : IsOpen Ω)
    (h0 : (0 : ℂ) ∉ Ω) (hσ : ContDiffOn ℝ 1 σ Ω)
    (hreg : ∀ w ∈ Ω, σ w = t → fderiv ℝ σ w ≠ 0)
    (hconn : IsConnected {w | w ∈ Ω ∧ σ w = t})
    (hcpt : IsCompact (insert 0 {w | w ∈ Ω ∧ σ w ≤ t}))
    (hnhds : insert 0 {w | w ∈ Ω ∧ σ w ≤ t} ∈ 𝓝 (0 : ℂ)) :
    ∃ z₀ : ℂ, JoinedIn {z | exp z ∈ Ω ∧ σ (exp z) = t} z₀ (z₀ + 2 * π * I) := by
  set Lt := {z | exp z ∈ Ω ∧ σ (exp z) = t} with hLtdef
  have hper : ∀ z ∈ Lt, ∀ k : ℤ, z + k * (2 * π * I) ∈ Lt := by
    intro z hz k
    show exp (z + k * (2 * π * I)) ∈ Ω ∧ σ (exp (z + k * (2 * π * I))) = t
    rw [Complex.exp_add, exp_int_mul_two_pi_mul_I, mul_one]
    exact hz
  obtain ⟨ω₀, hω₀⟩ := hconn.nonempty
  have hω₀0 : ω₀ ≠ 0 := fun h => h0 (h ▸ hω₀.1)
  set z₀ := log ω₀ with hz₀def
  have hz₀ : z₀ ∈ Lt := by
    show exp z₀ ∈ Ω ∧ σ (exp z₀) = t
    rw [hz₀def, exp_log hω₀0]
    exact hω₀
  refine ⟨z₀, ?_⟩
  let S : AddSubgroup ℤ :=
    { carrier := {n | JoinedIn Lt z₀ (z₀ + n * (2 * π * I))}
      add_mem' := by
        intro a b ha hb
        have h2 := PlaneMeridian_translate hper a hb
        have e : z₀ + ((a + b : ℤ) : ℂ) * (2 * π * I) =
            z₀ + b * (2 * π * I) + a * (2 * π * I) := by push_cast; ring
        show JoinedIn Lt z₀ (z₀ + ((a + b : ℤ) : ℂ) * (2 * π * I))
        rw [e]
        exact (show JoinedIn Lt z₀ (z₀ + a * (2 * π * I)) from ha).trans h2
      zero_mem' := by
        show JoinedIn Lt z₀ (z₀ + ((0 : ℤ) : ℂ) * (2 * π * I))
        simpa using JoinedIn.refl hz₀
      neg_mem' := by
        intro a ha
        have h2 := PlaneMeridian_translate hper (-a) ha
        have e : z₀ + a * (2 * π * I) + ((-a : ℤ) : ℂ) * (2 * π * I) = z₀ := by push_cast; ring
        rw [e] at h2
        exact h2.symm }
  have hmem : ∀ n : ℤ, n ∈ S ↔ JoinedIn Lt z₀ (z₀ + n * (2 * π * I)) := fun n => Iff.rfl
  by_contra h1
  have h1S : (1 : ℤ) ∉ S := by
    rw [hmem]
    simpa [mul_assoc] using h1
  by_cases hbot : ∀ n : ℤ, JoinedIn Lt z₀ (z₀ + n * (2 * π * I)) → n = 0
  · exact PlaneMeridian_zero hΩ h0 hσ hreg hconn hcpt hnhds hz₀ hbot
  push Not at hbot
  obtain ⟨n, hnS, hn0⟩ := hbot
  obtain ⟨m, hmS, hm2⟩ : ∃ m ∈ S, 2 ≤ m := by
    rcases lt_or_gt_of_ne hn0 with hneg | hpos
    · refine ⟨-n, S.neg_mem hnS, ?_⟩
      by_contra hlt
      have : -n = 1 := by omega
      exact h1S (this ▸ S.neg_mem hnS)
    · refine ⟨n, hnS, ?_⟩
      by_contra hlt
      have : n = 1 := by omega
      exact h1S (this ▸ hnS)
  obtain ⟨k, hk⟩ := PlaneMeridian_step hper hm2 hmS
  have hkS : 1 + m * k ∈ S := hk
  have : (1 : ℤ) = (1 + m * k) + (-k) • m := by simp; ring
  exact h1S (this ▸ S.add_mem hkS (S.zsmul_mem hmS (-k)))

/-- **The planar meridian** (the statement of `QS.PreferredPlane_meridian`): a connected regular
level curve of `σ` bounding a compact sublevel region around the origin carries a closed loop
winding once about the origin. The loop found has winding `+1`. -/
public theorem PlaneMeridian_plane {Ω : Set (ℝ × ℝ)} {σ : ℝ × ℝ → ℝ} {t : ℝ} (hΩ : IsOpen Ω)
    (h0 : (0 : ℝ × ℝ) ∉ Ω) (hσ : ContDiffOn ℝ 1 σ Ω)
    (hreg : ∀ w ∈ Ω, σ w = t → fderiv ℝ σ w ≠ 0)
    (hconn : IsConnected {w | w ∈ Ω ∧ σ w = t})
    (hcpt : IsCompact (insert 0 {w | w ∈ Ω ∧ σ w ≤ t}))
    (hnhds : insert 0 {w | w ∈ Ω ∧ σ w ≤ t} ∈ nhds (0 : ℝ × ℝ)) :
    ∃ h : ℝ → ℝ × ℝ, Continuous h ∧ h (2 * π) = h 0 ∧ (∀ v, h v ∈ Ω ∧ σ (h v) = t) ∧
      (HasWinding h 1 ∨ HasWinding h (-1)) := by
  let E : ℂ ≃L[ℝ] ℝ × ℝ := Complex.equivRealProdCLM
  have hE0 : E 0 = 0 := map_zero E
  have hEz : ∀ w, E w = 0 ↔ w = 0 :=
    fun w => ⟨fun h => E.injective (h.trans hE0.symm), fun h => h ▸ hE0⟩
  have hΩc : IsOpen (E ⁻¹' Ω) := hΩ.preimage E.continuous
  have h0c : (0 : ℂ) ∉ E ⁻¹' Ω := by
    rw [mem_preimage, hE0]
    exact h0
  have hσc : ContDiffOn ℝ 1 (σ ∘ E) (E ⁻¹' Ω) :=
    hσ.comp_continuousLinearMap (E : ℂ →L[ℝ] ℝ × ℝ)
  have hregc : ∀ w ∈ E ⁻¹' Ω, (σ ∘ E) w = t → fderiv ℝ (σ ∘ E) w ≠ 0 := by
    intro w hw hwt hzero
    rw [E.comp_right_fderiv] at hzero
    apply hreg (E w) hw hwt
    refine ContinuousLinearMap.ext (fun v => ?_)
    have := congrArg (fun A => A (E.symm v)) hzero
    simpa using this
  have hconnc : IsConnected {w | w ∈ E ⁻¹' Ω ∧ (σ ∘ E) w = t} := by
    have := hconn.image E.symm E.symm.continuous.continuousOn
    rw [E.image_symm_eq_preimage] at this
    exact this
  have hKc : insert (0 : ℂ) {w | w ∈ E ⁻¹' Ω ∧ (σ ∘ E) w ≤ t} =
      E ⁻¹' (insert 0 {w | w ∈ Ω ∧ σ w ≤ t}) := by
    ext w
    simp only [mem_insert_iff, Set.mem_ofPred_eq, mem_preimage, Function.comp_apply, hEz]
  have hcptc : IsCompact (insert (0 : ℂ) {w | w ∈ E ⁻¹' Ω ∧ (σ ∘ E) w ≤ t}) := by
    rw [hKc]
    exact E.toHomeomorph.isCompact_preimage.2 hcpt
  have hnhdsc : insert (0 : ℂ) {w | w ∈ E ⁻¹' Ω ∧ (σ ∘ E) w ≤ t} ∈ 𝓝 (0 : ℂ) := by
    rw [hKc]
    exact E.continuous.continuousAt.preimage_mem_nhds (by rw [hE0]; exact hnhds)
  obtain ⟨z₀, hJ⟩ := PlaneMeridian_complex hΩc h0c hσc hregc hconnc hcptc hnhdsc
  let γ := hJ.somePath
  have hγ := hJ.somePath_mem
  have hext : ∀ x : ℝ, E (exp (γ.extend x)) ∈ Ω ∧ σ (E (exp (γ.extend x))) = t := by
    intro x
    simp only [Path.extend]
    exact hγ _
  let h : ℝ → ℝ × ℝ := fun v => E (exp (γ.extend (v / (2 * π))))
  have hcont : Continuous h :=
    E.continuous.comp (Complex.continuous_exp.comp
      (γ.continuous_extend.comp (continuous_id.div_const _)))
  have h2π : (2 * π) / (2 * π) = 1 := div_self (by positivity)
  have hend : h (2 * π) = h 0 := by
    simp only [h, h2π, zero_div, Path.extend_one, Path.extend_zero]
    rw [Complex.exp_add, exp_two_pi_mul_I, mul_one]
  refine ⟨h, hcont, hend, fun v => hext _, Or.inl ⟨hcont.continuousOn, hend,
    fun v => (γ.extend (v / (2 * π))).im, ?_, ?_, ?_⟩⟩
  · exact (Complex.continuous_im.comp
      (γ.continuous_extend.comp (continuous_id.div_const _))).continuousOn
  · simp only [h2π, zero_div, Path.extend_one, Path.extend_zero]
    simp
  · intro u _
    refine ⟨Real.exp (γ.extend (u / (2 * π))).re, Real.exp_pos _, ?_⟩
    simp only [h, E, Complex.equivRealProdCLM_apply, Complex.exp_re, Complex.exp_im]

end QS
