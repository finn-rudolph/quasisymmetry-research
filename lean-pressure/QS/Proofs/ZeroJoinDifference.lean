module

public import Mathlib.Algebra.Group.ForwardDiff
public import Mathlib.Analysis.Calculus.IteratedDeriv.Defs
public import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Calculus.IteratedDeriv.Lemmas
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Topology.Order.Basic

/-! Lane M250, companion 34 (`statements/ZeroPairingJoin.md`). The node lemma of the high-mode
estimate, X155/continuation §4 and REVIEW §5: "The `j`-th forward difference of `Re p_n` is the
integral of its `j`-th directional derivative over a `j`-cube of side `d_*`. Thus at one of the
`j + 1` points, `|p_n| ≥ c₁ d_*^{J₀}`."

Along a segment in the chosen direction, with `g` the restriction of `Re p_n`: if the `j`-th
derivative is at least `c` on `[x, x + j d]`, then the `j`-th forward difference with step `d`
is at least `c d^j`, and one of the nodes `x + k d`, `k ≤ j`, has `2^j |g| ≥ c d^j`. This is
general (no hypothesis of the problem). It is used inside the open `zeroJoin_high_modes`. -/

public section

namespace QS

open Set Finset

/-- A lower bound on the `j`-th derivative bounds the `j`-th forward difference from below. -/
theorem le_fwdDiff_iterate {d : ℝ} (hd : 0 ≤ d) :
    ∀ (j : ℕ) (g : ℝ → ℝ) (c x : ℝ), ContDiff ℝ j g →
      (∀ y ∈ Icc x (x + j * d), c ≤ iteratedDeriv j g y) →
      c * d ^ j ≤ (fwdDiff d)^[j] g x := by
  intro j
  induction j with
  | zero =>
    intro g c x _ h
    simpa using h x (by simp)
  | succ j ih =>
    intro g c x hg h
    rw [Function.iterate_succ_apply]
    have hgj : ContDiff ℝ j g := hg.of_le (by exact_mod_cast Nat.le_succ j)
    have hsh : ContDiff ℝ j fun z => g (z + d) := hgj.comp (contDiff_id.add contDiff_const)
    have hdiff : fwdDiff d g = (fun z => g (z + d)) - g := rfl
    have hg' : ContDiff ℝ j (fwdDiff d g) := by rw [hdiff]; exact hsh.sub hgj
    have hGd : Differentiable ℝ (iteratedDeriv j g) := hg.differentiable_iteratedDeriv' j
    have key := ih (fwdDiff d g) (c * d) x hg' fun y hy => ?_
    · calc c * d ^ (j + 1) = c * d * d ^ j := by ring
        _ ≤ _ := key
    · have e1 : iteratedDeriv j (fwdDiff d g) y =
          iteratedDeriv j g (y + d) - iteratedDeriv j g y := by
        rw [hdiff, iteratedDeriv_sub hsh.contDiffAt hgj.contDiffAt, iteratedDeriv_comp_add_const]
      rw [e1]
      have hmvt := Convex.mul_sub_le_image_sub_of_le_deriv (convex_Icc y (y + d))
        hGd.continuous.continuousOn hGd.differentiableOn (C := c) (fun z hz => ?_) y
        ⟨le_rfl, by linarith⟩ (y + d) ⟨by linarith, le_rfl⟩ (by linarith)
      · rwa [add_sub_cancel_left] at hmvt
      · rw [interior_Icc] at hz
        rw [← iteratedDeriv_succ]
        refine h z ⟨by linarith [hy.1, hz.1], ?_⟩
        have := hy.2
        push_cast
        nlinarith [hz.2]

/-- **Node lemma.** If the `j`-th derivative is at least `c` on `[x, x + j d]`, some node
`x + k d` with `k ≤ j` has `c d^j ≤ 2^j |g(x + k d)|`. -/
theorem exists_node_le_abs {g : ℝ → ℝ} {j : ℕ} (hg : ContDiff ℝ j g) {x d c : ℝ} (hd : 0 ≤ d)
    (hder : ∀ y ∈ Icc x (x + j * d), c ≤ iteratedDeriv j g y) :
    ∃ k ≤ j, c * d ^ j ≤ 2 ^ j * |g (x + k * d)| := by
  obtain ⟨k, hk, hmax⟩ := (range (j + 1)).exists_max_image (fun i : ℕ => |g (x + i * d)|)
    ⟨0, by simp⟩
  refine ⟨k, Nat.lt_succ_iff.1 (mem_range.1 hk), ?_⟩
  have h1 := le_fwdDiff_iterate hd j g c x hg hder
  rw [fwdDiff_iter_eq_sum_shift] at h1
  have h2 : ∑ i ∈ range (j + 1), ((-1 : ℤ) ^ (j - i) * (j.choose i : ℤ)) • g (x + i • d) ≤
      ∑ i ∈ range (j + 1), (j.choose i : ℝ) * |g (x + k * d)| := by
    refine sum_le_sum fun i hi => ?_
    rw [zsmul_eq_mul, nsmul_eq_mul]
    calc (((-1 : ℤ) ^ (j - i) * (j.choose i : ℤ) : ℤ) : ℝ) * g (x + i * d)
        ≤ |(((-1 : ℤ) ^ (j - i) * (j.choose i : ℤ) : ℤ) : ℝ) * g (x + i * d)| := le_abs_self _
      _ = (j.choose i : ℝ) * |g (x + i * d)| := by
        push_cast
        rw [abs_mul, abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul, Nat.abs_cast]
      _ ≤ (j.choose i : ℝ) * |g (x + k * d)| :=
        mul_le_mul_of_nonneg_left (hmax i hi) (Nat.cast_nonneg _)
  have h3 : ∑ i ∈ range (j + 1), (j.choose i : ℝ) * |g (x + k * d)| =
      2 ^ j * |g (x + k * d)| := by
    rw [← sum_mul]
    congr 1
    exact_mod_cast Nat.sum_range_choose j
  linarith

