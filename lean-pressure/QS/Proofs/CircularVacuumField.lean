module

public import QS.Proofs.CircularVacuumMap
public import QS.Defs.Filling
public import QS.Defs.Equilibrium
public import QS.Defs.FillingExamples
import QS.Lib.Vector3
import QS.Proofs.FillingExampleAngles
import QS.Proofs.FillingExampleCalculus
import QS.Proofs.RotationExampleOrbit
import QS.Proofs.RotationExampleAction
import Mathlib.Analysis.Calculus.InverseFunctionTheorem.ContDiff
import Mathlib.Analysis.Calculus.FDeriv.Prod
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Topology.Algebra.Module.FiniteDimension
import Mathlib.Analysis.InnerProductSpace.Calculus

/-! Lane M313. The band, label and field of the circular vacuum collar.

On a thin collar (`IsCollar`: `|∂_θY| > 0` and `Y` injective modulo `2π` in `θ`) the map `G` is
injective modulo the periods, so a choice of preimage defines the label `lab` (`lab ∘ G = t`)
and the field `field` (`field ∘ G = H`) on `V = G (slab ε)`. The inverse function theorem makes
them smooth. Locally `field = ∇θ̃` for the angle `θ̃` of the local inverse, so `curl = 0`, and
`field = q⁻¹ (∇lab × e_z × x)`, so `div = 0` (`QS/Lib/Vector3`). -/

@[expose] public section

namespace QS.CircularVacuum

open Real FillingExample RotationExample Filter Topology
open scoped ContDiff

noncomputable section

/-- A thin collar: positive `|∂_θY|²` and injectivity modulo the period. -/
structure IsCollar (δ ε : ℝ) (Y : ℝ × ℝ → ℝ × ℝ) : Prop where
  pos : 0 < ε
  le : ε ≤ δ
  n2_pos : ∀ m ∈ slab ε, 0 < n2 Y m
  inj : ∀ t ∈ Set.Ioo (-ε) ε, ∀ t' ∈ Set.Ioo (-ε) ε, ∀ θ θ' : ℝ,
    Y (t, θ) = Y (t', θ') → t = t' ∧ SameAngle θ θ'

variable {Y : ℝ × ℝ → ℝ × ℝ} {δ ε : ℝ}

/-! ### Periods -/

