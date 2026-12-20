module

public import Mathlib.Analysis.Calculus.Deriv.Basic
import QS.Proofs.IsodynamicJoinGeometryCubic
import Mathlib.Analysis.ODE.ExistUnique
import Mathlib.Analysis.Calculus.Deriv.Shift
import Mathlib.Analysis.Calculus.Deriv.Prod
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.FieldSimp
import Mathlib.Topology.Order.Compact
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.SpecialFunctions.Pow.Real

/-! J1.6.2–4 in one variable (M280 `proofs/B4.5_J1.md` §1), lane M305.

The meridian curve of the join satisfies `x' = 2q`, `q' = c'(x)`, `z' = -U(x)` with `q² = c(x)`,
`U = K - P x / 2`, `c(r) = r F₀ - A² - r U(r)²`, and stays in `a ≤ x ≤ b`. At a turn (`q = 0`) the
orbit is reflected: uniqueness for the system `(x, q)' = (2q, c'(x))`, Lipschitz on `[a, b] × ℝ`. -/

public section

namespace QS.IsodynamicJoin

open Set

/-- `c'` is Lipschitz on `[a, b]` for `0 < a`: `c'(r) - c'(r') = (r - r')(2KP - (3/4)P²(r + r'))`. -/
theorem cubic_deriv_sub (F₀ A K P r r' : ℝ) :
    deriv (fun r : ℝ => r * F₀ - A ^ 2 - r * (K - P * r / 2) ^ 2) r -
      deriv (fun r : ℝ => r * F₀ - A ^ 2 - r * (K - P * r / 2) ^ 2) r' =
      (r - r') * (2 * K * P - 3 / 4 * P ^ 2 * (r + r')) := by
  rw [deriv_cubic, deriv_cubic]; ring

