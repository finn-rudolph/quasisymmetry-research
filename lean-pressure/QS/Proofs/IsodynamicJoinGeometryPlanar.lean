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

end QS.IsodynamicJoin
