module

public import QS.Defs.Profile
public import QS.Proofs.Bridge_witness_lemmas
import Mathlib.Analysis.Calculus.InverseFunctionTheorem.ContDiff
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.Gradient.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.Calculus.FDeriv.Pow
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Analysis.Calculus.FDeriv.Prod
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! A profile of the field `B = ∇(φ + z log R)` around the unit circle (`lean/statements/Level2.md`, Witnesses).
`F`, `G`, `H`, `W` of this field are functions of `(s, z) = (x² + y², z)`; the map `(s, z) ↦ (F, G)` has an
invertible derivative at `(1, 0)`, and the inverse function theorem gives `H = h(F, G)`, `W = w(F, G)` near the
circle. -/

@[expose] public section

namespace QS.AxisWitness

open NWitness

open scoped ContDiff Topology

noncomputable section

/-! ### The half plane of `(s, z)` -/

/-- `(s, z) = (x² + y², z)`. -/
def sz (y : E3) : ℝ × ℝ := (y 0 ^ 2 + y 1 ^ 2, y 2)

/-- The derivative of `sz` at `x`. -/
def szD (x : E3) : E3 →L[ℝ] ℝ × ℝ :=
  ((2 * x 0) • (EuclideanSpace.proj 0 : E3 →L[ℝ] ℝ) + (2 * x 1) • (EuclideanSpace.proj 1 : E3 →L[ℝ] ℝ)).prod
    (EuclideanSpace.proj 2 : E3 →L[ℝ] ℝ)

theorem szD_apply (x v : E3) : szD x v = (2 * x 0 * v 0 + 2 * x 1 * v 1, v 2) := by
  simp [szD]

theorem hasFDerivAt_sz (x : E3) : HasFDerivAt sz (szD x) x := by
  have c := hasFDerivAt_coord x
  have hs : HasFDerivAt (𝕜 := ℝ) (fun y : E3 => y 0 ^ 2 + y 1 ^ 2) _ x := ((c 0).pow 2).add ((c 1).pow 2)
  have h : HasFDerivAt (𝕜 := ℝ) (fun y : E3 => ((y 0 ^ 2 + y 1 ^ 2, y 2) : ℝ × ℝ)) _ x :=
    HasFDerivAt.prodMk (𝕜 := ℝ) hs (c 2)
  refine h.congr_fderiv (ContinuousLinearMap.ext fun v => ?_)
  simp [szD]

theorem continuous_sz : Continuous sz := by
  unfold sz
  fun_prop

def halfPlane : Set (ℝ × ℝ) := {p | 0 < p.1}

theorem isOpen_halfPlane : IsOpen halfPlane := isOpen_lt continuous_const continuous_fst

theorem one_zero_mem_halfPlane : ((1 : ℝ), (0 : ℝ)) ∈ halfPlane := by simp [halfPlane]

theorem sz_circle (t : ℝ) : sz (circle t) = ((1 : ℝ), (0 : ℝ)) := by
  simp [sz, circle]

/-- The chain rule for a function of `(s, z)`. -/
theorem fderiv_comp_sz {f : E3 → ℝ} {fh : ℝ × ℝ → ℝ} {x : E3} (hx : x ∈ offAxis)
    (hfh : DifferentiableAt ℝ fh (sz x)) (hf : ∀ y ∈ offAxis, f y = fh (sz y)) (v : E3) :
    fderiv ℝ f x v = fderiv ℝ fh (sz x) (szD x v) := by
  have h1 : HasFDerivAt (fh ∘ sz) ((fderiv ℝ fh (sz x)).comp (szD x)) x :=
    hfh.hasFDerivAt.comp x (hasFDerivAt_sz x)
  have h2 : f =ᶠ[𝓝 x] fh ∘ sz := Filter.eventuallyEq_of_mem (isOpen_offAxis.mem_nhds hx) hf
  rw [(h1.congr_of_eventuallyEq h2).fderiv]
  rfl

/-! ### `F`, `G`, `H`, `W` of `B₁` as functions of `(s, z)` -/

/-- `B₁` acts on functions of `(s, z)` as the vector field `2z ∂_s + (log s / 2) ∂_z`. -/
def Xh (p : ℝ × ℝ) : ℝ × ℝ := (2 * p.2, Real.log p.1 / 2)