/-- The reflection at a turn. -/
theorem planar_reflect {F₀ A K P a b : ℝ} (ha : 0 < a) (hab : a ≤ b)
    {xf qf zf : ℝ → ℝ}
    (hx : ∀ t, HasDerivAt xf (2 * qf t) t)
    (hq : ∀ t, HasDerivAt qf
      (deriv (fun r : ℝ => r * F₀ - A ^ 2 - r * (K - P * r / 2) ^ 2) (xf t)) t)
    (hz : ∀ t, HasDerivAt zf (-(K - P * xf t / 2)) t)
    (hxab : ∀ t, a ≤ xf t ∧ xf t ≤ b) {t₁ : ℝ} (h0 : qf t₁ = 0) (s : ℝ) :
    xf (t₁ + s) = xf (t₁ - s) ∧ qf (t₁ + s) = -qf (t₁ - s) ∧
      zf (t₁ + s) + zf (t₁ - s) = 2 * zf t₁ := by
  set c' := deriv (fun r : ℝ => r * F₀ - A ^ 2 - r * (K - P * r / 2) ^ 2) with hc'
  let v : ℝ → ℝ × ℝ → ℝ × ℝ := fun _ p => (2 * p.2, c' p.1)
  let S : ℝ → Set (ℝ × ℝ) := fun _ => {p | a ≤ p.1 ∧ p.1 ≤ b}
  set L : ℝ := 2 + 2 * |K * P| + 3 / 2 * P ^ 2 * b with hL
  have hPb : 0 ≤ P ^ 2 * b := mul_nonneg (sq_nonneg P) (by linarith)
  have hKP := abs_nonneg (K * P)
  have hL2 : 2 ≤ L := by rw [hL]; linarith
  have hL0 : 0 ≤ L := by linarith
  have hlip : ∀ t, LipschitzOnWith (Real.toNNReal L) (v t) (S t) := by
    intro t
    apply LipschitzOnWith.of_dist_le_mul
    intro p hp p' hp'
    rw [Real.coe_toNNReal _ hL0, Prod.dist_eq, Prod.dist_eq, Real.dist_eq, Real.dist_eq,
      Real.dist_eq, Real.dist_eq]
    have hm1 : |p.1 - p'.1| ≤ max |p.1 - p'.1| |p.2 - p'.2| := le_max_left _ _
    have hm2 : |p.2 - p'.2| ≤ max |p.1 - p'.1| |p.2 - p'.2| := le_max_right _ _
    have hn : 0 ≤ |p.1 - p'.1| := abs_nonneg _
    apply max_le
    · show |2 * p.2 - 2 * p'.2| ≤ _
      rw [show 2 * p.2 - 2 * p'.2 = 2 * (p.2 - p'.2) by ring, abs_mul, abs_two]
      nlinarith [abs_nonneg (p.2 - p'.2)]
    · show |c' p.1 - c' p'.1| ≤ _
      rw [hc', cubic_deriv_sub, abs_mul]
      have hb1 : |2 * K * P - 3 / 4 * P ^ 2 * (p.1 + p'.1)| ≤ L := by
        have h1 : |2 * K * P - 3 / 4 * P ^ 2 * (p.1 + p'.1)| ≤
            |2 * K * P| + |3 / 4 * P ^ 2 * (p.1 + p'.1)| := abs_sub _ _
        have h2 : |2 * K * P| = 2 * |K * P| := by rw [mul_assoc, abs_mul, abs_two]
        have h3 : |3 / 4 * P ^ 2 * (p.1 + p'.1)| = 3 / 4 * P ^ 2 * (p.1 + p'.1) := by
          apply abs_of_nonneg
          have := hp.1; have := hp'.1
          have : 0 ≤ p.1 + p'.1 := by linarith
          positivity
        have h4 : 3 / 4 * P ^ 2 * (p.1 + p'.1) ≤ 3 / 2 * P ^ 2 * b := by
          have := hp.2; have := hp'.2
          nlinarith [sq_nonneg P]
        rw [hL]; linarith
      calc |p.1 - p'.1| * |2 * K * P - 3 / 4 * P ^ 2 * (p.1 + p'.1)|
          ≤ |p.1 - p'.1| * L := mul_le_mul_of_nonneg_left hb1 hn
        _ ≤ max |p.1 - p'.1| |p.2 - p'.2| * L := mul_le_mul_of_nonneg_right hm1 hL0
        _ = L * max |p.1 - p'.1| |p.2 - p'.2| := mul_comm _ _
  let f : ℝ → ℝ × ℝ := fun s => (xf (t₁ + s), qf (t₁ + s))
  let g : ℝ → ℝ × ℝ := fun s => (xf (t₁ - s), -qf (t₁ - s))
  have hf : ∀ s, HasDerivAt f (v s (f s)) s ∧ f s ∈ S s := by
    intro s
    refine ⟨?_, hxab _⟩
    exact ((hx (t₁ + s)).comp_const_add t₁ s).prodMk ((hq (t₁ + s)).comp_const_add t₁ s)
  have hg : ∀ s, HasDerivAt g (v s (g s)) s ∧ g s ∈ S s := by
    intro s
    refine ⟨?_, hxab _⟩
    have h1 := (hx (t₁ - s)).comp_const_sub t₁ s
    have h2 := ((hq (t₁ - s)).comp_const_sub t₁ s).neg
    have h3 := h1.prodMk h2
    convert h3 using 1
    show (2 * -qf (t₁ - s), c' (xf (t₁ - s))) = (-(2 * qf (t₁ - s)), -(-c' (xf (t₁ - s))))
    rw [neg_neg, mul_neg]
  have heq : f 0 = g 0 := by
    show (xf (t₁ + 0), qf (t₁ + 0)) = (xf (t₁ - 0), -qf (t₁ - 0))
    rw [add_zero, sub_zero, h0, neg_zero]
  have hfg := ODE_solution_unique_univ hlip hf hg heq
  have hfg' := congrFun hfg s
  have e1 : xf (t₁ + s) = xf (t₁ - s) := congrArg Prod.fst hfg'
  have e2 : qf (t₁ + s) = -qf (t₁ - s) := congrArg Prod.snd hfg'
  refine ⟨e1, e2, ?_⟩
  -- the height
  have hzs : ∀ σ, HasDerivAt (fun σ => zf (t₁ + σ) + zf (t₁ - σ)) 0 σ := by
    intro σ
    have h1 := (hz (t₁ + σ)).comp_const_add t₁ σ
    have h2 := (hz (t₁ - σ)).comp_const_sub t₁ σ
    have h3 := h1.add h2
    have hxσ : xf (t₁ + σ) = xf (t₁ - σ) := congrArg Prod.fst (congrFun hfg σ)
    convert h3 using 1
    rw [hxσ]; ring
  have := is_const_of_deriv_eq_zero (fun σ => (hzs σ).differentiableAt) (fun σ => (hzs σ).deriv) s 0
  simp only [add_zero, sub_zero] at this
  linarith

/-- Two-sided mean value bounds. -/
theorem le_of_deriv_ge {φ φ' : ℝ → ℝ} {k s t : ℝ} (hst : s ≤ t) (hφ : ∀ u, HasDerivAt φ (φ' u) u)
    (hk : ∀ u, s ≤ u → u ≤ t → k ≤ φ' u) : φ s + k * (t - s) ≤ φ t := by
  rcases eq_or_lt_of_le hst with rfl | hlt
  · simp
  have hc : ContinuousOn φ (Icc s t) := fun u _ => (hφ u).continuousAt.continuousWithinAt
  obtain ⟨ξ, hξ, hslope⟩ := exists_hasDerivAt_eq_slope φ φ' hlt hc (fun u _ => hφ u)
  have h1 := hk ξ hξ.1.le hξ.2.le
  rw [hslope, le_div_iff₀ (by linarith)] at h1
  linarith

theorem le_of_deriv_le {φ φ' : ℝ → ℝ} {k s t : ℝ} (hst : s ≤ t) (hφ : ∀ u, HasDerivAt φ (φ' u) u)
    (hk : ∀ u, s ≤ u → u ≤ t → φ' u ≤ k) : φ t ≤ φ s + k * (t - s) := by
  have := le_of_deriv_ge (φ := fun u => -φ u) (φ' := fun u => -φ' u) (k := -k) hst
    (fun u => (hφ u).neg) (fun u h1 h2 => by have := hk u h1 h2; linarith)
  linarith

/-- No orbit keeps `g > 0` forever: either `f` comes close to `β`, where `g' = h(f) < h(β)/2 < 0`
drives `g` negative, or `f` stays in a compact part of `(α, β)`, where `g ≥ √m > 0` drives `f`
past `β`. -/
theorem turn_generic {f g h C : ℝ → ℝ} {α β : ℝ} (hαβ : α < β) (hh : Continuous h)
    (hC : Continuous C) (hCpos : ∀ r, α < r → r < β → 0 < C r) (hCα : C α ≤ 0) (hhb : h β < 0)
    (hf : ∀ t, HasDerivAt f (2 * g t) t) (hg : ∀ t, HasDerivAt g (h (f t)) t)
    (hE : ∀ t, g t ^ 2 = C (f t)) (hfab : ∀ t, α ≤ f t ∧ f t ≤ β) {t₀ : ℝ}
    (hpos : ∀ t, t₀ ≤ t → 0 < g t) : False := by
  have hmono : ∀ s t, t₀ ≤ s → s ≤ t → f s ≤ f t := by
    intro s t hs hst
    have := le_of_deriv_ge (φ' := fun u => 2 * g u) (k := 0) hst hf
      (fun u hu _ => by have := hpos u (by linarith); linarith)
    linarith
  have hev : ∀ᶠ r in nhds β, h r < h β / 2 :=
    hh.continuousAt.eventually_lt continuousAt_const (by linarith)
  obtain ⟨δ, hδ, hball⟩ := Metric.eventually_nhds_iff.1 hev
  by_cases hA : ∃ t₁, t₀ ≤ t₁ ∧ β - δ < f t₁
  · obtain ⟨t₁, ht₁, hft₁⟩ := hA
    have hg' : ∀ u, t₁ ≤ u → h (f u) ≤ h β / 2 := by
      intro u hu
      have h1 := hmono t₁ u ht₁ hu
      have h2 := (hfab u).2
      have : dist (f u) β < δ := by
        rw [Real.dist_eq, abs_lt]; constructor <;> linarith
      exact (hball this).le
    have hT : t₁ ≤ t₁ + (2 * g t₁ / (-h β) + 1) := by
      have := hpos t₁ ht₁
      have : 0 ≤ 2 * g t₁ / (-h β) := div_nonneg (by linarith) (by linarith)
      linarith
    have key := le_of_deriv_le (φ' := fun u => h (f u)) (k := h β / 2) hT hg
      (fun u hu _ => hg' u hu)
    have e : h β / 2 * (t₁ + (2 * g t₁ / (-h β) + 1) - t₁) = -g t₁ + h β / 2 := by
      have : h β ≠ 0 := hhb.ne
      field_simp
      ring
    rw [e] at key
    have := hpos _ (by linarith : t₀ ≤ t₁ + (2 * g t₁ / (-h β) + 1))
    linarith
  · push_neg at hA
    have hα₀ : α < f t₀ := by
      rcases eq_or_lt_of_le (hfab t₀).1 with he | hlt
      · have := hE t₀
        rw [← he] at this
        have := hpos t₀ le_rfl
        nlinarith
      · exact hlt
    have hβ₀ := hA t₀ le_rfl
    obtain ⟨r₀, hr₀, hmin⟩ := isCompact_Icc.exists_isMinOn (nonempty_Icc.2 hβ₀) hC.continuousOn
    have hm : 0 < C r₀ := hCpos r₀ (by linarith [hr₀.1]) (by linarith [hr₀.2])
    have hgm : ∀ t, t₀ ≤ t → Real.sqrt (C r₀) ≤ g t := by
      intro t ht
      have h1 : C r₀ ≤ g t ^ 2 := by
        rw [hE t]; exact hmin ⟨hmono t₀ t le_rfl ht, hA t ht⟩
      have h2 := Real.sqrt_le_sqrt h1
      rwa [Real.sqrt_sq (hpos t ht).le] at h2
    have hsm : 0 < Real.sqrt (C r₀) := Real.sqrt_pos.2 hm
    set T := t₀ + ((β - α) / (2 * Real.sqrt (C r₀)) + 1) with hTdef
    have hT : t₀ ≤ T := by
      have : 0 ≤ (β - α) / (2 * Real.sqrt (C r₀)) := div_nonneg (by linarith) (by positivity)
      linarith
    have key := le_of_deriv_ge (φ' := fun u => 2 * g u) (k := 2 * Real.sqrt (C r₀)) hT hf
      (fun u hu _ => by have := hgm u hu; linarith)
    have e : 2 * Real.sqrt (C r₀) * (T - t₀) = (β - α) + 2 * Real.sqrt (C r₀) := by
      rw [hTdef]; field_simp; ring
    rw [e] at key
    have := (hfab T).2
    linarith

/-- Turns exist after every time. -/
theorem planar_turn_after {c c' : ℝ → ℝ} {a b : ℝ} (hab : a < b) (hcc : Continuous c)
    (hcc' : Continuous c') (hca : c a = 0) (hcb : c b = 0)
    (hpos : ∀ r, a < r → r < b → 0 < c r) (hda : 0 < c' a) (hdb : c' b < 0)
    {xf qf : ℝ → ℝ} (hx : ∀ t, HasDerivAt xf (2 * qf t) t) (hq : ∀ t, HasDerivAt qf (c' (xf t)) t)
    (hE : ∀ t, qf t ^ 2 = c (xf t)) (hxab : ∀ t, a ≤ xf t ∧ xf t ≤ b) (t₀ : ℝ) :
    ∃ t, t₀ ≤ t ∧ qf t = 0 := by
  by_contra hne
  push_neg at hne
  have hqc : Continuous qf := continuous_iff_continuousAt.2 fun t => (hq t).continuousAt
  rcases lt_or_gt_of_ne (hne t₀ le_rfl) with hneg | hpos0
  · have hall : ∀ t, t₀ ≤ t → 0 < -qf t := by
      intro t ht
      by_contra hc
      push_neg at hc
      have hc' : 0 < qf t := lt_of_le_of_ne (by linarith) (hne t ht).symm
      obtain ⟨ξ, hξ, hξ0⟩ := intermediate_value_Icc ht hqc.continuousOn ⟨hneg.le, hc'.le⟩
      exact hne ξ hξ.1 hξ0
    exact turn_generic (f := fun t => -xf t) (g := fun t => -qf t) (h := fun r => -c' (-r))
      (C := fun r => c (-r)) (α := -b) (β := -a) (by linarith) (by fun_prop) (by fun_prop)
      (fun r h1 h2 => hpos (-r) (by linarith) (by linarith)) (by simp [hcb])
      (by simp only [neg_neg]; linarith)
      (fun t => by convert (hx t).neg using 1; ring)
      (fun t => by convert (hq t).neg using 1; simp)
      (fun t => by simp only [neg_neg, neg_sq]; exact hE t)
      (fun t => ⟨by linarith [(hxab t).2], by linarith [(hxab t).1]⟩) hall
  · have hall : ∀ t, t₀ ≤ t → 0 < qf t := by
      intro t ht
      by_contra hc
      push_neg at hc
      have hc' : qf t < 0 := lt_of_le_of_ne hc (hne t ht)
      obtain ⟨ξ, hξ, hξ0⟩ := intermediate_value_Icc' ht hqc.continuousOn ⟨hc'.le, hpos0.le⟩
      exact hne ξ hξ.1 hξ0
    exact turn_generic (h := c') (C := c) hab hcc' hcc hpos hca.le hdb hx hq hE hxab hall

/-- J1.6.2–4, the assembly (open). From turns after every time, the reflection at every turn
and bounded height: take a turn `t₁` and the next turn `t₂` (turns are isolated since
`c' ≠ 0` at `a, b`); `x` is strictly monotone between; the reflections at `t₁, t₂` make `x`
`2T`-periodic and `z(t + 2T) = z(t) + 2(z(t₂) - z(t₁))`, so bounded height forces
`z(t₁) = z(t₂) = z_c`; `z - z_c` has no zero inside the arc (Rolle twice would give two times
with `x = 2K/P`); `h = |z - z_c| ∘ x⁻¹` on the arc. -/
theorem planar_assemble {c c' : ℝ → ℝ} {K P a b : ℝ} (hP : P ≠ 0) (ha : 0 < a) (hab : a < b)
    (hroot : ∀ r, a ≤ r → r ≤ b → (c r = 0 ↔ r = a ∨ r = b)) (hda : c' a ≠ 0) (hdb : c' b ≠ 0)
    {xf qf zf : ℝ → ℝ}
    (hx : ∀ t, HasDerivAt xf (2 * qf t) t) (hq : ∀ t, HasDerivAt qf (c' (xf t)) t)
    (hz : ∀ t, HasDerivAt zf (-(K - P * xf t / 2)) t)
    (hE : ∀ t, qf t ^ 2 = c (xf t)) (hxab : ∀ t, a ≤ xf t ∧ xf t ≤ b)
    (hturn : ∀ t₀, ∃ t, t₀ ≤ t ∧ qf t = 0)
    (hrefl : ∀ t₁, qf t₁ = 0 → ∀ s, xf (t₁ + s) = xf (t₁ - s) ∧ qf (t₁ + s) = -qf (t₁ - s) ∧
      zf (t₁ + s) + zf (t₁ - s) = 2 * zf t₁)
    (hzb : BddAbove (Set.range zf) ∧ BddBelow (Set.range zf)) :
    ∃ (zc : ℝ) (hf : ℝ → ℝ), ContinuousOn hf (Set.Icc a b) ∧ hf a = 0 ∧ hf b = 0 ∧
      (∀ r ∈ Set.Ioo a b, 0 < hf r) ∧
      Set.range (fun t => (xf t, zf t)) =
        {q : ℝ × ℝ | q.1 ∈ Set.Icc a b ∧ (q.2 = zc + hf q.1 ∨ q.2 = zc - hf q.1)} := sorry

/-- J1.6.2–4, one variable (B4.5_J1 §1): an energy-zero orbit of `x'' = 2c'(x)` with bounded
height `z' = -U(x)` traces two graphs over `[a, b]` reflected in `z = z_c`.
`U = K - P x / 2`, `c(r) = r F₀ - A² - r U(r)²`. -/
theorem planar_two_graphs {F₀ A K P x₀ a b : ℝ} (hP : P ≠ 0) (hF₀ : 0 < F₀) (hx₀ : x₀ < 0)
    (ha : 0 < a) (hab : a < b)
    (hroots : ∀ r, r * F₀ - A ^ 2 - r * (K - P * r / 2) ^ 2 = 0 ↔ r = x₀ ∨ r = a ∨ r = b)
    (hsign : ∀ r, 0 < r → (0 ≤ r * F₀ - A ^ 2 - r * (K - P * r / 2) ^ 2 ↔ a ≤ r ∧ r ≤ b))
    (hpos : ∀ r, a < r → r < b → 0 < r * F₀ - A ^ 2 - r * (K - P * r / 2) ^ 2)
    (hsimple : ∀ r, r * F₀ - A ^ 2 - r * (K - P * r / 2) ^ 2 = 0 →
      deriv (fun r : ℝ => r * F₀ - A ^ 2 - r * (K - P * r / 2) ^ 2) r ≠ 0)
    (hda : 0 < deriv (fun r : ℝ => r * F₀ - A ^ 2 - r * (K - P * r / 2) ^ 2) a)
    (hdb : deriv (fun r : ℝ => r * F₀ - A ^ 2 - r * (K - P * r / 2) ^ 2) b < 0)
    {xf qf zf : ℝ → ℝ}
    (hx : ∀ t, HasDerivAt xf (2 * qf t) t)
    (hq : ∀ t, HasDerivAt qf
      (deriv (fun r : ℝ => r * F₀ - A ^ 2 - r * (K - P * r / 2) ^ 2) (xf t)) t)
    (hz : ∀ t, HasDerivAt zf (-(K - P * xf t / 2)) t)
    (hE : ∀ t, qf t ^ 2 = xf t * F₀ - A ^ 2 - xf t * (K - P * xf t / 2) ^ 2)
    (hxp : ∀ t, 0 < xf t) (hzb : BddAbove (Set.range zf) ∧ BddBelow (Set.range zf)) :
    ∃ (zc : ℝ) (hf : ℝ → ℝ), ContinuousOn hf (Set.Icc a b) ∧ hf a = 0 ∧ hf b = 0 ∧
      (∀ r ∈ Set.Ioo a b, 0 < hf r) ∧
      Set.range (fun t => (xf t, zf t)) =
        {q : ℝ × ℝ | q.1 ∈ Set.Icc a b ∧ (q.2 = zc + hf q.1 ∨ q.2 = zc - hf q.1)} := by
  have hxab : ∀ t, a ≤ xf t ∧ xf t ≤ b := fun t =>
    (hsign _ (hxp t)).1 (by rw [← hE t]; positivity)
  have hcc : Continuous (fun r : ℝ => r * F₀ - A ^ 2 - r * (K - P * r / 2) ^ 2) := by fun_prop
  have hcc' : Continuous (deriv (fun r : ℝ => r * F₀ - A ^ 2 - r * (K - P * r / 2) ^ 2)) := by
    have : deriv (fun r : ℝ => r * F₀ - A ^ 2 - r * (K - P * r / 2) ^ 2) =
        fun r => F₀ - (K - P * r / 2) ^ 2 + r * P * (K - P * r / 2) :=
      funext fun r => deriv_cubic F₀ A K P r
    rw [this]; fun_prop
  have hca : a * F₀ - A ^ 2 - a * (K - P * a / 2) ^ 2 = 0 := (hroots a).2 (Or.inr (Or.inl rfl))
  have hcb : b * F₀ - A ^ 2 - b * (K - P * b / 2) ^ 2 = 0 := (hroots b).2 (Or.inr (Or.inr rfl))
  have hturn := planar_turn_after (c := fun r : ℝ => r * F₀ - A ^ 2 - r * (K - P * r / 2) ^ 2)
    hab hcc hcc' hca hcb hpos hda hdb hx hq hE hxab
  have hrefl : ∀ t₁, qf t₁ = 0 → ∀ s, xf (t₁ + s) = xf (t₁ - s) ∧ qf (t₁ + s) = -qf (t₁ - s) ∧
      zf (t₁ + s) + zf (t₁ - s) = 2 * zf t₁ := fun t₁ h0 s =>
    planar_reflect ha hab.le hx hq hz hxab h0 s
  have hroot : ∀ r, a ≤ r → r ≤ b →
      (r * F₀ - A ^ 2 - r * (K - P * r / 2) ^ 2 = 0 ↔ r = a ∨ r = b) := by
    intro r h1 h2
    rw [hroots r]
    constructor
    · rintro (h | h | h)
      · exfalso; linarith
      · exact Or.inl h
      · exact Or.inr h
    · rintro (h | h)
      · exact Or.inr (Or.inl h)
      · exact Or.inr (Or.inr h)
  exact planar_assemble (c := fun r : ℝ => r * F₀ - A ^ 2 - r * (K - P * r / 2) ^ 2) hP ha hab
    hroot hda.ne' hdb.ne hx hq hz hE hxab hturn hrefl hzb

end QS.IsodynamicJoin
