module

public import QS.Defs.CoreAction
import QS.Lib.Vector3
import QS.Lib.SmoothFlowBasic
import QS.Lib.SmoothFlowProps
import QS.Proofs.AxialStrength
import QS.Proofs.AxialStrengthLeaves
import QS.Proofs.AxialStrengthCurve
import QS.Proofs.AxialStrengthCore
import QS.Proofs.CoreActionCongr
import QS.Proofs.CoreActionDense
import QS.Proofs.CoreActionAxis
import QS.Proofs.CoreActionOpen
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Comp
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.InnerProductSpace.Calculus

/-! Lane M208, companion 05. The extension of the action from the open steps (X162/geometry §2
¶3).

* `normalized_generator`: with the smooth ratio primitive `ρ`, the field
  `V = (B + ∇ρ × B)/F` is smooth near the core and `K = A(s) V` off it; on the core `V = B/F`.
* `contDiffOn_glue`: `K' = Ã V` near the core and `K` off it is smooth on the solid.
* `isFreeCircleAction_of_axis`: the action off the core and the reparametrized axis on it form a
  smooth free action with generator `K'`, when `K' = c B` on the axis and `2π|c| = L`
  (smoothness by M198's `contDiffOn_infty_of_isFlow`).
* `exists_core_extension`: the extension of action, generator and primitive (the former open
  step H1b), from `exists_core_ratio_primitive`, `exists_core_pairing_extension` and
  `exists_label_function_extension`. -/

public section

namespace QS.CoreAction

open Set Filter Topology
open scoped ContDiff

variable {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
  {Φ : ℝ → E3 → E3} {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ}

/-- A function continuous on a neighbourhood of the core that factors through the label off the
core is constant on the core. -/
theorem eq_on_core_of_factor' (hF : IsAngularFilling U Γ B p s I) {N : Set E3} (hN : IsOpen N)
    (hΓN : Γ ⊆ N) {f : E3 → ℝ} {g : ℝ → ℝ} (hf : ContinuousOn f N)
    (hfg : ∀ y ∈ N \ Γ, f y = g (s y)) : ∀ x ∈ Γ, ∀ y ∈ Γ, f x = f y := by
  intro x hx y hy
  refine eq_of_forall_dist_le fun ε hε => ?_
  have hε2 : 0 < ε / 2 := half_pos hε
  obtain ⟨δx, hδx, hx'⟩ := Metric.continuousAt_iff.1
    (hf.continuousAt (hN.mem_nhds (hΓN hx))) (ε / 2) hε2
  obtain ⟨δy, hδy, hy'⟩ := Metric.continuousAt_iff.1
    (hf.continuousAt (hN.mem_nhds (hΓN hy))) (ε / 2) hε2
  obtain ⟨ηx, hηx, hbx⟩ := Metric.isOpen_iff.1 hN x (hΓN hx)
  obtain ⟨ηy, hηy, hby⟩ := Metric.isOpen_iff.1 hN y (hΓN hy)
  obtain ⟨t₁, ht₁, h₁⟩ := Axial.exists_leaf_near hF hx (lt_min hδx hηx)
  obtain ⟨t₂, ht₂, h₂⟩ := Axial.exists_leaf_near hF hy (lt_min hδy hηy)
  have hmin : min t₁ t₂ ∈ I := by
    rcases min_choice t₁ t₂ with h | h <;> rw [h]
    · exact ht₁
    · exact ht₂
  obtain ⟨z, hz, hzx⟩ := h₁ _ hmin (min_le_left _ _)
  obtain ⟨w, hw, hwy⟩ := h₂ _ hmin (min_le_right _ _)
  have hzN : z ∈ N := hbx (lt_of_lt_of_le hzx (min_le_right _ _))
  have hwN : w ∈ N := hby (lt_of_lt_of_le hwy (min_le_right _ _))
  have hzw : f z = f w := by
    rw [hfg z ⟨hzN, hz.1.2⟩, hfg w ⟨hwN, hw.1.2⟩, hz.2, hw.2]
  calc dist (f x) (f y) ≤ dist (f x) (f z) + dist (f z) (f y) := dist_triangle _ _ _
    _ = dist (f z) (f x) + dist (f w) (f y) := by rw [dist_comm, hzw]
    _ ≤ ε / 2 + ε / 2 :=
        add_le_add (hx' (lt_of_lt_of_le hzx (min_le_left _ _))).le
          (hy' (lt_of_lt_of_le hwy (min_le_left _ _))).le
    _ = ε := add_halves ε

/-- `dΨ = a(s) ds` off the core. -/
theorem fderiv_primitive_eq (hR : IsRegularAngularAction (U \ Γ) B s I Φ K Ψ A a) :
    ∀ y ∈ U \ Γ, fderiv ℝ Ψ y = a (s y) • fderiv ℝ s y := by
  intro y hy
  ext1 w
  rw [fderiv_eq_inner_gradient, hR.speed y hy, real_inner_smul_left, ← fderiv_eq_inner_gradient]
  rfl

/-! ### The ratio primitive and the normalized generator -/

section Ratio

variable (hF : IsAngularFilling U Γ B p s I) (hR : IsRegularAngularAction (U \ Γ) B s I Φ K Ψ A a)
  {N : Set E3} {ρ : E3 → ℝ} {R : ℝ → ℝ} (hN : IsOpen N) (hΓN : Γ ⊆ N) (hNU : N ⊆ U)
  (hρ : ContDiffOn ℝ ∞ ρ N)
  (hρR : ∀ y ∈ N \ Γ, A (s y) ≠ 0 ∧ ρ y = R (s y) ∧ HasDerivAt R (a (s y) / A (s y)) (s y))
include hF hN hΓN hNU hρ hρR

theorem ratio_fderiv : ∀ y ∈ N \ Γ, fderiv ℝ ρ y = (a (s y) / A (s y)) • fderiv ℝ s y := by
  intro y hy
  have hV : IsOpen (N \ Γ) := hN.sdiff (by
    obtain ⟨-, γ, L, hγ, hrange, -⟩ := hF.axis
    rw [← hrange]
    exact (hγ.periodic.compact_of_continuous hγ.period_pos.ne'
      hγ.contDiff.continuous).isClosed)
  have hev : ρ =ᶠ[𝓝 y] R ∘ s :=
    Filter.eventually_of_mem (hV.mem_nhds hy) fun z hz => (hρR z hz).2.1
  have hs : DifferentiableAt ℝ s y :=
    (hF.label.smooth.contDiffAt ((isOpen_diff_core hF).mem_nhds ⟨hNU hy.1, hy.2⟩)).differentiableAt
      (by simp)
  rw [hev.fderiv_eq]
  exact ((hρR y hy).2.2.comp_hasFDerivAt y hs.hasFDerivAt).fderiv

theorem ratio_gradient : ∀ y ∈ N \ Γ, gradient ρ y = (a (s y) / A (s y)) • gradient s y := by
  intro y hy
  simp only [gradient, ratio_fderiv hF hN hΓN hNU hρ hρR y hy, map_smul]

/-- The ratio primitive is critical on the core (two rays). -/
theorem ratio_critical : ∀ x ∈ Γ, fderiv ℝ ρ x = 0 := by
  have hconst := eq_on_core_of_factor' hF hN hΓN hρ.continuousOn fun y hy => (hρR y hy).2.1
  obtain ⟨t₁, ht₁, hsub⟩ := hF.shrinking N hN hΓN
  intro x hx
  refine Axial.fderiv_eq_zero_of_leafwise hF ht₁ (c := ρ x) (fun y hy => hconst y hy x hx)
    (fun t _ htt y hy z hz => ?_) hx
    ((hρ.contDiffAt (hN.mem_nhds (hΓN hx))).differentiableAt (by simp))
  have hyN : y ∈ N := hsub (Axial.inside_mono htt (Axial.leaf_subset_inside hy))
  have hzN : z ∈ N := hsub (Axial.inside_mono htt (Axial.leaf_subset_inside hz))
  rw [(hρR y ⟨hyN, hy.1.2⟩).2.1, (hρR z ⟨hzN, hz.1.2⟩).2.1, hy.2, hz.2]

include hR in
/-- The normalized generator `V = (B + ∇ρ × B)/F`: smooth near the core, `K = A(s) V` off it,
and `V = B/F` on it. -/
theorem normalized_generator :
    ContDiffOn ℝ ∞ (fun y => (strengthSq B y)⁻¹ • (B y + cross (gradient ρ y) (B y))) N ∧
    (∀ y ∈ N \ Γ, K y = A (s y) • ((strengthSq B y)⁻¹ • (B y + cross (gradient ρ y) (B y)))) ∧
    ∀ y ∈ Γ, (strengthSq B y)⁻¹ • (B y + cross (gradient ρ y) (B y)) =
      (strengthSq B y)⁻¹ • B y := by
  have hB := (field_contDiffOn hF).mono hNU
  refine ⟨?_, fun y hy => ?_, fun y hy => ?_⟩
  · refine (((Axial.contDiffOn_strengthSq hF).mono hNU).inv fun y hy => ?_).smul
      (hB.add (contDiffOn_cross (contDiffOn_gradient hρ hN) hB))
    unfold strengthSq
    exact pow_ne_zero 2 (norm_ne_zero_iff.2 (hF.equilibrium.nonzero y (hNU hy)))
  · have hyU : y ∈ U \ Γ := ⟨hNU hy.1, hy.2⟩
    have hA0 := (hρR y hy).1
    have hF0 : strengthSq B y ≠ 0 := by
      unfold strengthSq
      exact pow_ne_zero 2 (norm_ne_zero_iff.2 (hF.equilibrium.nonzero y hyU.1))
    have hdec := hR.decomposition y hyU
    rw [ratio_gradient hF hN hΓN hNU hρ hρR y hy, cross_smul_left, smul_smul, mul_comm,
      ← smul_smul, smul_add, smul_smul (A (s y)) (a (s y) / A (s y)),
      mul_div_cancel₀ _ hA0, ← hdec, smul_smul, inv_mul_cancel₀ hF0, one_smul]
  · have h0 : gradient ρ y = 0 :=
      gradient_eq_zero_of_fderiv_eq_zero (ratio_critical hF hN hΓN hNU hρ hρR y hy)
    rw [h0, cross_zero_left, add_zero]

end Ratio

/-! ### Gluing along the core -/

theorem glue_of_mem {M : Type*} [AddMonoid M] {S : Set E3} {f g : E3 → M} {y : E3}
    (hy : y ∈ S) : (S.indicator f + Sᶜ.indicator g) y = f y := by
  rw [Pi.add_apply, Set.indicator_of_mem hy,
    Set.indicator_of_notMem (show y ∉ Sᶜ from fun h => h hy), add_zero]

theorem glue_of_not_mem {M : Type*} [AddMonoid M] {S : Set E3} {f g : E3 → M} {y : E3}
    (hy : y ∉ S) : (S.indicator f + Sᶜ.indicator g) y = g y := by
  rw [Pi.add_apply, Set.indicator_of_notMem hy, Set.indicator_of_mem (show y ∈ Sᶜ from hy),
    zero_add]

/-- A field equal to `K` off the core and to a smooth `W` near it is smooth on the solid. -/
theorem contDiffOn_glue (hF : IsAngularFilling U Γ B p s I)
    (hR : IsRegularAngularAction (U \ Γ) B s I Φ K Ψ A a) {N : Set E3} (hN : IsOpen N)
    (hΓN : Γ ⊆ N) {W : E3 → E3} (hW : ContDiffOn ℝ ∞ W N) (hKW : ∀ y ∈ N \ Γ, K y = W y) :
    ContDiffOn ℝ ∞ (Γ.indicator W + Γᶜ.indicator K) U := by
  intro y hy
  refine ContDiffAt.contDiffWithinAt ?_
  by_cases hyΓ : y ∈ Γ
  · have hev : (Γ.indicator W + Γᶜ.indicator K) =ᶠ[𝓝 y] W := by
      filter_upwards [hN.mem_nhds (hΓN hyΓ)] with z hz
      by_cases hzΓ : z ∈ Γ
      · exact glue_of_mem hzΓ
      · rw [glue_of_not_mem hzΓ, hKW z ⟨hz, hzΓ⟩]
    exact (hW.contDiffAt (hN.mem_nhds (hΓN hyΓ))).congr_of_eventuallyEq hev
  · have hV := isOpen_diff_core hF
    have hev : (Γ.indicator W + Γᶜ.indicator K) =ᶠ[𝓝 y] K := by
      filter_upwards [hV.mem_nhds ⟨hy, hyΓ⟩] with z hz
      exact glue_of_not_mem hz.2
    exact (hR.action.generator_smooth.contDiffAt (hV.mem_nhds ⟨hy, hyΓ⟩)).congr_of_eventuallyEq hev

/-! ### The extended action -/

/-- On the axis, time `c v` along `B` returns exactly when `v ∈ 2πℤ`, if `2π|c| = L`. -/
theorem axis_return {γ : ℝ → E3} {L c : ℝ} (hγ : IsClosedCurve γ L)
    (hc : 2 * Real.pi * |c| = L) (t v : ℝ) : γ (t + c * v) = γ t ↔ SameAngle v 0 := by
  have hL := hγ.period_pos
  have hc0 : c ≠ 0 := by
    rintro rfl
    rw [abs_zero, mul_zero] at hc
    linarith
  constructor
  · intro hv
    obtain ⟨k, hk⟩ := Axial.closedCurve_exists_int_of_eq hγ hv
    have h1 : c * v = k * (2 * Real.pi * |c|) := by rw [hc]; linarith
    rcases abs_cases c with ⟨hca, -⟩ | ⟨hca, -⟩
    · refine ⟨k, ?_⟩
      rw [sub_zero]
      apply mul_left_cancel₀ hc0
      rw [h1, hca]
      ring
    · refine ⟨-k, ?_⟩
      rw [sub_zero]
      apply mul_left_cancel₀ hc0
      rw [h1, hca]
      push_cast
      ring
  · rintro ⟨k, hk⟩
    rw [sub_zero] at hk
    rw [hk]
    rcases abs_cases c with ⟨hca, -⟩ | ⟨hca, -⟩
    · have : c * (k * (2 * Real.pi)) = (k : ℤ) * L := by rw [← hc, hca]; ring
      rw [this, hγ.periodic.int_mul k t]
    · have : c * (k * (2 * Real.pi)) = ((-k : ℤ) : ℝ) * L := by rw [← hc, hca]; push_cast; ring
      rw [this, hγ.periodic.int_mul (-k) t]

/-- The action off the core and the reparametrized axis on it form a smooth free circle action on
the solid with generator `K'`. -/
theorem isFreeCircleAction_of_axis (hF : IsAngularFilling U Γ B p s I)
    (hA : IsFreeCircleAction (U \ Γ) Φ K) {K' : E3 → E3} (hK's : ContDiffOn ℝ ∞ K' U)
    (hK'K : EqOn K' K (U \ Γ)) {γ : ℝ → E3} {L c : ℝ} (hγ : IsClosedCurve γ L)
    (hrange : range γ = Γ) (hder : ∀ t, deriv γ t = B (γ t)) (hc : 2 * Real.pi * |c| = L)
    (hK'Γ : ∀ y ∈ Γ, K' y = c • B y) :
    IsFreeCircleAction U
      (fun v => Γ.indicator (fun y => γ (Classical.epsilon (fun t => γ t = y) + c * v)) +
        Γᶜ.indicator (Φ v)) K' := by
  have hU := isOpen_solid hF
  have hΓU : Γ ⊆ U := hF.axis.1
  have hL := hγ.period_pos
  have hc0 : c ≠ 0 := by
    rintro rfl
    rw [abs_zero, mul_zero] at hc
    linarith
  set θ : E3 → ℝ := fun y => Classical.epsilon (fun t => γ t = y) with hθdef
  have hθ : ∀ y ∈ Γ, γ (θ y) = y := by
    intro y hy
    rw [← hrange] at hy
    exact Classical.epsilon_spec hy
  have hmem : ∀ t, γ t ∈ Γ := fun t => hrange ▸ mem_range_self t
  set Φ' : ℝ → E3 → E3 := fun v => Γ.indicator (fun y => γ (θ y + c * v)) + Γᶜ.indicator (Φ v)
    with hΦ'
  have hΦ'Γ : ∀ v, ∀ y ∈ Γ, Φ' v y = γ (θ y + c * v) := fun v y hy => glue_of_mem hy
  have hΦ'V : ∀ v, ∀ y, y ∉ Γ → Φ' v y = Φ v y := fun v y hy => glue_of_not_mem hy
  have hmapsV : ∀ v, ∀ y ∈ U \ Γ, Φ' v y ∈ U \ Γ := fun v y hy => by
    rw [hΦ'V v y hy.2]; exact IsFreeCircleAction.mapsTo hA v hy
  have hmaps : ∀ v, ∀ y ∈ U, Φ' v y ∈ U := fun v y hy => by
    by_cases hyΓ : y ∈ Γ
    · rw [hΦ'Γ v y hyΓ]; exact hΓU (hmem _)
    · exact (hmapsV v y ⟨hy, hyΓ⟩).1
  have hzero : ∀ y ∈ U, Φ' 0 y = y := fun y hy => by
    by_cases hyΓ : y ∈ Γ
    · rw [hΦ'Γ 0 y hyΓ, mul_zero, add_zero, hθ y hyΓ]
    · rw [hΦ'V 0 y hyΓ, hA.zero y ⟨hy, hyΓ⟩]
  have hadd : ∀ y ∈ U, ∀ v w : ℝ, Φ' (v + w) y = Φ' v (Φ' w y) := fun y hy v w => by
    by_cases hyΓ : y ∈ Γ
    · rw [hΦ'Γ _ y hyΓ, hΦ'Γ w y hyΓ, hΦ'Γ v _ (hmem _)]
      obtain ⟨k, hk⟩ := Axial.closedCurve_exists_int_of_eq hγ (hθ _ (hmem (θ y + c * w)))
      have : θ (γ (θ y + c * w)) + c * v = (θ y + c * (v + w)) + k * L := by linarith
      rw [this, hγ.periodic.int_mul k]
    · rw [hΦ'V _ y hyΓ, hΦ'V w y hyΓ,
        hΦ'V v _ (IsFreeCircleAction.mapsTo hA w ⟨hy, hyΓ⟩).2]
      exact hA.add y ⟨hy, hyΓ⟩ v w
  have hvel : ∀ y ∈ U, ∀ v : ℝ, HasDerivAt (fun w => Φ' w y) (K' (Φ' v y)) v := by
    intro y hy v
    by_cases hyΓ : y ∈ Γ
    · have hfun : (fun w => Φ' w y) = fun w => γ (θ y + c * w) :=
        funext fun w => hΦ'Γ w y hyΓ
      rw [hfun, hΦ'Γ v y hyΓ, hK'Γ _ (hmem _), ← hder]
      have h1 : HasDerivAt (fun w : ℝ => θ y + c * w) c v := by
        simpa using ((hasDerivAt_id v).const_mul c).const_add (θ y)
      exact ((hγ.contDiff.differentiable one_ne_zero (θ y + c * v)).hasDerivAt).scomp v h1
    · have hfun : (fun w => Φ' w y) = fun w => Φ w y := funext fun w => hΦ'V w y hyΓ
      rw [hfun, hΦ'V v y hyΓ, hK'K (IsFreeCircleAction.mapsTo hA v ⟨hy, hyΓ⟩)]
      exact hA.velocity y ⟨hy, hyΓ⟩ v
  have hsmooth : ContDiffOn ℝ ∞ (Function.uncurry Φ') (univ ×ˢ U) := by
    refine contDiffOn_of_locally_contDiffOn fun q hq => ?_
    obtain ⟨n, hn⟩ := exists_nat_gt |q.1|
    have hab : (0 : ℝ) ∈ Ioo (-(n : ℝ)) n := ⟨by
      have := abs_nonneg q.1; linarith, by have := abs_nonneg q.1; linarith⟩
    have hflow : SmoothFlow.IsFlow K' U (Function.uncurry Φ') (-(n : ℝ)) n U :=
      fun y hy => ⟨hzero y hy, fun τ _ => ⟨hmaps τ y hy, hvel y hy τ⟩⟩
    refine ⟨Ioo (-(n : ℝ)) n ×ˢ univ, isOpen_Ioo.prod isOpen_univ,
      ⟨⟨by linarith [neg_abs_le q.1], by linarith [le_abs_self q.1]⟩, trivial⟩, ?_⟩
    exact (SmoothFlow.contDiffOn_infty_of_isFlow hU hK's hU hab hflow).mono
      fun r hr => ⟨hr.2.1, hr.1.2⟩
  exact
    { smooth := hsmooth
      generator_smooth := hK's
      nonzero := fun y hy => by
        by_cases hyΓ : y ∈ Γ
        · rw [hK'Γ y hyΓ]
          exact smul_ne_zero hc0 (hF.equilibrium.nonzero y hy)
        · rw [hK'K ⟨hy, hyΓ⟩]
          exact hA.nonzero y ⟨hy, hyΓ⟩
      image_eq := fun v => by
        ext y
        constructor
        · rintro ⟨z, hz, rfl⟩
          exact hmaps v z hz
        · intro hy
          refine ⟨Φ' (-v) y, hmaps (-v) y hy, ?_⟩
          rw [← hadd y hy, add_neg_cancel, hzero y hy]
      zero := hzero
      add := hadd
      free := fun y hy v => by
        by_cases hyΓ : y ∈ Γ
        · rw [hΦ'Γ v y hyΓ]
          have := axis_return hγ hc (θ y) v
          rw [hθ y hyΓ] at this
          exact this
        · rw [hΦ'V v y hyΓ]
          exact hA.free y ⟨hy, hyΓ⟩ v
      velocity := hvel }

/-! ### The extension (formerly the open step H1b) -/

/-- The given action, generator and primitive extend smoothly across the core: a free action of
period `2π` on `U` with generator `K'`, and a primitive `Ψ'` of `B × K'` on `U`. -/
theorem exists_core_extension :
    ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
      IsAngularFilling U Γ B p s I →
        ∀ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ),
          IsRegularAngularAction (U \ Γ) B s I Φ K Ψ A a →
            ∃ (Φ' : ℝ → E3 → E3) (K' : E3 → E3) (Ψ' : E3 → ℝ),
              (∀ v : ℝ, Set.EqOn (Φ' v) (Φ v) (U \ Γ)) ∧ Set.EqOn K' K (U \ Γ) ∧
                Set.EqOn Ψ' Ψ (U \ Γ) ∧ IsFreeCircleAction U Φ' K' ∧
                  IsActionPrimitive U B K' Ψ' := by
  intro U Γ B p s I hF Φ K Ψ A a hR
  have hU := isOpen_solid hF
  have hV := isOpen_diff_core hF
  obtain ⟨⟨F₀, hax⟩, -⟩ := QS.AxialStrength.proof U Γ B p s I hF Φ K Ψ A a hR
  obtain ⟨N₁, ρ, R, hN₁, hΓN₁, hN₁U, hρ, hρR⟩ :=
    exists_core_ratio_primitive U Γ B p s I hF Φ K Ψ A a hR
  obtain ⟨N₂, Ã, hN₂, hΓN₂, -, hÃ, hÃA, γ, L, hγ, hrange, hder, hnorm⟩ :=
    exists_core_pairing_extension U Γ B p s I hF Φ K Ψ A a hR
  have hNo : IsOpen (N₁ ∩ N₂) := hN₁.inter hN₂
  have hΓN : Γ ⊆ N₁ ∩ N₂ := subset_inter hΓN₁ hΓN₂
  obtain ⟨hVs, hKV, hVΓ⟩ := normalized_generator hF hR hN₁ hΓN₁ hN₁U hρ hρR
  -- the glued generator `K' = Ã V` near the core
  set W : E3 → E3 := fun y =>
    Ã y • ((strengthSq B y)⁻¹ • (B y + cross (gradient ρ y) (B y))) with hW
  have hWs : ContDiffOn ℝ ∞ W (N₁ ∩ N₂) :=
    (hÃ.mono inter_subset_right).smul (hVs.mono inter_subset_left)
  have hKW : ∀ y ∈ (N₁ ∩ N₂) \ Γ, K y = W y := fun y hy => by
    rw [hKV y ⟨hy.1.1, hy.2⟩, hW]
    simp only
    rw [hÃA y ⟨hy.1.2, hy.2⟩]
  have hK's : ContDiffOn ℝ ∞ (Γ.indicator W + Γᶜ.indicator K) U :=
    contDiffOn_glue hF hR hNo hΓN hWs hKW
  have hK'K : EqOn (Γ.indicator W + Γᶜ.indicator K) K (U \ Γ) := fun y hy =>
    glue_of_not_mem hy.2
  -- constants on the core
  have hx₀ : γ 0 ∈ Γ := hrange ▸ mem_range_self 0
  have hÃc : ∀ x ∈ Γ, Ã x = Ã (γ 0) := fun x hx =>
    eq_on_core_of_factor' hF hN₂ hΓN₂ hÃ.continuousOn hÃA x hx (γ 0) hx₀
  have hK'Γ : ∀ y ∈ Γ, (Γ.indicator W + Γᶜ.indicator K) y = (Ã (γ 0) / F₀) • B y := by
    intro y hy
    rw [glue_of_mem hy, hW]
    simp only
    rw [hVΓ y hy, hÃc y hy, hax.strength_eq y hy, smul_smul, div_eq_mul_inv]
  have hc : 2 * Real.pi * |Ã (γ 0) / F₀| = L := by
    have h1 := hnorm (γ 0) hx₀
    rw [hax.strength_eq (γ 0) hx₀] at h1
    rw [abs_div, abs_of_pos hax.positive, ← mul_div_assoc, h1]
    field_simp [hax.positive.ne']
  have hA' := isFreeCircleAction_of_axis hF hR.action hK's hK'K hγ hrange hder hc hK'Γ
  -- the primitive
  obtain ⟨ψ, -, -, hψ⟩ := hR.radial
  have hdfs : ContDiffOn ℝ ∞ (fun y => Ã y • fderiv ℝ ρ y) (N₁ ∩ N₂) :=
    (hÃ.mono inter_subset_right).smul
      ((hρ.fderiv_of_isOpen hN₁ (by simp)).mono inter_subset_left)
  have hdf : ∀ y ∈ (N₁ ∩ N₂) \ Γ, fderiv ℝ Ψ y = Ã y • fderiv ℝ ρ y := by
    intro y hy
    have hy1 : y ∈ N₁ \ Γ := ⟨hy.1.1, hy.2⟩
    rw [fderiv_primitive_eq hR y ⟨hN₁U hy.1.1, hy.2⟩,
      ratio_fderiv hF hN₁ hΓN₁ hN₁U hρ hρR y hy1, hÃA y ⟨hy.1.2, hy.2⟩, smul_smul,
      mul_div_cancel₀ _ (hρR y hy1).1]
  obtain ⟨Ψ', hΨ's, hΨ'Ψ⟩ := exists_label_function_extension U Γ B p s I hF Ψ ψ (N₁ ∩ N₂)
    (fun y => Ã y • fderiv ℝ ρ y) hR.primitive.smooth hψ hNo hΓN
    (inter_subset_left.trans hN₁U) hdfs hdf
  have hP' : IsActionPrimitive U B (Γ.indicator W + Γᶜ.indicator K) Ψ' := by
    refine ⟨hΨ's, fun x hx => ?_⟩
    refine eqOn_of_eqOn_diff hF (f := gradient Ψ')
      (g := fun y => cross (B y) ((Γ.indicator W + Γᶜ.indicator K) y))
      (contDiffOn_gradient hΨ's hU).continuousOn
      (contDiffOn_cross (field_contDiffOn hF) hK's).continuousOn (fun y hy => ?_) hx
    simp only
    rw [gradient_congr_of_isOpen hV hΨ'Ψ hy, hR.primitive.gradient_eq y hy, hK'K hy]
  exact ⟨_, _, Ψ', fun v y hy => glue_of_not_mem hy.2, hK'K, hΨ'Ψ, hA', hP'⟩

end QS.CoreAction