theorem Y_sameAngle (h : IsCircularVacuumSolution δ Y) {t : ℝ} (ht : t ∈ Set.Ioo (-δ) δ)
    {θ θ' : ℝ} (hθ : SameAngle θ θ') : Y (t, θ) = Y (t, θ') := by
  obtain ⟨k, hk⟩ := hθ
  have hp : Function.Periodic (fun θ => Y (t, θ)) (2 * π) := h.periodic t ht
  rw [show θ = θ' + (k : ℝ) * (2 * π) by linarith]
  exact (hp.int_mul k) θ'

theorem fderivY_sameAngle (h : IsCircularVacuumSolution δ Y) {t : ℝ} (ht : t ∈ Set.Ioo (-δ) δ)
    {θ θ' : ℝ} (hθ : SameAngle θ θ') : fderiv ℝ Y (t, θ) = fderiv ℝ Y (t, θ') := by
  have hp : Function.Periodic (fun θ => fderiv ℝ Y (t, θ)) (2 * π) := by
    intro θ
    have e : ((t, θ + 2 * π) : ℝ × ℝ) = (t, θ) + (0, 2 * π) := by ext <;> simp
    simp only
    rw [e, ← fderiv_comp_add_right]
    apply Filter.EventuallyEq.fderiv_eq
    filter_upwards [(isOpen_Ioo.prod isOpen_univ).mem_nhds
      (show ((t, θ) : ℝ × ℝ) ∈ Set.Ioo (-δ) δ ×ˢ Set.univ from ⟨ht, trivial⟩)] with x hx
    have e' : x + ((0 : ℝ), 2 * π) = (x.1, x.2 + 2 * π) := by ext <;> simp
    rw [e']
    exact h.periodic x.1 hx.1 x.2
  obtain ⟨k, hk⟩ := hθ
  rw [show θ = θ' + (k : ℝ) * (2 * π) by linarith]
  exact (hp.int_mul k) θ'

theorem frame_sameAngle {φ φ' : ℝ} (h : SameAngle φ φ') (a b c : ℝ) :
    frame φ a b c = frame φ' a b c := by
  simp [frame, cos_eq_of_sameAngle h, sin_eq_of_sameAngle h]

/-- Two points with the same label and angles equal modulo `2π`. -/
def Congr (m m' : Q) : Prop := m.1 = m'.1 ∧ SameAngle m.2.1 m'.2.1 ∧ SameAngle m.2.2 m'.2.2

theorem congr_mer (h : IsCircularVacuumSolution δ Y) {m m' : Q} (hm : m ∈ slab δ)
    (c : Congr m m') : Y (m.1, m.2.1) = Y (m'.1, m'.2.1) ∧
      fderiv ℝ Y (m.1, m.2.1) = fderiv ℝ Y (m'.1, m'.2.1) := by
  obtain ⟨e1, e2, -⟩ := c
  have ht := mem_slab.1 hm
  rw [← e1]
  exact ⟨Y_sameAngle h ht e2, fderivY_sameAngle h ht e2⟩

theorem G_congr (h : IsCircularVacuumSolution δ Y) {m m' : Q} (hm : m ∈ slab δ)
    (c : Congr m m') : G Y m = G Y m' := by
  obtain ⟨e, -⟩ := congr_mer h hm c
  simp only [G]; rw [e]; exact frame_sameAngle c.2.2 _ _ _

theorem H_congr (h : IsCircularVacuumSolution δ Y) {m m' : Q} (hm : m ∈ slab δ)
    (c : Congr m m') : H Y m = H Y m' := by
  obtain ⟨-, e⟩ := congr_mer h hm c
  simp only [H, n2, P]; rw [e]; exact frame_sameAngle c.2.2 _ _ _

theorem E_congr (h : IsCircularVacuumSolution δ Y) {m m' : Q} (hm : m ∈ slab δ)
    (c : Congr m m') : E Y m = E Y m' := by
  obtain ⟨e', e⟩ := congr_mer h hm c
  simp only [E, n2, P, rad]; rw [e, e']; exact frame_sameAngle c.2.2 _ _ _

/-- `G` is injective modulo the periods on the collar. -/
theorem G_inj (h : IsCircularVacuumSolution δ Y) (C : IsCollar δ ε Y) {m m' : Q}
    (hm : m ∈ slab ε) (hm' : m' ∈ slab ε) (e : G Y m = G Y m') : Congr m m' := by
  have hr := rad_pos h (slab_mono C.le hm)
  have hr' := rad_pos h (slab_mono C.le hm')
  have eq := congrArg FillingExample.q e
  simp only [G, q_frame] at eq
  have hρ : (Y (m.1, m.2.1)).1 = (Y (m'.1, m'.2.1)).1 := by
    simp only [rad] at hr hr'; nlinarith
  have e0 := congrArg (fun x : E3 => x 0) e
  have e1 := congrArg (fun x : E3 => x 1) e
  have e2 := congrArg (fun x : E3 => x 2) e
  simp only [G, frame_apply0, frame_apply1, frame_apply2] at e0 e1 e2
  rw [hρ] at e0 e1
  have hr'' : (Y (m'.1, m'.2.1)).1 ≠ 0 := hr'.ne'
  have hc : cos m.2.2 = cos m'.2.2 := by
    have := mul_left_cancel₀ hr'' (by linarith : (Y (m'.1, m'.2.1)).1 * cos m.2.2 =
      (Y (m'.1, m'.2.1)).1 * cos m'.2.2)
    exact this
  have hs : sin m.2.2 = sin m'.2.2 := by
    have := mul_left_cancel₀ hr'' (by linarith : (Y (m'.1, m'.2.1)).1 * sin m.2.2 =
      (Y (m'.1, m'.2.1)).1 * sin m'.2.2)
    exact this
  have hY : Y (m.1, m.2.1) = Y (m'.1, m'.2.1) := Prod.ext hρ (by linarith)
  obtain ⟨t1, t2⟩ := C.inj _ (mem_slab.1 hm) _ (mem_slab.1 hm') _ _ hY
  exact ⟨t1, t2, sameAngle_of_cos_sin hc hs⟩

/-! ### Band, label and field -/

variable (Y ε)

/-- The collar. -/
def V : Set E3 := G Y '' slab ε

/-- A chosen preimage. -/
def preim (x : E3) : Q := Classical.epsilon fun m => m ∈ slab ε ∧ G Y m = x

/-- The label. -/
def lab (x : E3) : ℝ := (preim Y ε x).1

/-- The field. -/
def field (x : E3) : E3 := H Y (preim Y ε x)

variable {Y ε}

theorem preim_spec {x : E3} (hx : x ∈ V Y ε) : preim Y ε x ∈ slab ε ∧ G Y (preim Y ε x) = x := by
  obtain ⟨m, hm, e⟩ := hx
  exact Classical.epsilon_spec (p := fun m => m ∈ slab ε ∧ G Y m = x) ⟨m, hm, e⟩

theorem preim_G (h : IsCircularVacuumSolution δ Y) (C : IsCollar δ ε Y) {m : Q}
    (hm : m ∈ slab ε) : Congr (preim Y ε (G Y m)) m :=
  G_inj h C (preim_spec ⟨m, hm, rfl⟩).1 hm (preim_spec ⟨m, hm, rfl⟩).2

theorem lab_G (h : IsCircularVacuumSolution δ Y) (C : IsCollar δ ε Y) {m : Q}
    (hm : m ∈ slab ε) : lab Y ε (G Y m) = m.1 :=
  (preim_G h C hm).1

theorem field_G (h : IsCircularVacuumSolution δ Y) (C : IsCollar δ ε Y) {m : Q}
    (hm : m ∈ slab ε) : field Y ε (G Y m) = H Y m :=
  H_congr h (slab_mono C.le (preim_spec ⟨m, hm, rfl⟩).1) (preim_G h C hm)

/-! ### The local inverse -/

/-- The differential as a linear equivalence. -/
def dGequiv (h : IsCircularVacuumSolution δ Y) (C : IsCollar δ ε Y) {m : Q}
    (hm : m ∈ slab ε) : Q ≃L[ℝ] E3 :=
  (LinearEquiv.ofBijective (fderiv ℝ (G Y) m : Q →ₗ[ℝ] E3)
    ⟨dG_injective h (slab_mono C.le hm) (C.n2_pos m hm),
      (LinearMap.injective_iff_surjective_of_finrank_eq_finrank (by simp)).1
        (dG_injective h (slab_mono C.le hm) (C.n2_pos m hm))⟩).toContinuousLinearEquiv

theorem hasFDerivAt_G (h : IsCircularVacuumSolution δ Y) (C : IsCollar δ ε Y) {m : Q}
    (hm : m ∈ slab ε) :
    HasFDerivAt (G Y) ((dGequiv h C hm : Q ≃L[ℝ] E3) : Q →L[ℝ] E3) m := by
  have e : ((dGequiv h C hm : Q ≃L[ℝ] E3) : Q →L[ℝ] E3) = fderiv ℝ (G Y) m := by
    ext w <;> rfl
  rw [e]
  exact ((contDiffAt_G h (slab_mono C.le hm)).differentiableAt (by simp)).hasFDerivAt

theorem dG_surjective (h : IsCircularVacuumSolution δ Y) (C : IsCollar δ ε Y) {m : Q}
    (hm : m ∈ slab ε) (v : E3) : ∃ w, dG Y m w = v := by
  obtain ⟨w, hw⟩ := (dGequiv h C hm).surjective v
  refine ⟨w, ?_⟩
  rw [← fderiv_G_eq h (slab_mono C.le hm)]
  exact hw

/-- A local smooth inverse on an open neighbourhood. -/
theorem exists_local_inverse (h : IsCircularVacuumSolution δ Y) (C : IsCollar δ ε Y) {x : E3}
    (hx : x ∈ V Y ε) : ∃ N : Set E3, IsOpen N ∧ x ∈ N ∧ ∃ σ : E3 → Q,
      ∀ y ∈ N, σ y ∈ slab ε ∧ G Y (σ y) = y ∧ ContDiffAt ℝ ∞ σ y := by
  obtain ⟨m, hm, rfl⟩ := hx
  have hG := contDiffAt_G h (slab_mono C.le hm)
  set Φ := hG.toOpenPartialHomeomorph (G Y) (hasFDerivAt_G h C hm) (by simp)
  have hsrc : m ∈ Φ.source := hG.mem_toOpenPartialHomeomorph_source _ _
  have htgt : G Y m ∈ Φ.target :=
    hG.image_mem_toOpenPartialHomeomorph_target (hasFDerivAt_G h C hm) (by simp)
  refine ⟨Φ.target ∩ Φ.symm ⁻¹' slab ε,
    Φ.continuousOn_symm.isOpen_inter_preimage Φ.open_target (isOpen_slab ε), ⟨htgt, ?_⟩,
    Φ.symm, fun y hy => ⟨hy.2, Φ.right_inv hy.1, ?_⟩⟩
  · show Φ.symm (G Y m) ∈ slab ε
    have : Φ.symm (G Y m) = m := Φ.left_inv hsrc
    rw [this]; exact hm
  · exact Φ.contDiffAt_symm hy.1 (hasFDerivAt_G h C hy.2)
      (contDiffAt_G h (slab_mono C.le hy.2))

theorem fderiv_inverse (h : IsCircularVacuumSolution δ Y) (C : IsCollar δ ε Y) {N : Set E3}
    (hN : IsOpen N) {σ : E3 → Q}
    (hσ : ∀ y ∈ N, σ y ∈ slab ε ∧ G Y (σ y) = y ∧ ContDiffAt ℝ ∞ σ y) {y : E3} (hy : y ∈ N)
    (w : Q) : fderiv ℝ σ y (dG Y (σ y) w) = w := by
  obtain ⟨h1, h2, h3⟩ := hσ y hy
  have hGd : HasFDerivAt (G Y) (fderiv ℝ (G Y) (σ y)) (σ y) :=
    ((contDiffAt_G h (slab_mono C.le h1)).differentiableAt (by simp)).hasFDerivAt
  have hσd : HasFDerivAt σ (fderiv ℝ σ y) y := (h3.differentiableAt (by simp)).hasFDerivAt
  have hc := hGd.comp y hσd
  have hev : G Y ∘ σ =ᶠ[𝓝 y] id := by
    filter_upwards [hN.mem_nhds hy] with z hz
    exact (hσ z hz).2.1
  have hid := (hasFDerivAt_id (𝕜 := ℝ) y).congr_of_eventuallyEq hev
  have e := hc.unique hid
  have inj := dG_injective h (slab_mono C.le h1) (C.n2_pos _ h1)
  apply inj
  have := congrArg (fun L : E3 →L[ℝ] E3 => L (dG Y (σ y) w)) e
  simp only [ContinuousLinearMap.coe_comp', Function.comp_apply, ContinuousLinearMap.coe_id',
    id_eq] at this
  rw [this, fderiv_G_eq h (slab_mono C.le h1)]

/-- A gradient is determined by its values on the image of `dG`. -/
theorem gradient_eq_of_dual (h : IsCircularVacuumSolution δ Y) (C : IsCollar δ ε Y) {f : E3 → ℝ}
    {y : E3} {m : Q} (hm : m ∈ slab ε) {c : E3}
    (hf : ∀ w, fderiv ℝ f y (dG Y m w) = inner ℝ c (dG Y m w)) : gradient f y = c := by
  apply ext_inner_right ℝ
  intro v
  obtain ⟨w, rfl⟩ := dG_surjective h C hm v
  rw [← fderiv_eq_inner_gradient, hf]

theorem field_eq_H (h : IsCircularVacuumSolution δ Y) (C : IsCollar δ ε Y) {m : Q}
    (hm : m ∈ slab ε) {y : E3} (hy : G Y m = y) : field Y ε y = H Y m := by
  rw [← hy, field_G h C hm]

theorem lab_eq (h : IsCircularVacuumSolution δ Y) (C : IsCollar δ ε Y) {m : Q}
    (hm : m ∈ slab ε) {y : E3} (hy : G Y m = y) : lab Y ε y = m.1 := by
  rw [← hy, lab_G h C hm]

/-- In a local inverse chart: the label is the first coordinate, its gradient is `E`. -/
theorem local_label (h : IsCircularVacuumSolution δ Y) (C : IsCollar δ ε Y) {N : Set E3}
    (hN : IsOpen N) {σ : E3 → Q}
    (hσ : ∀ y ∈ N, σ y ∈ slab ε ∧ G Y (σ y) = y ∧ ContDiffAt ℝ ∞ σ y) {y : E3} (hy : y ∈ N) :
    lab Y ε =ᶠ[𝓝 y] (fun z => (σ z).1) ∧ ContDiffAt ℝ ∞ (lab Y ε) y ∧
      gradient (lab Y ε) y = E Y (σ y) ∧ ∀ w, fderiv ℝ (lab Y ε) y (dG Y (σ y) w) = w.1 := by
  have hev : lab Y ε =ᶠ[𝓝 y] (fun z => (σ z).1) := by
    filter_upwards [hN.mem_nhds hy] with z hz
    exact lab_eq h C (hσ z hz).1 (hσ z hz).2.1
  obtain ⟨h1, -, h3⟩ := hσ y hy
  have hc : ContDiffAt ℝ ∞ (fun z => (σ z).1) y := contDiffAt_fst.comp y h3
  have hσd : HasFDerivAt σ (fderiv ℝ σ y) y := (h3.differentiableAt (by simp)).hasFDerivAt
  have hfst : HasFDerivAt (fun z => (σ z).1)
      ((ContinuousLinearMap.fst ℝ ℝ (ℝ × ℝ)).comp (fderiv ℝ σ y)) y :=
    hasFDerivAt_fst.comp y hσd
  have hd : ∀ w, fderiv ℝ (lab Y ε) y (dG Y (σ y) w) = w.1 := by
    intro w
    rw [hev.fderiv_eq, hfst.fderiv]
    simp [fderiv_inverse h C hN hσ hy w]
  refine ⟨hev, hc.congr_of_eventuallyEq hev, ?_, hd⟩
  apply gradient_eq_of_dual h C h1
  intro w
  rw [hd, inner_E_dG h (slab_mono C.le h1) (C.n2_pos _ h1)]

end

end QS.CircularVacuum
