module

public import QS.Lib.CauchyKovalevskaya
import QS.Lib.CauchyKovalevskayaTube
import Mathlib.Analysis.Calculus.FDeriv.Analytic
import Mathlib.Analysis.Calculus.FDeriv.Symmetric
import Mathlib.Analysis.Calculus.Deriv.Prod
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.Deriv.Shift
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Comp
import Mathlib.Analysis.Analytic.Constructions

/-! Reduction of Δψ = H(y,ψ,∇ψ) along an embedded analytic plane curve to the periodic
normal form. All Euclidean dot products and squared lengths are written in coordinates. -/

@[expose] public section

namespace QS.CK

open Filter Topology

noncomputable section

/-- Position, value and Cartesian gradient. -/
abbrev PlaneArgs := (ℝ × ℝ) × ℝ × (ℝ × ℝ)

def lengthSq (v : ℝ × ℝ) : ℝ := v.1 ^ 2 + v.2 ^ 2

/-- A regular closed analytic curve with a chosen analytic unit normal. -/
structure NormalCurve (L : ℝ) (γ ν : ℝ → ℝ × ℝ) : Prop where
  period_pos : 0 < L
  periodic : Function.Periodic γ L
  analytic : ∀ s, AnalyticAt ℝ γ s
  regular : ∀ s, 0 < lengthSq (deriv γ s)
  embedded : ∀ s r, γ s = γ r → ∃ k : ℤ, s - r = (k : ℝ) * L
  normal_periodic : Function.Periodic ν L
  normal_analytic : ∀ s, AnalyticAt ℝ ν s
  unit : ∀ s, lengthSq (ν s) = 1
  orthogonal : ∀ s, (deriv γ s).1 * (ν s).1 + (deriv γ s).2 * (ν s).2 = 0

/-- Normal displacement t at parameter s. -/
def tube (γ ν : ℝ → ℝ × ℝ) (q : ℝ × ℝ) := γ q.2 + q.1 • ν q.2

/-- Tangent vector Xₛ at fixed t for X = tube γ ν. -/
def tangent (γ ν : ℝ → ℝ × ℝ) (q : ℝ × ℝ) := deriv γ q.2 + q.1 • deriv ν q.2

/-- The diagonal metric coefficient w = Xₛ · Xₛ. -/
def weight (γ ν : ℝ → ℝ × ℝ) (q : ℝ × ℝ) := lengthSq (tangent γ ν q)

/-- Right side for uₜₜ, where u = ψ ∘ X. In the metric diag(1,w) the Laplacian is
uₜₜ + wₜ uₜ/(2w) + uₛₛ/w − wₛ uₛ/(2w²). -/
def normalRHS (γ ν : ℝ → ℝ × ℝ) (H : PlaneArgs → ℝ) (a : Args) : ℝ :=
  let q := a.1
  let w := weight γ ν
  let p := a.2.2.1
  let grad := p.1 • ν q.2 + (p.2 / w q) • tangent γ ν q
  H (tube γ ν q, a.2.1, grad) - d₁ w q * p.1 / (2 * w q) - a.2.2.2.2 / w q +
    d₂ w q * p.2 / (2 * w q ^ 2)

/-- Analytic data on the curve. Only the resulting initial Cartesian jets enter H. -/
structure CurveData (L : ℝ) (γ ν : ℝ → ℝ × ℝ) (H : PlaneArgs → ℝ) (g h : ℝ → ℝ) : Prop where
  curve : NormalCurve L γ ν
  g_periodic : Function.Periodic g L
  h_periodic : Function.Periodic h L
  g_analytic : ∀ s, AnalyticAt ℝ g s
  h_analytic : ∀ s, AnalyticAt ℝ h s
  H_analytic : ∀ s, AnalyticAt ℝ H (γ s, g s,
    h s • ν s + (deriv g s / lengthSq (deriv γ s)) • deriv γ s)