theorem szD_B1 {x : E3} (hx : x ∈ offAxis) : szD x (Bnu 1 x) = Xh (sz x) := by
  have hne : x 0 ^ 2 + x 1 ^ 2 ≠ 0 := ne_of_gt hx
  rw [szD_apply]
  refine Prod.ext ?_ ?_
  · simp [Bnu, Xh, sz]
    field_simp
    ring
  · simp [Bnu, Xh, sz]
    ring

/-- `F = |B₁|²` as a function of `(s, z)`. -/
def Fh (p : ℝ × ℝ) : ℝ := (1 + p.2 ^ 2) / p.1 + Real.log p.1 ^ 2 / 4

/-- `G = B₁(F)` as a function of `(s, z)`. -/
def Gh (p : ℝ × ℝ) : ℝ := fderiv ℝ Fh p (Xh p)

/-- `H = B₁(G)` as a function of `(s, z)`. -/
def Hh (p : ℝ × ℝ) : ℝ := fderiv ℝ Gh p (Xh p)

/-- `W = (∇F × ∇G) · B₁` as a function of `(s, z)`: `-2 (F_s G_z - F_z G_s)`. -/
def Wh (p : ℝ × ℝ) : ℝ :=
  -2 * (fderiv ℝ Fh p (1, 0) * fderiv ℝ Gh p (0, 1) - fderiv ℝ Fh p (0, 1) * fderiv ℝ Gh p (1, 0))

theorem contDiffOn_Xh : ContDiffOn ℝ ∞ Xh halfPlane :=
  (contDiffOn_const.mul contDiff_snd.contDiffOn).prodMk
    ((contDiff_fst.contDiffOn.log (fun _ hp => ne_of_gt hp)).div_const 2)

theorem contDiffOn_Fh : ContDiffOn ℝ ∞ Fh halfPlane :=
  ((contDiffOn_const.add (contDiff_snd.contDiffOn.pow 2)).div contDiff_fst.contDiffOn
    (fun _ hp => ne_of_gt hp)).add (((contDiff_fst.contDiffOn.log (fun _ hp => ne_of_gt hp)).pow 2).div_const 4)

theorem contDiffOn_fderiv_apply {f : ℝ × ℝ → ℝ} {X : ℝ × ℝ → ℝ × ℝ} (hf : ContDiffOn ℝ ∞ f halfPlane)
    (hX : ContDiffOn ℝ ∞ X halfPlane) : ContDiffOn ℝ ∞ (fun p => fderiv ℝ f p (X p)) halfPlane :=
  (hf.fderiv_of_isOpen isOpen_halfPlane (by simp)).clm_apply hX

theorem contDiffOn_Gh : ContDiffOn ℝ ∞ Gh halfPlane := contDiffOn_fderiv_apply contDiffOn_Fh contDiffOn_Xh

theorem contDiffOn_Hh : ContDiffOn ℝ ∞ Hh halfPlane := contDiffOn_fderiv_apply contDiffOn_Gh contDiffOn_Xh

theorem contDiffOn_Wh : ContDiffOn ℝ ∞ Wh halfPlane :=
  contDiffOn_const.mul
    (((contDiffOn_fderiv_apply contDiffOn_Fh contDiffOn_const).mul
        (contDiffOn_fderiv_apply contDiffOn_Gh contDiffOn_const)).sub
      ((contDiffOn_fderiv_apply contDiffOn_Fh contDiffOn_const).mul
        (contDiffOn_fderiv_apply contDiffOn_Gh contDiffOn_const)))

theorem differentiableAt_of_contDiffOn {f : ℝ × ℝ → ℝ} (hf : ContDiffOn ℝ ∞ f halfPlane) {p : ℝ × ℝ}
    (hp : p ∈ halfPlane) : DifferentiableAt ℝ f p :=
  (hf.contDiffAt (isOpen_halfPlane.mem_nhds hp)).differentiableAt (by simp)

theorem fieldF_B1 {x : E3} (hx : x ∈ offAxis) : fieldF (Bnu 1) x = Fh (sz x) := by
  have hne : x 0 ^ 2 + x 1 ^ 2 ≠ 0 := ne_of_gt hx
  rw [fieldF, ← real_inner_self_eq_norm_sq, inner_eq]
  simp [Bnu, Fh, sz]
  field_simp
  ring