/-- **Node transfer, X155/continuation (11).** Along a segment `t ↦ x₀ + t ξ`, let `p` be the
normalized angular polynomial `p_n = (in)^{-21} 𝒟(in)` and `m` a mode with `p m = e` at the
nodes `k d`, `k ≤ j`. If `(Re p)^{(j)} ≥ c > 0` on `[0, j d]`, `|e| ≤ E` at the nodes and
`|m(t) - m(0)| ≤ L t`, then `|m(0)| ≤ 2^j E / (c d^j) + L j d`. With `d = F^δ`,
`E ≍ |n|^{-2} F^{2-τ}` and `L ≍ |n|^{-2} F^{1-τ}` this is (11). (For `(Re p)^{(j)} ≤ -c`
apply it to `-p`, `-e`.) -/
theorem norm_le_of_node {p m e : ℝ → ℂ} {j : ℕ} {d c E L : ℝ} (hd : 0 < d) (hc : 0 < c)
    (hL : 0 ≤ L) (hg : ContDiff ℝ j fun t => (p t).re)
    (hder : ∀ t ∈ Icc 0 (0 + j * d), c ≤ iteratedDeriv j (fun t => (p t).re) t)
    (hpm : ∀ k ≤ j, p (k * d) * m (k * d) = e (k * d)) (hE : ∀ k ≤ j, ‖e (k * d)‖ ≤ E)
    (hLip : ∀ k ≤ j, ‖m (k * d) - m 0‖ ≤ L * (k * d)) :
    ‖m 0‖ ≤ 2 ^ j * E / (c * d ^ j) + L * (j * d) := by
  obtain ⟨k, hk, hnode⟩ := exists_node_le_abs hg hd.le hder
  rw [zero_add] at hnode
  have hcd : 0 < c * d ^ j := mul_pos hc (pow_pos hd j)
  have hre : |(p (k * d)).re| ≤ ‖p (k * d)‖ := Complex.abs_re_le_norm _
  have hp : c * d ^ j ≤ 2 ^ j * ‖p (k * d)‖ :=
    hnode.trans (mul_le_mul_of_nonneg_left hre (by positivity))
  have hpos : 0 < ‖p (k * d)‖ := by
    by_contra h0
    push Not at h0
    have : ‖p (k * d)‖ = 0 := le_antisymm h0 (norm_nonneg _)
    rw [this, mul_zero] at hp
    linarith
  have hm : ‖m (k * d)‖ ≤ 2 ^ j * E / (c * d ^ j) := by
    have h1 : ‖p (k * d)‖ * ‖m (k * d)‖ ≤ E := by rw [← norm_mul, hpm k hk]; exact hE k hk
    rw [le_div_iff₀ hcd]
    have hm0 := norm_nonneg (m (k * d))
    calc ‖m (k * d)‖ * (c * d ^ j) ≤ ‖m (k * d)‖ * (2 ^ j * ‖p (k * d)‖) :=
          mul_le_mul_of_nonneg_left hp hm0
      _ = 2 ^ j * (‖p (k * d)‖ * ‖m (k * d)‖) := by ring
      _ ≤ 2 ^ j * E := mul_le_mul_of_nonneg_left h1 (by positivity)
  have hkd : L * (k * d) ≤ L * (j * d) :=
    mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right (by exact_mod_cast hk) hd.le) hL
  calc ‖m 0‖ ≤ ‖m (k * d)‖ + ‖m (k * d) - m 0‖ := by
        have := norm_sub_norm_le (m 0) (m (k * d))
        rw [norm_sub_rev] at this
        linarith [norm_sub_rev (m (k * d)) (m 0)]
    _ ≤ 2 ^ j * E / (c * d ^ j) + L * (j * d) := add_le_add hm ((hLip k hk).trans hkd)

end QS