/-- Cartesian problem on an open neighbourhood of the whole curve. -/
structure CurveSolution (γ ν : ℝ → ℝ × ℝ) (H : PlaneArgs → ℝ) (g h : ℝ → ℝ)
    (U : Set (ℝ × ℝ)) (ψ : ℝ × ℝ → ℝ) : Prop where
  isOpen : IsOpen U
  contains : Set.range γ ⊆ U
  analytic : AnalyticOnNhd ℝ ψ U
  equation : ∀ y ∈ U, d₁ (d₁ ψ) y + d₂ (d₂ ψ) y = H (y, ψ y, (d₁ ψ y, d₂ ψ y))
  value : ∀ s, ψ (γ s) = g s
  normal : ∀ s, fderiv ℝ ψ (γ s) (ν s) = h s

/-- For comparison with a solution constructed only along an open arc. -/
def CurveSolutionAt (γ ν : ℝ → ℝ × ℝ) (H : PlaneArgs → ℝ) (g h : ℝ → ℝ)
    (s : ℝ) (φ : ℝ × ℝ → ℝ) : Prop :=
  AnalyticAt ℝ φ (γ s) ∧
  (∀ᶠ y in 𝓝 (γ s), d₁ (d₁ φ) y + d₂ (d₂ φ) y = H (y, φ y, (d₁ φ y, d₂ φ y))) ∧
  ∀ᶠ r in 𝓝 s, φ (γ r) = g r ∧ fderiv ℝ φ (γ r) (ν r) = h r

/-- Second derivative Xₛₛ of X = tube γ ν (lane M315, for the proof below). -/
def curvature (γ ν : ℝ → ℝ × ℝ) (q : ℝ × ℝ) : ℝ × ℝ :=
  deriv (deriv γ) q.2 + q.1 • deriv (deriv ν) q.2

end

/-! Lane M315: lemmas for the proof of `normalCoordinates`. -/

namespace NormalCurve

variable {L : ℝ} {γ ν : ℝ → ℝ × ℝ}

theorem hasDerivAt_γ (hc : NormalCurve L γ ν) (s : ℝ) : HasDerivAt γ (deriv γ s) s :=
  (hc.analytic s).differentiableAt.hasDerivAt

theorem hasDerivAt_dγ (hc : NormalCurve L γ ν) (s : ℝ) :
    HasDerivAt (deriv γ) (deriv (deriv γ) s) s :=
  (hc.analytic s).deriv.differentiableAt.hasDerivAt

theorem hasDerivAt_ν (hc : NormalCurve L γ ν) (s : ℝ) : HasDerivAt ν (deriv ν s) s :=
  (hc.normal_analytic s).differentiableAt.hasDerivAt

theorem hasDerivAt_dν (hc : NormalCurve L γ ν) (s : ℝ) :
    HasDerivAt (deriv ν) (deriv (deriv ν) s) s :=
  (hc.normal_analytic s).deriv.differentiableAt.hasDerivAt

