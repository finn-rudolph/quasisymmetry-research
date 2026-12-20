module

public import QS.Lib.CauchyKovalevskayaDefs
import QS.Lib.CauchyKovalevskayaUnique
import Mathlib.Analysis.Analytic.Constructions
import Mathlib.Analysis.Analytic.Linear
import Mathlib.Analysis.Calculus.FDeriv.Analytic
import Mathlib.Analysis.Calculus.FDeriv.Prod
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Normed.Module.Convex
import Mathlib.Analysis.Convex.PathConnected

/-! The local existence theorem behind `QS.CauchyKovalevskaya`: an analytic solution on a box
about one initial point. It is reduced here to first-order Cauchy–Kovalevskaya for the three
unknowns (u, uₛ, uₜ) (`CK.firstOrderLocal`, open). Germ uniqueness is proved in
`QS/Lib/CauchyKovalevskayaUnique.lean`; the periodic theorem is assembled in
`QS/Lib/CauchyKovalevskayaGlue.lean`. -/

public section

namespace QS

open Filter Topology Set

namespace CK

/-- First-order Cauchy–Kovalevskaya in normal form for three real unknowns about one initial
point: Vₜ = G(t, s, V, Vₛ), V(0, s) = V₀(s), with V₀ analytic at s₀ and G analytic at the initial
point ((0,s₀), V₀(s₀), V₀'(s₀)). Source: Dubrovin–Bertola, Istituzioni di Fisica Matematica,
Modulo A (2019), §7, Theorem 7.3; the majorant proof is in `swarm/M312/proof.md` §4. -/
theorem firstOrderLocal {G : (ℝ × ℝ) × (ℝ × ℝ × ℝ) × (ℝ × ℝ × ℝ) → ℝ × ℝ × ℝ}
    {V₀ : ℝ → ℝ × ℝ × ℝ} {s₀ : ℝ} (hV : AnalyticAt ℝ V₀ s₀)
    (hG : AnalyticAt ℝ G (((0 : ℝ), s₀), V₀ s₀, deriv V₀ s₀)) :
    ∃ ε > 0, ∃ η > 0, ∃ V : ℝ × ℝ → ℝ × ℝ × ℝ,
      AnalyticOnNhd ℝ V (Ioo (-ε) ε ×ˢ Ioo (s₀ - η) (s₀ + η)) ∧
      (∀ q ∈ Ioo (-ε) ε ×ˢ Ioo (s₀ - η) (s₀ + η),
        fderiv ℝ V q (1, 0) = G (q, V q, fderiv ℝ V q (0, 1))) ∧
      ∀ r ∈ Ioo (s₀ - η) (s₀ + η), V (0, r) = V₀ r := sorry

/-- Local Cauchy–Kovalevskaya for uₜₜ = F(t,s,u,uₜ,uₛ,uₜₛ,uₛₛ) about one initial point.
Only analyticity at the point is assumed: of g and h at s₀, and of F at the initial jet.
Proof: `firstOrderLocal` for V = (u, p, w) with Vₜ = (w, wₛ, F(t,s,u,w,p,wₛ,pₛ)) and data
(g, g', h); then p = uₛ, since (p − uₛ)ₜ = wₛ − (uₜ)ₛ = 0 and p − uₛ = 0 at t = 0. -/
theorem localExistence {F : Args → ℝ} {g h : ℝ → ℝ} {s₀ : ℝ}
    (hg : AnalyticAt ℝ g s₀) (hh : AnalyticAt ℝ h s₀) (hF : AnalyticAt ℝ F (initialJet g h s₀)) :
    ∃ ε > 0, ∃ η > 0, ∃ v : ℝ × ℝ → ℝ,
      AnalyticOnNhd ℝ v (Ioo (-ε) ε ×ˢ Ioo (s₀ - η) (s₀ + η)) ∧
      (∀ q ∈ Ioo (-ε) ε ×ˢ Ioo (s₀ - η) (s₀ + η), d₁ (d₁ v) q = F (jet v q)) ∧
      ∀ r ∈ Ioo (s₀ - η) (s₀ + η), v (0, r) = g r ∧ d₁ v (0, r) = h r := by
  -- the first-order system
  set V₀ : ℝ → ℝ × ℝ × ℝ := fun r => (g r, deriv g r, h r) with hV₀
  set L : (ℝ × ℝ) × (ℝ × ℝ × ℝ) × (ℝ × ℝ × ℝ) → Args := fun x =>
    (x.1, x.2.1.1, (x.2.1.2.2, x.2.1.2.1), (x.2.2.2.2, x.2.2.2.1)) with hL
  set G : (ℝ × ℝ) × (ℝ × ℝ × ℝ) × (ℝ × ℝ × ℝ) → ℝ × ℝ × ℝ := fun x =>
    (x.2.1.2.2, x.2.2.2.2, F (L x)) with hG
  have hdV : HasDerivAt V₀ (deriv g s₀, deriv (deriv g) s₀, deriv h s₀) s₀ :=
    hg.differentiableAt.hasDerivAt.prodMk
      (hg.deriv.differentiableAt.hasDerivAt.prodMk hh.differentiableAt.hasDerivAt)
  have hVa : AnalyticAt ℝ V₀ s₀ := hg.prod (hg.deriv.prod hh)
  have hGa : AnalyticAt ℝ G (((0 : ℝ), s₀), V₀ s₀, deriv V₀ s₀) := by
    rw [hdV.deriv]
    set x₀ : (ℝ × ℝ) × (ℝ × ℝ × ℝ) × (ℝ × ℝ × ℝ) :=
      (((0 : ℝ), s₀), V₀ s₀, (deriv g s₀, deriv (deriv g) s₀, deriv h s₀))
    have pS : AnalyticAt ℝ (fun x : (ℝ × ℝ) × (ℝ × ℝ × ℝ) × (ℝ × ℝ × ℝ) => x.2) x₀ := analyticAt_snd
    have p1 : AnalyticAt ℝ (fun x : (ℝ × ℝ) × (ℝ × ℝ × ℝ) × (ℝ × ℝ × ℝ) => x.1) x₀ := analyticAt_fst
    have p21 := AnalyticAt.comp (g := fun y : (ℝ × ℝ × ℝ) × (ℝ × ℝ × ℝ) => y.1) analyticAt_fst pS
    have p22 := AnalyticAt.comp (g := fun y : (ℝ × ℝ × ℝ) × (ℝ × ℝ × ℝ) => y.2) analyticAt_snd pS
    have p211 := AnalyticAt.comp (g := fun y : ℝ × ℝ × ℝ => y.1) analyticAt_fst p21
    have p212 := AnalyticAt.comp (g := fun y : ℝ × ℝ × ℝ => y.2) analyticAt_snd p21
    have p2121 := AnalyticAt.comp (g := fun y : ℝ × ℝ => y.1) analyticAt_fst p212
    have p2122 := AnalyticAt.comp (g := fun y : ℝ × ℝ => y.2) analyticAt_snd p212
    have p222 := AnalyticAt.comp (g := fun y : ℝ × ℝ × ℝ => y.2) analyticAt_snd p22
    have p2221 := AnalyticAt.comp (g := fun y : ℝ × ℝ => y.1) analyticAt_fst p222
    have p2222 := AnalyticAt.comp (g := fun y : ℝ × ℝ => y.2) analyticAt_snd p222
    have hLa : AnalyticAt ℝ L x₀ :=
      p1.prod (p211.prod ((p2122.prod p2121).prod (p2222.prod p2221)))
    have hFL : AnalyticAt ℝ F (L x₀) := hF
    exact p2122.prod (p2222.prod (hFL.comp hLa))
  obtain ⟨ε, hε, η, hη, V, hVan, hVe, hVd⟩ := firstOrderLocal hVa hGa
  set B := Ioo (-ε) ε ×ˢ Ioo (s₀ - η) (s₀ + η) with hB
  have hBo : IsOpen B := isOpen_Ioo.prod isOpen_Ioo
  set u : ℝ × ℝ → ℝ := fun q => (V q).1 with hu
  set p : ℝ × ℝ → ℝ := fun q => (V q).2.1 with hp
  set w : ℝ × ℝ → ℝ := fun q => (V q).2.2 with hw
  have au : AnalyticOnNhd ℝ u B := fun q hq => analyticAt_fst.comp (hVan q hq)
  have ap : AnalyticOnNhd ℝ p B := fun q hq =>
    analyticAt_fst.comp (analyticAt_snd.comp (hVan q hq))
  have aw : AnalyticOnNhd ℝ w B := fun q hq =>
    analyticAt_snd.comp (analyticAt_snd.comp (hVan q hq))
  -- componentwise derivatives
  have du : ∀ q ∈ B, ∀ e : ℝ × ℝ, fderiv ℝ u q e = (fderiv ℝ V q e).1 := fun q hq e => by
    rw [(hVan q hq).differentiableAt.hasFDerivAt.fst.fderiv]; rfl
  have dp : ∀ q ∈ B, ∀ e : ℝ × ℝ, fderiv ℝ p q e = (fderiv ℝ V q e).2.1 := fun q hq e => by
    rw [(hVan q hq).differentiableAt.hasFDerivAt.snd.fst.fderiv]; rfl
  have dw : ∀ q ∈ B, ∀ e : ℝ × ℝ, fderiv ℝ w q e = (fderiv ℝ V q e).2.2 := fun q hq e => by
    rw [(hVan q hq).differentiableAt.hasFDerivAt.snd.snd.fderiv]; rfl
  have eu : ∀ q ∈ B, d₁ u q = w q := fun q hq => by
    simp only [d₁]; rw [du q hq, hVe q hq]
  have ep : ∀ q ∈ B, d₁ p q = d₂ w q := fun q hq => by
    simp only [d₁, d₂]; rw [dp q hq, dw q hq, hVe q hq]
  have ew : ∀ q ∈ B, d₁ w q = F (q, u q, (w q, p q), (d₂ w q, d₂ p q)) := fun q hq => by
    simp only [d₁, d₂]; rw [dw q hq, dp q hq, dw q hq, hVe q hq]
  have evu : ∀ q ∈ B, d₁ u =ᶠ[𝓝 q] w := fun q hq => by
    filter_upwards [hBo.mem_nhds hq] with y hy using eu y hy
  have memB : ∀ {t r : ℝ}, t ∈ Ioo (-ε) ε → r ∈ Ioo (s₀ - η) (s₀ + η) → (t, r) ∈ B :=
    fun ht hr => ⟨ht, hr⟩
  have m0 : (0 : ℝ) ∈ Ioo (-ε) ε := ⟨by linarith, hε⟩
  -- the initial tangential derivative
  have du0 : ∀ r ∈ Ioo (s₀ - η) (s₀ + η), d₂ u (0, r) = deriv g r := fun r hr => by
    rw [← (hasDerivAt_col (au _ (memB m0 hr)).differentiableAt).deriv]
    apply Filter.EventuallyEq.deriv_eq
    filter_upwards [isOpen_Ioo.mem_nhds hr] with r' hr'
    show (V (0, r')).1 = g r'
    rw [hVd r' hr']
  -- consistency: p = uₛ on the box
  have cons : ∀ q ∈ B, p q = d₂ u q := by
    rintro ⟨t, r⟩ ⟨ht, hr⟩
    have hd : ∀ τ ∈ Ioo (-ε) ε, HasDerivAt (fun τ => p (τ, r) - d₂ u (τ, r)) 0 τ := by
      intro τ hτ
      have hq := memB hτ hr
      have h1 := hasDerivAt_row (ap _ hq).differentiableAt
      have h2 := hasDerivAt_row (analyticAt_d₂ (au _ hq)).differentiableAt
      have e2 : d₁ (d₂ u) (τ, r) = d₂ w (τ, r) := by
        rw [← d₂_d₁ (au _ hq), (d₂_eventuallyEq (evu _ hq)).eq_of_nhds]
      have := h1.sub h2
      rwa [ep _ hq, e2, sub_self] at this
    have hconst := isOpen_Ioo.is_const_of_deriv_eq_zero isPreconnected_Ioo
      (fun τ hτ => (hd τ hτ).differentiableAt.differentiableWithinAt)
      (fun τ hτ => (hd τ hτ).deriv) ht m0
    have h0 : p (0, r) - d₂ u (0, r) = 0 := by
      rw [du0 r hr]
      show (V (0, r)).2.1 - deriv g r = 0
      rw [hVd r hr, sub_self]
    have := hconst.trans h0
    exact sub_eq_zero.1 this
  have evp : ∀ q ∈ B, d₂ u =ᶠ[𝓝 q] p := fun q hq => by
    filter_upwards [hBo.mem_nhds hq] with y hy using (cons y hy).symm
  refine ⟨ε, hε, η, hη, u, au, fun q hq => ?_, fun r hr => ⟨?_, ?_⟩⟩
  · have hj : jet u q = (q, u q, (w q, p q), (d₂ w q, d₂ p q)) := by
      simp only [jet]
      rw [(evu q hq).eq_of_nhds, (evp q hq).eq_of_nhds, (d₂_eventuallyEq (evu q hq)).eq_of_nhds,
        (d₂_eventuallyEq (evp q hq)).eq_of_nhds]
    rw [(d₁_eventuallyEq (evu q hq)).eq_of_nhds, ew q hq, hj]
  · show (V (0, r)).1 = g r
    rw [hVd r hr]
  · rw [eu _ (memB m0 hr)]
    show (V (0, r)).2.2 = h r
    rw [hVd r hr]

end CK

end QS