theorem fieldG_B1 {x : E3} (hx : x ∈ offAxis) : fieldG (Bnu 1) x = Gh (sz x) := by
  rw [fieldG, fieldDeriv, fderiv_comp_sz hx (differentiableAt_of_contDiffOn contDiffOn_Fh hx)
    (fun y hy => fieldF_B1 hy), szD_B1 hx]
  rfl

theorem fieldH_B1 {x : E3} (hx : x ∈ offAxis) : fieldH (Bnu 1) x = Hh (sz x) := by
  rw [fieldH, fieldDeriv, fderiv_comp_sz hx (differentiableAt_of_contDiffOn contDiffOn_Gh hx)
    (fun y hy => fieldG_B1 hy), szD_B1 hx]
  rfl

/-- The gradient of a function on `E3` by components. -/
theorem gradient_eq (f : E3 → ℝ) (x : E3) :
    gradient f x = !₂[fderiv ℝ f x (EuclideanSpace.single 0 1), fderiv ℝ f x (EuclideanSpace.single 1 1),
      fderiv ℝ f x (EuclideanSpace.single 2 1)] := by
  have h : ∀ v, inner ℝ (gradient f x) v = fderiv ℝ f x v := fun v => by
    rw [gradient]
    exact InnerProductSpace.toDual_symm_apply
  ext i
  have hi := h (EuclideanSpace.single i 1)
  rw [EuclideanSpace.inner_single_right] at hi
  fin_cases i <;> simpa using hi

theorem fderiv_comp_sz_single {f : E3 → ℝ} {fh : ℝ × ℝ → ℝ} {x : E3} (hx : x ∈ offAxis)
    (hfh : DifferentiableAt ℝ fh (sz x)) (hf : ∀ y ∈ offAxis, f y = fh (sz y)) :
    fderiv ℝ f x (EuclideanSpace.single 0 1) = 2 * x 0 * fderiv ℝ fh (sz x) (1, 0) ∧
      fderiv ℝ f x (EuclideanSpace.single 1 1) = 2 * x 1 * fderiv ℝ fh (sz x) (1, 0) ∧
      fderiv ℝ f x (EuclideanSpace.single 2 1) = fderiv ℝ fh (sz x) (0, 1) := by
  have e0 : szD x (EuclideanSpace.single 0 1) = (2 * x 0) • ((1 : ℝ), (0 : ℝ)) := by
    rw [szD_apply]
    simp
  have e1 : szD x (EuclideanSpace.single 1 1) = (2 * x 1) • ((1 : ℝ), (0 : ℝ)) := by
    rw [szD_apply]
    simp
  have e2 : szD x (EuclideanSpace.single 2 1) = ((0 : ℝ), (1 : ℝ)) := by
    rw [szD_apply]
    simp
  refine ⟨?_, ?_, ?_⟩
  · rw [fderiv_comp_sz hx hfh hf, e0, map_smul, smul_eq_mul]
  · rw [fderiv_comp_sz hx hfh hf, e1, map_smul, smul_eq_mul]
  · rw [fderiv_comp_sz hx hfh hf, e2]

theorem fieldW_B1 {x : E3} (hx : x ∈ offAxis) : fieldW (Bnu 1) x = Wh (sz x) := by
  have hne : x 0 ^ 2 + x 1 ^ 2 ≠ 0 := ne_of_gt hx
  obtain ⟨f0, f1, f2⟩ := fderiv_comp_sz_single hx (differentiableAt_of_contDiffOn contDiffOn_Fh hx)
    (fun y hy => fieldF_B1 hy)
  obtain ⟨g0, g1, g2⟩ := fderiv_comp_sz_single hx (differentiableAt_of_contDiffOn contDiffOn_Gh hx)
    (fun y hy => fieldG_B1 hy)
  rw [fieldW, gradient_eq, gradient_eq, f0, f1, f2, g0, g1, g2, cross_eq, inner_eq]
  simp [Bnu, Wh]
  field_simp
  ring

/-! ### The derivatives at `(1, 0)` and the inverse function theorem -/