theorem normal_deriv (hc : NormalCurve L γ ν) (s : ℝ) :
    (ν s).1 * (deriv ν s).1 + (ν s).2 * (deriv ν s).2 = 0 := by
  have h := ((hasDerivAt_fst' (hc.hasDerivAt_ν s)).pow 2).add
    ((hasDerivAt_snd' (hc.hasDerivAt_ν s)).pow 2)
  have h0 : HasDerivAt (fun s => (ν s).1 ^ 2 + (ν s).2 ^ 2) 0 s := by
    have : (fun s => (ν s).1 ^ 2 + (ν s).2 ^ 2) = fun _ => (1 : ℝ) := funext hc.unit
    rw [this]; exact hasDerivAt_const _ _
  have := h.unique h0
  norm_num at this
  linear_combination this / 2

theorem tangent_normal (hc : NormalCurve L γ ν) (q : ℝ × ℝ) :
    (tangent γ ν q).1 * (ν q.2).1 + (tangent γ ν q).2 * (ν q.2).2 = 0 := by
  have h1 := hc.orthogonal q.2
  have h2 := hc.normal_deriv q.2
  simp only [tangent, Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
  linear_combination h1 + q.1 * h2

theorem tube_t (t s : ℝ) : HasDerivAt (fun t => tube γ ν (t, s)) (ν s) t := by
  have := ((hasDerivAt_id t).smul_const (ν s)).const_add (γ s)
  simpa [tube] using this

theorem tube_s (hc : NormalCurve L γ ν) (t s : ℝ) :
    HasDerivAt (fun s => tube γ ν (t, s)) (tangent γ ν (t, s)) s := by
  exact (hc.hasDerivAt_γ s).add ((hc.hasDerivAt_ν s).const_smul t)

theorem tangent_t (t s : ℝ) : HasDerivAt (fun t => tangent γ ν (t, s)) (deriv ν s) t := by
  have := ((hasDerivAt_id t).smul_const (deriv ν s)).const_add (deriv γ s)
  simpa [tangent] using this

theorem tangent_s (hc : NormalCurve L γ ν) (t s : ℝ) :
    HasDerivAt (fun s => tangent γ ν (t, s)) (curvature γ ν (t, s)) s := by
  exact (hc.hasDerivAt_dγ s).add ((hc.hasDerivAt_dν s).const_smul t)

theorem curvature_normal (hc : NormalCurve L γ ν) (q : ℝ × ℝ) :
    (curvature γ ν q).1 * (ν q.2).1 + (curvature γ ν q).2 * (ν q.2).2 +
      ((tangent γ ν q).1 * (deriv ν q.2).1 + (tangent γ ν q).2 * (deriv ν q.2).2) = 0 := by
  obtain ⟨t, s⟩ := q
  have hT := hc.tangent_s t s
  have hn := hc.hasDerivAt_ν s
  have h := ((hasDerivAt_fst' hT).mul (hasDerivAt_fst' hn)).add
    ((hasDerivAt_snd' hT).mul (hasDerivAt_snd' hn))
  have h0 : HasDerivAt
      (fun s => (tangent γ ν (t, s)).1 * (ν s).1 + (tangent γ ν (t, s)).2 * (ν s).2) 0 s := by
    have : (fun s => (tangent γ ν (t, s)).1 * (ν s).1 + (tangent γ ν (t, s)).2 * (ν s).2) =
        fun _ => (0 : ℝ) := funext fun s => hc.tangent_normal (t, s)
    rw [this]; exact hasDerivAt_const _ _
  have := h.unique h0
  linear_combination this

theorem analyticAt_tube (hc : NormalCurve L γ ν) (q : ℝ × ℝ) : AnalyticAt ℝ (tube γ ν) q := by
  have h1 : AnalyticAt ℝ (fun q : ℝ × ℝ => γ q.2) q := (hc.analytic q.2).comp analyticAt_snd
  have h2 : AnalyticAt ℝ (fun q : ℝ × ℝ => ν q.2) q :=
    (hc.normal_analytic q.2).comp analyticAt_snd
  exact h1.add ((analyticAt_fst).smul h2)

theorem analyticAt_tangent (hc : NormalCurve L γ ν) (q : ℝ × ℝ) :
    AnalyticAt ℝ (tangent γ ν) q := by
  have h1 : AnalyticAt ℝ (fun q : ℝ × ℝ => deriv γ q.2) q :=
    (hc.analytic q.2).deriv.comp analyticAt_snd
  have h2 : AnalyticAt ℝ (fun q : ℝ × ℝ => deriv ν q.2) q :=
    (hc.normal_analytic q.2).deriv.comp analyticAt_snd
  exact h1.add ((analyticAt_fst).smul h2)

theorem analyticAt_weight (hc : NormalCurve L γ ν) (q : ℝ × ℝ) :
    AnalyticAt ℝ (weight γ ν) q := by
  have hT := hc.analyticAt_tangent q
  have h1 : AnalyticAt ℝ (fun q => (tangent γ ν q).1) q :=
    ((ContinuousLinearMap.fst ℝ ℝ ℝ).analyticAt _).comp hT
  have h2 : AnalyticAt ℝ (fun q => (tangent γ ν q).2) q :=
    ((ContinuousLinearMap.snd ℝ ℝ ℝ).analyticAt _).comp hT
  exact (h1.pow 2).add (h2.pow 2)

theorem weight_d₁ (hc : NormalCurve L γ ν) (q : ℝ × ℝ) :
    d₁ (weight γ ν) q = 2 * ((tangent γ ν q).1 * (deriv ν q.2).1 +
      (tangent γ ν q).2 * (deriv ν q.2).2) := by
  obtain ⟨t, s⟩ := q
  rw [d₁_eq_deriv (hc.analyticAt_weight _).differentiableAt]
  have hT := tangent_t (γ := γ) (ν := ν) t s
  have h := ((hasDerivAt_fst' hT).pow 2).add ((hasDerivAt_snd' hT).pow 2)
  refine h.deriv.trans ?_
  push_cast; ring

theorem weight_d₂ (hc : NormalCurve L γ ν) (q : ℝ × ℝ) :
    d₂ (weight γ ν) q = 2 * ((tangent γ ν q).1 * (curvature γ ν q).1 +
      (tangent γ ν q).2 * (curvature γ ν q).2) := by
  obtain ⟨t, s⟩ := q
  rw [d₂_eq_deriv (hc.analyticAt_weight _).differentiableAt]
  have hT := hc.tangent_s t s
  have h := ((hasDerivAt_fst' hT).pow 2).add ((hasDerivAt_snd' hT).pow 2)
  refine h.deriv.trans ?_
  push_cast; ring

theorem weight_pos0 (hc : NormalCurve L γ ν) (s : ℝ) : 0 < weight γ ν (0, s) := by
  simpa [weight, tangent] using hc.regular s

theorem deriv_periodic {f : ℝ → ℝ × ℝ} (hf : Function.Periodic f L) (s : ℝ) :
    deriv f (s + L) = deriv f s := by
  rw [← deriv_comp_add_const, show (fun x => f (x + L)) = f from funext hf]

theorem tube_periodic (hc : NormalCurve L γ ν) (t s : ℝ) :
    tube γ ν (t, s + L) = tube γ ν (t, s) := by
  simp only [tube, hc.periodic s, hc.normal_periodic s]

theorem tangent_periodic (hc : NormalCurve L γ ν) (t s : ℝ) :
    tangent γ ν (t, s + L) = tangent γ ν (t, s) := by
  simp only [tangent, deriv_periodic hc.periodic s, deriv_periodic hc.normal_periodic s]

theorem weight_periodic (hc : NormalCurve L γ ν) (t s : ℝ) :
    weight γ ν (t, s + L) = weight γ ν (t, s) := by
  simp only [weight, hc.tangent_periodic]

theorem fderiv_weight_periodic (hc : NormalCurve L γ ν) (t s : ℝ) :
    fderiv ℝ (weight γ ν) (t, s + L) = fderiv ℝ (weight γ ν) (t, s) := by
  have e : (fun x : ℝ × ℝ => weight γ ν (x + (0, L))) = weight γ ν := funext fun x => by
    obtain ⟨a, b⟩ := x
    simp only [Prod.mk_add_mk, add_zero]
    exact hc.weight_periodic a b
  have : ((t, s + L) : ℝ × ℝ) = (t, s) + (0, L) := by simp
  rw [this, ← fderiv_comp_add_right, e]

theorem fderiv_tube (hc : NormalCurve L γ ν) (q v : ℝ × ℝ) :
    fderiv ℝ (tube γ ν) q v = v.1 • ν q.2 + v.2 • tangent γ ν q := by
  have hd := (hc.analyticAt_tube q).differentiableAt
  rw [vec_expand (fderiv ℝ (tube γ ν) q) v, fderiv_apply_e₁ hd (tube_t q.1 q.2),
    fderiv_apply_e₂ hd (hc.tube_s q.1 q.2)]

theorem exists_equiv (hc : NormalCurve L γ ν) (q : ℝ × ℝ) (hq : 0 < weight γ ν q) :
    ∃ i : (ℝ × ℝ) ≃L[ℝ] (ℝ × ℝ), (i : ℝ × ℝ →L[ℝ] ℝ × ℝ) = fderiv ℝ (tube γ ν) q := by
  have hU : (ν q.2).1 ^ 2 + (ν q.2).2 ^ 2 = 1 := hc.unit q.2
  have hO := hc.tangent_normal q
  have hw : (tangent γ ν q).1 ^ 2 + (tangent γ ν q).2 ^ 2 ≠ 0 := hq.ne'
  obtain ⟨W, hWdef⟩ : ∃ W : ℝ, W = ((tangent γ ν q).1 ^ 2 + (tangent γ ν q).2 ^ 2)⁻¹ :=
    ⟨_, rfl⟩
  have hinv : ((tangent γ ν q).1 ^ 2 + (tangent γ ν q).2 ^ 2) * W = 1 := by
    rw [hWdef]; exact mul_inv_cancel₀ hw
  let inv : ℝ × ℝ →L[ℝ] ℝ × ℝ :=
    ((ν q.2).1 • ContinuousLinearMap.fst ℝ ℝ ℝ + (ν q.2).2 • ContinuousLinearMap.snd ℝ ℝ ℝ).prod
      (((tangent γ ν q).1 * W) • ContinuousLinearMap.fst ℝ ℝ ℝ +
        ((tangent γ ν q).2 * W) • ContinuousLinearMap.snd ℝ ℝ ℝ)
  have hinvapp : ∀ y : ℝ × ℝ, inv y = ((ν q.2).1 * y.1 + (ν q.2).2 * y.2,
      (tangent γ ν q).1 * W * y.1 + (tangent γ ν q).2 * W * y.2) := fun y => by
    simp [inv]
  refine ⟨ContinuousLinearEquiv.equivOfInverse (fderiv ℝ (tube γ ν) q) inv ?_ ?_, rfl⟩
  · intro v
    rw [hc.fderiv_tube, hinvapp]
    simp only [Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
    ext
    · linear_combination v.1 * hU + v.2 * hO
    · linear_combination (v.1 * W) * hO + v.2 * hinv
  · intro y
    rw [hc.fderiv_tube, hinvapp]
    obtain ⟨e1, e2⟩ := frame_decomp hU hO y.1 y.2
    ext <;> simp only [Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
    · linear_combination (-W) * e1 + (y.1 - (y.1 * (ν q.2).1 + y.2 * (ν q.2).2) * (ν q.2).1) *
        hinv
    · linear_combination (-W) * e2 + (y.2 - (y.1 * (ν q.2).1 + y.2 * (ν q.2).2) * (ν q.2).2) *
        hinv

theorem hasStrict (hc : NormalCurve L γ ν) (q : ℝ × ℝ) (hq : 0 < weight γ ν q) :
    ∃ i : (ℝ × ℝ) ≃L[ℝ] (ℝ × ℝ), HasStrictFDerivAt (tube γ ν) (i : ℝ × ℝ →L[ℝ] ℝ × ℝ) q := by
  obtain ⟨i, hi⟩ := hc.exists_equiv q hq
  exact ⟨i, hi ▸ (hc.analyticAt_tube q).hasStrictFDerivAt⟩

/-- The first and second derivatives of `φ ∘ X` in normal coordinates. -/
theorem normal_jet (hc : NormalCurve L γ ν) {φ : ℝ × ℝ → ℝ} {q : ℝ × ℝ}
    (hφ : AnalyticAt ℝ φ (tube γ ν q)) :
    d₁ (φ ∘ tube γ ν) q = fderiv ℝ φ (tube γ ν q) (ν q.2) ∧
    d₂ (φ ∘ tube γ ν) q = fderiv ℝ φ (tube γ ν q) (tangent γ ν q) ∧
    d₁ (d₁ (φ ∘ tube γ ν)) q = fderiv ℝ (fderiv ℝ φ) (tube γ ν q) (ν q.2) (ν q.2) ∧
    d₂ (d₂ (φ ∘ tube γ ν)) q =
      fderiv ℝ (fderiv ℝ φ) (tube γ ν q) (tangent γ ν q) (tangent γ ν q) +
        fderiv ℝ φ (tube γ ν q) (curvature γ ν q) := by
  obtain ⟨t, s⟩ := q
  have hX := hc.analyticAt_tube
  have D1 : ∀ t' s', AnalyticAt ℝ φ (tube γ ν (t', s')) →
      d₁ (φ ∘ tube γ ν) (t', s') = fderiv ℝ φ (tube γ ν (t', s')) (ν s') := fun t' s' h => by
    rw [d₁_eq_deriv (h.comp (hX _)).differentiableAt]
    exact (h.differentiableAt.hasFDerivAt.comp_hasDerivAt t' (tube_t t' s')).deriv
  have D2 : ∀ t' s', AnalyticAt ℝ φ (tube γ ν (t', s')) →
      d₂ (φ ∘ tube γ ν) (t', s') = fderiv ℝ φ (tube γ ν (t', s')) (tangent γ ν (t', s')) :=
    fun t' s' h => by
    rw [d₂_eq_deriv (h.comp (hX _)).differentiableAt]
    exact (h.differentiableAt.hasFDerivAt.comp_hasDerivAt s' (hc.tube_s t' s')).deriv
  have hev : ∀ᶠ q' in 𝓝 ((t, s) : ℝ × ℝ), AnalyticAt ℝ φ (tube γ ν q') :=
    (hX _).continuousAt.eventually hφ.eventually_analyticAt
  have hv : AnalyticAt ℝ (φ ∘ tube γ ν) (t, s) := hφ.comp (hX _)
  have hlt : Tendsto (fun t' => ((t', s) : ℝ × ℝ)) (𝓝 t) (𝓝 (t, s)) :=
    (continuous_id.prodMk continuous_const).tendsto t
  have hls : Tendsto (fun s' => ((t, s') : ℝ × ℝ)) (𝓝 s) (𝓝 (t, s)) :=
    (continuous_const.prodMk continuous_id).tendsto s
  refine ⟨D1 t s hφ, D2 t s hφ, ?_, ?_⟩
  · rw [d₁_eq_deriv (analyticAt_d₁ hv).differentiableAt]
    show deriv (fun t' => d₁ (φ ∘ tube γ ν) (t', s)) t = _
    have heq : (fun t' => d₁ (φ ∘ tube γ ν) (t', s)) =ᶠ[𝓝 t]
        fun t' => deriv (fun t'' => φ (tube γ ν (t'', s))) t' := by
      filter_upwards [hlt.eventually hev] with t' ht'
      rw [D1 t' s ht']
      exact ((ht'.differentiableAt.hasFDerivAt.comp_hasDerivAt t' (tube_t t' s)).deriv).symm
    rw [heq.deriv_eq]
    have := hasDerivAt_deriv_comp (c := fun t' => tube γ ν (t', s)) (c' := fun _ => ν s)
      (c'' := 0) hφ (Eventually.of_forall fun t' => tube_t t' s) (hasDerivAt_const _ _)
    refine this.deriv.trans ?_
    simp
  · rw [d₂_eq_deriv (analyticAt_d₂ hv).differentiableAt]
    show deriv (fun s' => d₂ (φ ∘ tube γ ν) (t, s')) s = _
    have heq : (fun s' => d₂ (φ ∘ tube γ ν) (t, s')) =ᶠ[𝓝 s]
        fun s' => deriv (fun s'' => φ (tube γ ν (t, s''))) s' := by
      filter_upwards [hls.eventually hev] with s' hs'
      rw [D2 t s' hs']
      exact ((hs'.differentiableAt.hasFDerivAt.comp_hasDerivAt s' (hc.tube_s t s')).deriv).symm
    rw [heq.deriv_eq]
    have := hasDerivAt_deriv_comp (c := fun s' => tube γ ν (t, s'))
      (c' := fun s' => tangent γ ν (t, s')) (c'' := curvature γ ν (t, s)) hφ
      (Eventually.of_forall fun s' => hc.tube_s t s') (hc.tangent_s t s)
    exact this.deriv

/-- **The equation in normal coordinates** is the Cartesian equation, pointwise. -/
theorem normal_equation (hc : NormalCurve L γ ν) {H : PlaneArgs → ℝ} {φ : ℝ × ℝ → ℝ}
    {q : ℝ × ℝ} (hφ : AnalyticAt ℝ φ (tube γ ν q)) (hw : 0 < weight γ ν q) :
    d₁ (d₁ (φ ∘ tube γ ν)) q = normalRHS γ ν H (jet (φ ∘ tube γ ν) q) ↔
      d₁ (d₁ φ) (tube γ ν q) + d₂ (d₂ φ) (tube γ ν q) =
        H (tube γ ν q, φ (tube γ ν q), (d₁ φ (tube γ ν q), d₂ φ (tube γ ν q))) := by
  obtain ⟨J1, J2, J11, J22⟩ := hc.normal_jet hφ
  have hsym : fderiv ℝ (fderiv ℝ φ) (tube γ ν q) (0, 1) (1, 0) =
      fderiv ℝ (fderiv ℝ φ) (tube γ ν q) (1, 0) (0, 1) :=
    (hφ.contDiffAt (n := ⊤).isSymmSndFDerivAt le_top) _ _
  have h11 : d₁ (d₁ φ) (tube γ ν q) = fderiv ℝ (fderiv ℝ φ) (tube γ ν q) (1, 0) (1, 0) :=
    fderiv_fderiv_apply hφ _ _
  have h22 : d₂ (d₂ φ) (tube γ ν q) = fderiv ℝ (fderiv ℝ φ) (tube γ ν q) (0, 1) (0, 1) :=
    fderiv_fderiv_apply hφ _ _
  have hd1 : d₁ φ (tube γ ν q) = fderiv ℝ φ (tube γ ν q) (1, 0) := rfl
  have hd2 : d₂ φ (tube γ ν q) = fderiv ℝ φ (tube γ ν q) (0, 1) := rfl
  have hU : (ν q.2).1 ^ 2 + (ν q.2).2 ^ 2 = 1 := hc.unit q.2
  have hO := hc.tangent_normal q
  have hR := hc.curvature_normal q
  have hwT : weight γ ν q = (tangent γ ν q).1 ^ 2 + (tangent γ ν q).2 ^ 2 := rfl
  have hw0 : (tangent γ ν q).1 ^ 2 + (tangent γ ν q).2 ^ 2 ≠ 0 := hwT ▸ hw.ne'
  have hinv : ((tangent γ ν q).1 ^ 2 + (tangent γ ν q).2 ^ 2) *
      ((tangent γ ν q).1 ^ 2 + (tangent γ ν q).2 ^ 2)⁻¹ = 1 := mul_inv_cancel₀ hw0
  have hgrad : d₁ (φ ∘ tube γ ν) q • ν q.2 +
      (d₂ (φ ∘ tube γ ν) q / weight γ ν q) • tangent γ ν q =
      (d₁ φ (tube γ ν q), d₂ φ (tube γ ν q)) := by
    rw [J1, J2, hwT, lin_expand (fderiv ℝ φ (tube γ ν q)) (ν q.2),
      lin_expand (fderiv ℝ φ (tube γ ν q)) (tangent γ ν q), hd1, hd2]
    obtain ⟨e1, e2⟩ := frame_decomp hU hO (fderiv ℝ φ (tube γ ν q) (1, 0))
      (fderiv ℝ φ (tube γ ν q) (0, 1))
    ext <;> simp only [Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul,
      div_eq_mul_inv]
    · linear_combination (-((tangent γ ν q).1 ^ 2 + (tangent γ ν q).2 ^ 2)⁻¹) * e1 +
        (fderiv ℝ φ (tube γ ν q) (1, 0) - (fderiv ℝ φ (tube γ ν q) (1, 0) * (ν q.2).1 +
          fderiv ℝ φ (tube γ ν q) (0, 1) * (ν q.2).2) * (ν q.2).1) * hinv
    · linear_combination (-((tangent γ ν q).1 ^ 2 + (tangent γ ν q).2 ^ 2)⁻¹) * e2 +
        (fderiv ℝ φ (tube γ ν q) (0, 1) - (fderiv ℝ φ (tube γ ν q) (1, 0) * (ν q.2).1 +
          fderiv ℝ φ (tube γ ν q) (0, 1) * (ν q.2).2) * (ν q.2).2) * hinv
  have hlap : d₁ (d₁ φ) (tube γ ν q) + d₂ (d₂ φ) (tube γ ν q) =
      d₁ (d₁ (φ ∘ tube γ ν)) q +
        d₁ (weight γ ν) q * d₁ (φ ∘ tube γ ν) q / (2 * weight γ ν q) +
        d₂ (d₂ (φ ∘ tube γ ν)) q / weight γ ν q -
        d₂ (weight γ ν) q * d₂ (φ ∘ tube γ ν) q / (2 * weight γ ν q ^ 2) := by
    rw [h11, h22, J11, J22, J1, J2, hc.weight_d₁, hc.weight_d₂, hwT,
      bilin_expand (fderiv ℝ (fderiv ℝ φ) (tube γ ν q)) (ν q.2) (ν q.2),
      bilin_expand (fderiv ℝ (fderiv ℝ φ) (tube γ ν q)) (tangent γ ν q) (tangent γ ν q),
      lin_expand (fderiv ℝ φ (tube γ ν q)) (ν q.2),
      lin_expand (fderiv ℝ φ (tube γ ν q)) (tangent γ ν q),
      lin_expand (fderiv ℝ φ (tube γ ν q)) (curvature γ ν q), hsym]
    have := laplacian_alg (B11 := fderiv ℝ (fderiv ℝ φ) (tube γ ν q) (1, 0) (1, 0))
      (B12 := fderiv ℝ (fderiv ℝ φ) (tube γ ν q) (1, 0) (0, 1))
      (B22 := fderiv ℝ (fderiv ℝ φ) (tube γ ν q) (0, 1) (0, 1))
      (p1 := fderiv ℝ φ (tube γ ν q) (1, 0)) (p2 := fderiv ℝ φ (tube γ ν q) (0, 1)) hU hO hR hw0
    linear_combination this
  have hrhs : normalRHS γ ν H (jet (φ ∘ tube γ ν) q) =
      H (tube γ ν q, φ (tube γ ν q), (d₁ φ (tube γ ν q), d₂ φ (tube γ ν q))) -
        d₁ (weight γ ν) q * d₁ (φ ∘ tube γ ν) q / (2 * weight γ ν q) -
        d₂ (d₂ (φ ∘ tube γ ν)) q / weight γ ν q +
        d₂ (weight γ ν) q * d₂ (φ ∘ tube γ ν) q / (2 * weight γ ν q ^ 2) := by
    rw [← hgrad]
    rfl
  rw [hrhs]
  constructor <;> intro h <;> linarith

end NormalCurve

/-- Normal coordinates for the second-order Cauchy problem, as used in M186
review/shell.md (lines 22–30) and X317 REVIEW §4. The normal coefficient is one.
The transformed data satisfy CK. A periodic solution descends on a thinner tube.
The last two clauses transfer germ uniqueness to Cartesian coordinates on an arc. -/
theorem normalCoordinates {L : ℝ} {γ ν : ℝ → ℝ × ℝ} {H : PlaneArgs → ℝ} {g h : ℝ → ℝ}
    (data : CurveData L γ ν H g h) :
    Data L (normalRHS γ ν H) g h ∧
    (∀ δ u, Solution (normalRHS γ ν H) g h δ u → PeriodicOnStrip L δ u →
      ∃ ε ∈ Set.Ioc 0 δ, (∀ q ∈ strip ε, 0 < weight γ ν q) ∧
        ∃ ψ, CurveSolution γ ν H g h (tube γ ν '' strip ε) ψ ∧
          Set.EqOn (ψ ∘ tube γ ν) u (strip ε)) ∧
    (∀ s φ, CurveSolutionAt γ ν H g h s φ →
      SolutionAt (normalRHS γ ν H) g h s (φ ∘ tube γ ν)) ∧
    ∀ s, Filter.map (tube γ ν) (𝓝 (0, s)) = 𝓝 (γ s) := sorry

end QS.CK