/-- The quotient rule for real functions on the plane. -/
theorem hasFDerivAt_div₂ {f g : ℝ × ℝ → ℝ} {f' g' : ℝ × ℝ →L[ℝ] ℝ} {p : ℝ × ℝ}
    (hf : HasFDerivAt f f' p) (hg : HasFDerivAt g g' p) (h0 : g p ≠ 0) :
    HasFDerivAt (fun y => f y / g y) ((g p)⁻¹ • f' - (f p / g p ^ 2) • g') p := by
  have hinv : HasFDerivAt (fun y => (g y)⁻¹) ((-(g p ^ 2)⁻¹) • g') p :=
    (hasDerivAt_inv h0).comp_hasFDerivAt p hg
  have h := hf.mul hinv
  have e : (f p • (-(g p ^ 2)⁻¹ • g') + (g p)⁻¹ • f') = ((g p)⁻¹ • f' - (f p / g p ^ 2) • g') := by
    refine ContinuousLinearMap.ext fun v => ?_
    simp
    field_simp
    ring
  rw [e] at h
  refine h.congr_of_eventuallyEq (Filter.Eventually.of_forall fun y => ?_)
  simp [div_eq_mul_inv]

theorem hasFDerivAt_Fh {p : ℝ × ℝ} (hp : p ∈ halfPlane) :
    HasFDerivAt Fh ((-(1 + p.2 ^ 2) / p.1 ^ 2 + Real.log p.1 / (2 * p.1)) • ContinuousLinearMap.fst ℝ ℝ ℝ
      + (2 * p.2 / p.1) • ContinuousLinearMap.snd ℝ ℝ ℝ) p := by
  have hne : p.1 ≠ 0 := ne_of_gt hp
  have h1 : HasFDerivAt (fun q : ℝ × ℝ => q.1) (ContinuousLinearMap.fst ℝ ℝ ℝ) p := hasFDerivAt_fst
  have h2 : HasFDerivAt (fun q : ℝ × ℝ => q.2) (ContinuousLinearMap.snd ℝ ℝ ℝ) p := hasFDerivAt_snd
  have hN : HasFDerivAt (fun q : ℝ × ℝ => 1 + q.2 ^ 2) _ p := (h2.pow 2).const_add 1
  have hL : HasFDerivAt (fun q : ℝ × ℝ => Real.log q.1 ^ 2) _ p := (h1.log hne).pow 2
  have h := (hasFDerivAt_div₂ hN h1 hne).add (hL.const_mul (1 / 4 : ℝ))
  refine (h.congr_fderiv (ContinuousLinearMap.ext fun v => ?_)).congr_of_eventuallyEq
    (Filter.Eventually.of_forall fun q => ?_)
  · simp
    field_simp
    ring
  · simp [Fh]
    ring

theorem Gh_eq {p : ℝ × ℝ} (hp : p ∈ halfPlane) :
    Gh p = p.2 * (2 * Real.log p.1 / p.1 - 2 * (1 + p.2 ^ 2) / p.1 ^ 2) := by
  have hne : p.1 ≠ 0 := ne_of_gt hp
  rw [Gh, (hasFDerivAt_Fh hp).fderiv]
  simp [Xh]
  field_simp
  ring

theorem fderiv_Fh_one_zero : fderiv ℝ Fh (1, 0) = -ContinuousLinearMap.fst ℝ ℝ ℝ := by
  rw [(hasFDerivAt_Fh one_zero_mem_halfPlane).fderiv]
  refine ContinuousLinearMap.ext fun v => ?_
  simp

theorem hasFDerivAt_Gh : HasFDerivAt Gh ((-2 : ℝ) • ContinuousLinearMap.snd ℝ ℝ ℝ) (1, 0) := by
  have h1 : HasFDerivAt (fun q : ℝ × ℝ => q.1) (ContinuousLinearMap.fst ℝ ℝ ℝ) ((1 : ℝ), (0 : ℝ)) :=
    hasFDerivAt_fst
  have h2 : HasFDerivAt (fun q : ℝ × ℝ => q.2) (ContinuousLinearMap.snd ℝ ℝ ℝ) ((1 : ℝ), (0 : ℝ)) :=
    hasFDerivAt_snd
  have hA : DifferentiableAt ℝ (fun q : ℝ × ℝ => 2 * Real.log q.1 / q.1 - 2 * (1 + q.2 ^ 2) / q.1 ^ 2)
      ((1 : ℝ), (0 : ℝ)) := by
    have d1 : DifferentiableAt ℝ (fun q : ℝ × ℝ => q.1) ((1 : ℝ), (0 : ℝ)) := h1.differentiableAt
    have d2 : DifferentiableAt ℝ (fun q : ℝ × ℝ => q.2) ((1 : ℝ), (0 : ℝ)) := h2.differentiableAt
    have dl : DifferentiableAt ℝ (fun q : ℝ × ℝ => Real.log q.1) ((1 : ℝ), (0 : ℝ)) :=
      DifferentiableAt.log d1 (by norm_num)
    have dA1 : DifferentiableAt ℝ (fun q : ℝ × ℝ => 2 * Real.log q.1 / q.1) ((1 : ℝ), (0 : ℝ)) :=
      (hasFDerivAt_div₂ (dl.const_mul 2).hasFDerivAt h1 (by norm_num)).differentiableAt
    have dA2 : DifferentiableAt ℝ (fun q : ℝ × ℝ => 2 * (1 + q.2 ^ 2) / q.1 ^ 2) ((1 : ℝ), (0 : ℝ)) :=
      (hasFDerivAt_div₂ (((d2.pow 2).const_add 1).const_mul 2).hasFDerivAt (h1.pow 2)
        (by norm_num)).differentiableAt
    exact dA1.sub dA2
  have h := h2.mul hA.hasFDerivAt
  refine (h.congr_fderiv (ContinuousLinearMap.ext fun v => ?_)).congr_of_eventuallyEq ?_
  · simp
  · filter_upwards [isOpen_halfPlane.mem_nhds one_zero_mem_halfPlane] with q hq
    exact Gh_eq hq

theorem Wh_one_zero : Wh (1, 0) = -4 := by
  rw [Wh, fderiv_Fh_one_zero, hasFDerivAt_Gh.fderiv]
  simp
  norm_num

/-- `(s, z) ↦ (F, G)`. -/
def PhiFG (p : ℝ × ℝ) : ℝ × ℝ := (Fh p, Gh p)

/-- The derivative of `(s, z) ↦ (F, G)` at `(1, 0)`: `(a, b) ↦ (-a, -2b)`. -/
def dPhi : (ℝ × ℝ) ≃L[ℝ] (ℝ × ℝ) :=
  ContinuousLinearEquiv.equivOfInverse
    ((-ContinuousLinearMap.fst ℝ ℝ ℝ).prod ((-2 : ℝ) • ContinuousLinearMap.snd ℝ ℝ ℝ))
    ((-ContinuousLinearMap.fst ℝ ℝ ℝ).prod ((-1 / 2 : ℝ) • ContinuousLinearMap.snd ℝ ℝ ℝ))
    (fun v => Prod.ext (by simp) (by simp; ring)) (fun v => Prod.ext (by simp) (by simp; ring))

theorem hasFDerivAt_PhiFG : HasFDerivAt PhiFG (dPhi : ℝ × ℝ →L[ℝ] ℝ × ℝ) (1, 0) := by
  have h := (hasFDerivAt_Fh one_zero_mem_halfPlane).prodMk hasFDerivAt_Gh
  rw [← (hasFDerivAt_Fh one_zero_mem_halfPlane).fderiv, fderiv_Fh_one_zero] at h
  exact h.congr_fderiv (ContinuousLinearMap.ext fun v => rfl)

theorem contDiffAt_PhiFG : ContDiffAt ℝ ∞ PhiFG (1, 0) :=
  (contDiffOn_Fh.prodMk contDiffOn_Gh).contDiffAt (isOpen_halfPlane.mem_nhds one_zero_mem_halfPlane)

theorem PhiFG_one_zero : PhiFG (1, 0) = (1, 0) := by
  refine Prod.ext ?_ ?_
  · simp [PhiFG, Fh]
  · simp [PhiFG, Gh_eq one_zero_mem_halfPlane]

/-- The inverse function theorem for `(s, z) ↦ (F, G)` at `(1, 0)`. -/
theorem exists_local_inverse : ∃ (V : Set (ℝ × ℝ)) (Ψ : ℝ × ℝ → ℝ × ℝ), IsOpen V ∧ ((1 : ℝ), (0 : ℝ)) ∈ V ∧
    (∀ p ∈ V, Ψ (PhiFG p) = p) ∧ ContDiffAt ℝ ∞ Ψ (1, 0) := by
  have hn : (∞ : WithTop ℕ∞) ≠ 0 := by simp
  have hΨ := contDiffAt_PhiFG.to_localInverse hasFDerivAt_PhiFG hn
  rw [PhiFG_one_zero] at hΨ
  exact ⟨(contDiffAt_PhiFG.toOpenPartialHomeomorph PhiFG hasFDerivAt_PhiFG hn).source,
    contDiffAt_PhiFG.localInverse hasFDerivAt_PhiFG hn,
    (contDiffAt_PhiFG.toOpenPartialHomeomorph PhiFG hasFDerivAt_PhiFG hn).open_source,
    contDiffAt_PhiFG.mem_toOpenPartialHomeomorph_source hasFDerivAt_PhiFG hn,
    fun p hp => (contDiffAt_PhiFG.toOpenPartialHomeomorph PhiFG hasFDerivAt_PhiFG hn).left_inv hp, hΨ⟩

/-! ### The profile -/

/-- `B₁ = ∇(φ + z log R)` has a profile on a neighbourhood of the unit circle. -/
theorem exists_profile_B1 :
    ∃ (U : Set E3) (h w : ℝ × ℝ → ℝ), IsProfile (Bnu 1) U h w ∧ Set.range circle ⊆ U := by
  obtain ⟨V, Ψ, hVo, h10, hinv, hΨ⟩ := exists_local_inverse
  have hV'o : IsOpen (V ∩ (halfPlane ∩ Wh ⁻¹' {0}ᶜ)) :=
    hVo.inter (contDiffOn_Wh.continuousOn.isOpen_inter_preimage isOpen_halfPlane isOpen_compl_singleton)
  have h10' : ((1 : ℝ), (0 : ℝ)) ∈ V ∩ (halfPlane ∩ Wh ⁻¹' {0}ᶜ) :=
    ⟨h10, one_zero_mem_halfPlane, by simp [Wh_one_zero]⟩
  have hΨ10 : Ψ (1, 0) = (1, 0) := by
    have := hinv _ h10
    rwa [PhiFG_one_zero] at this
  have hnhds : halfPlane ∈ 𝓝 ((1 : ℝ), (0 : ℝ)) := isOpen_halfPlane.mem_nhds one_zero_mem_halfPlane
  refine ⟨sz ⁻¹' (V ∩ (halfPlane ∩ Wh ⁻¹' {0}ᶜ)), Hh ∘ Ψ, Wh ∘ Ψ, ?_, ?_⟩
  · refine
      { isOpen := hV'o.preimage continuous_sz
        W_ne_zero := fun x hx => ?_
        H_eq := fun x hx => ?_
        W_eq := fun x hx => ?_
        contDiffAt_h := ?_
        contDiffAt_w := ?_
        w_ne_zero := ?_ }
    · have hoff : x ∈ offAxis := hx.2.1
      rw [fieldW_B1 hoff]
      exact hx.2.2
    · have hoff : x ∈ offAxis := hx.2.1
      rw [fieldH_B1 hoff, fieldF_B1 hoff, fieldG_B1 hoff]
      show Hh (sz x) = Hh (Ψ (PhiFG (sz x)))
      rw [hinv _ hx.1]
    · have hoff : x ∈ offAxis := hx.2.1
      rw [fieldW_B1 hoff, fieldF_B1 hoff, fieldG_B1 hoff]
      show Wh (sz x) = Wh (Ψ (PhiFG (sz x)))
      rw [hinv _ hx.1]
    · refine ContDiffAt.comp _ ?_ hΨ
      rw [hΨ10]
      exact contDiffOn_Hh.contDiffAt hnhds
    · refine ContDiffAt.comp _ ?_ hΨ
      rw [hΨ10]
      exact contDiffOn_Wh.contDiffAt hnhds
    · show Wh (Ψ (1, 0)) ≠ 0
      rw [hΨ10, Wh_one_zero]
      norm_num
  · rintro _ ⟨t, rfl⟩
    rw [Set.mem_preimage, sz_circle]
    exact h10'

end

end QS.AxisWitness
