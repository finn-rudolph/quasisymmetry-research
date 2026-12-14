module

public import QS.Defs.Space
public import Mathlib.Analysis.Calculus.ContDiff.Defs
public import Mathlib.Analysis.Calculus.FDeriv.Basic
public import Mathlib.GroupTheory.Perm.Sign
public import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Algebra.BigOperators.NatAntidiagonal
import Mathlib.Algebra.Order.Interval.Finset.SuccPred
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Analysis.Calculus.FDeriv.Const
import Mathlib.Tactic.LinearCombination

/-! Lane M210. Formal Lie series of matrix fields (general, not about this project).

A sequence of matrix fields `Xₖ` on an open set `U ⊆ ℝ³` is a *Lie series* along a vector field
`B` if `X₀ = I` and `(k+1) Xₖ₊₁ = L Xₖ + Xₖ X₁` on `U`, with `L f = Df · B`. Formally
`P(t) = Σ tᵏ Xₖ` solves `∂ₜP = L P + P X₁`, as `DΦₜ` does for the flow `Φ` of `B` when
`X₁ = DB`.

* `formal_det` (open): if `tr X₁ = 0` then `det P(t) = 1` to all orders, in the solved form
  `tr Xₙ = −Σ σ₂(Xᵢ, Xₙ₋ᵢ) − Σ mixed(Xᵢ, Xⱼ, Xₙ₋ᵢ₋ⱼ)` (`n ≥ 1`). Proof: `d(t) = det P(t)` satisfies
  `∂ₜd = L d + tr(X₁) d`, coefficientwise `(n+1) dₙ₊₁ = L dₙ`, and `d₀ = 1`.
* `formal_skew` (open): if `Ω = X₁ − X₁ᵀ` satisfies `L Ω + Ω X₁ + X₁ᵀ Ω = 0` then
  `PᵀP' − P'ᵀP = Ω` to all orders, in the solved form `n (Xₙ − Xₙᵀ) = −Σ (n−i)(XᵢᵀXₙ₋ᵢ − Xₙ₋ᵢᵀXᵢ)`
  (`n ≥ 2`). Proof: `V = PᵀP' − P'ᵀP` satisfies `∂ₜV = L V + V X₁ + X₁ᵀ V` (from `∂ₜ²P = L P' + P' X₁`).

Both are checked exactly for `n ≤ 4` with an arbitrary polynomial `B` and `X₁`
(`swarm/M210/check_formal.py`). -/

public section

namespace QS.MagneticTime

open Finset
open scoped ContDiff

/-- The polarized second invariant `σ₂(X, Y) = (tr X · tr Y − tr(XY)) / 2`. -/
@[expose] noncomputable def sigma2 (X Y : Fin 3 → Fin 3 → ℝ) : ℝ :=
  ((∑ a, ∑ b, X a a * Y b b) - ∑ a, ∑ c, X a c * Y c a) / 2

/-- The mixed determinant with row 0 from `X`, row 1 from `Y`, row 2 from `Z`. Summed over all
ordered triples of indices adding to `n` it is the `tⁿ` coefficient of `det (Σ tᵏ Xₖ)`. -/
@[expose] def mixedDet (X Y Z : Fin 3 → Fin 3 → ℝ) : ℝ :=
  ∑ σ : Equiv.Perm (Fin 3), ((Equiv.Perm.sign σ : ℤ) : ℝ) * (X 0 (σ 0) * Y 1 (σ 1) * Z 2 (σ 2))

/-- `Xₖ` is the formal Lie series of `X₁` along `B` on the open set `U`:
`X₀ = I`, `(k+1) Xₖ₊₁ = L Xₖ + Xₖ X₁` with `L f (y) = Df(y) (B y)`. -/
structure IsLieSeries (U : Set E3) (B : E3 → E3) (X : ℕ → E3 → Fin 3 → Fin 3 → ℝ) : Prop where
  isOpen : IsOpen U
  smooth : ∀ k a b, ContDiffOn ℝ ∞ (fun y => X k y a b) U
  zero : ∀ y ∈ U, ∀ a b, X 0 y a b = if a = b then 1 else 0
  succ : ∀ k, ∀ y ∈ U, ∀ a b, ((k + 1 : ℕ) : ℝ) * X (k + 1) y a b =
    fderiv ℝ (fun z => X k z a b) y (B y) + ∑ c, X k y a c * X 1 y c b

/-- **Formal Liouville theorem** (open): `tr X₁ = 0` gives `det (Σ tᵏ Xₖ) = 1` to all orders. -/
theorem formal_det {U : Set E3} {B : E3 → E3} {X : ℕ → E3 → Fin 3 → Fin 3 → ℝ}
    (hX : IsLieSeries U B X) (htr : ∀ y ∈ U, ∑ a, X 1 y a a = 0) {n : ℕ} (hn : 1 ≤ n)
    {y : E3} (hy : y ∈ U) :
    ∑ a, X n y a a =
      -(∑ i ∈ Ioo 0 n, sigma2 (X i y) (X (n - i) y)) -
        ∑ i ∈ Ioo 0 n, ∑ j ∈ Ioo 0 (n - i), mixedDet (X i y) (X j y) (X (n - i - j) y) := sorry

/-! ### The vorticity invariant -/

/-- `(XᵀY)_{ab} = Σ_c X_{ca} Y_{cb}`. -/
private def gram (X Y : Fin 3 → Fin 3 → ℝ) (a b : Fin 3) : ℝ := ∑ c, X c a * Y c b

/-- The `tᵐ` coefficient of `PᵀP' − P'ᵀP` for `P = Σ tᵏ xₖ`, written as
`Σ_{i+k=m+1} (k − i) xᵢᵀ xₖ`. -/
private def skewCoeff (x : ℕ → Fin 3 → Fin 3 → ℝ) (m : ℕ) (a b : Fin 3) : ℝ :=
  ∑ p ∈ antidiagonal (m + 1), ((p.2 : ℝ) - p.1) * gram (x p.1) (x p.2) a b

/-- Reindexing: `(m+1) Vₘ₊₁ = Σ_{i+k=m+1} (k−i) ((i+1) xᵢ₊₁ᵀxₖ + (k+1) xᵢᵀxₖ₊₁)`, from
`(m+1)(v−u) = u(v−u+1) + v(v−u−1)` on `u + v = m + 2`. -/
private theorem skewCoeff_reindex (x : ℕ → Fin 3 → Fin 3 → ℝ) (m : ℕ) (a b : Fin 3) :
    ((m + 1 : ℕ) : ℝ) * skewCoeff x (m + 1) a b =
      ∑ p ∈ antidiagonal (m + 1), ((p.2 : ℝ) - p.1) *
        (((p.1 + 1 : ℕ) : ℝ) * gram (x (p.1 + 1)) (x p.2) a b +
          ((p.2 + 1 : ℕ) : ℝ) * gram (x p.1) (x (p.2 + 1)) a b) := by
  have h0 : ((m + 1 : ℕ) : ℝ) * skewCoeff x (m + 1) a b =
      ∑ p ∈ antidiagonal (m + 1 + 1),
        ((p.1 : ℝ) * ((p.2 : ℝ) - p.1 + 1) * gram (x p.1) (x p.2) a b +
          (p.2 : ℝ) * ((p.2 : ℝ) - p.1 - 1) * gram (x p.1) (x p.2) a b) := by
    rw [skewCoeff, Finset.mul_sum]
    refine Finset.sum_congr rfl fun p hp => ?_
    have h := mem_antidiagonal.mp hp
    have hs : ((p.1 + p.2 : ℕ) : ℝ) = ((m + 1 + 1 : ℕ) : ℝ) := by rw [h]
    push_cast at hs ⊢
    linear_combination ((p.1 : ℝ) - p.2) * gram (x p.1) (x p.2) a b * hs
  have hA : ∑ p ∈ antidiagonal (m + 1 + 1),
      (p.1 : ℝ) * ((p.2 : ℝ) - p.1 + 1) * gram (x p.1) (x p.2) a b =
      ∑ p ∈ antidiagonal (m + 1),
        ((p.2 : ℝ) - p.1) * (((p.1 + 1 : ℕ) : ℝ) * gram (x (p.1 + 1)) (x p.2) a b) := by
    rw [Finset.Nat.sum_antidiagonal_succ]
    simp only [Nat.cast_zero, zero_mul, zero_add]
    refine Finset.sum_congr rfl fun p _ => ?_
    push_cast
    ring
  have hB : ∑ p ∈ antidiagonal (m + 1 + 1),
      (p.2 : ℝ) * ((p.2 : ℝ) - p.1 - 1) * gram (x p.1) (x p.2) a b =
      ∑ p ∈ antidiagonal (m + 1),
        ((p.2 : ℝ) - p.1) * (((p.2 + 1 : ℕ) : ℝ) * gram (x p.1) (x (p.2 + 1)) a b) := by
    rw [Finset.Nat.sum_antidiagonal_succ']
    simp only [Nat.cast_zero, zero_mul, zero_add]
    refine Finset.sum_congr rfl fun p _ => ?_
    push_cast
    ring
  rw [h0, Finset.sum_add_distrib, hA, hB, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun p _ => by ring

/-- The coefficient form of `∂ₜV = L V + V X₁ + X₁ᵀ V`, with `dₖ` standing for `L xₖ`. -/
private theorem skewCoeff_succ (x d : ℕ → Fin 3 → Fin 3 → ℝ)
    (hd : ∀ k a b, d k a b = ((k + 1 : ℕ) : ℝ) * x (k + 1) a b - ∑ e, x k a e * x 1 e b)
    (m : ℕ) (a b : Fin 3) :
    ((m + 1 : ℕ) : ℝ) * skewCoeff x (m + 1) a b =
      (∑ p ∈ antidiagonal (m + 1), ((p.2 : ℝ) - p.1) *
          ∑ c, (d p.1 c a * x p.2 c b + x p.1 c a * d p.2 c b)) +
        ∑ c, (skewCoeff x m a c * x 1 c b + x 1 c a * skewCoeff x m c b) := by
  rw [skewCoeff_reindex]
  simp only [skewCoeff, gram, hd, Fin.sum_univ_three, Finset.mul_sum, Finset.sum_mul]
  rw [← sub_eq_zero]
  simp only [← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
  exact Finset.sum_eq_zero fun p _ => by ring

private theorem hasFDerivAt_entry {U : Set E3} {B : E3 → E3} {X : ℕ → E3 → Fin 3 → Fin 3 → ℝ}
    (hX : IsLieSeries U B X) {y : E3} (hy : y ∈ U) (k : ℕ) (a b : Fin 3) :
    HasFDerivAt (fun z => X k z a b) (fderiv ℝ (fun z => X k z a b) y) y :=
  (((hX.smooth k a b).contDiffAt (hX.isOpen.mem_nhds hy)).differentiableAt
    (by simp)).hasFDerivAt

/-- `L Vₘ` by the product rule. -/
private theorem lie_skewCoeff {U : Set E3} {B : E3 → E3} {X : ℕ → E3 → Fin 3 → Fin 3 → ℝ}
    (hX : IsLieSeries U B X) (m : ℕ) {y : E3} (hy : y ∈ U) (a b : Fin 3) :
    fderiv ℝ (fun z => skewCoeff (fun k => X k z) m a b) y (B y) =
      ∑ p ∈ antidiagonal (m + 1), ((p.2 : ℝ) - p.1) *
        ∑ c, (fderiv ℝ (fun z => X p.1 z c a) y (B y) * X p.2 y c b +
          X p.1 y c a * fderiv ℝ (fun z => X p.2 z c b) y (B y)) := by
  have hd := hasFDerivAt_entry hX hy
  have h : HasFDerivAt (fun z => skewCoeff (fun k => X k z) m a b)
      (∑ p ∈ antidiagonal (m + 1), ((p.2 : ℝ) - p.1) • ∑ c,
        (X p.1 y c a • fderiv ℝ (fun z => X p.2 z c b) y +
          X p.2 y c b • fderiv ℝ (fun z => X p.1 z c a) y)) y :=
    HasFDerivAt.fun_sum fun p _ =>
      (HasFDerivAt.fun_sum fun c _ => (hd p.1 c a).fun_mul (hd p.2 c b)).const_mul _
  rw [h.fderiv]
  simp only [ContinuousLinearMap.coe_sum', Finset.sum_apply, ContinuousLinearMap.smul_apply,
    ContinuousLinearMap.add_apply, smul_eq_mul]
  refine Finset.sum_congr rfl fun p _ => ?_
  congr 1
  exact Finset.sum_congr rfl fun c _ => by ring

private theorem gram_one_left (X : Fin 3 → Fin 3 → ℝ) (a b : Fin 3) :
    gram (fun a b => if a = b then 1 else 0) X a b = X a b := by
  simp [gram]

private theorem gram_one_right (X : Fin 3 → Fin 3 → ℝ) (a b : Fin 3) :
    gram X (fun a b => if a = b then 1 else 0) a b = X b a := by
  simp [gram]

private theorem sum_range_split (f : ℕ → ℝ) {n : ℕ} (hn : 1 ≤ n) :
    ∑ k ∈ range (n + 1), f k = f 0 + ∑ i ∈ Ioo 0 n, f i + f n := by
  rw [Finset.sum_range_succ, Finset.range_eq_Ico,
    Finset.sum_eq_sum_Ico_succ_bot (by omega : 0 < n), Finset.Ico_add_one_left_eq_Ioo]

/-- `Vₙ₋₁ = 0` in the solved form for `Xₙ − Xₙᵀ`. -/
private theorem skew_extract (x : ℕ → Fin 3 → Fin 3 → ℝ)
    (hx0 : x 0 = fun a b => if a = b then 1 else 0) {n : ℕ} (hn : 1 ≤ n) (a b : Fin 3)
    (h : ∑ p ∈ antidiagonal n, ((p.2 : ℝ) - p.1) * gram (x p.1) (x p.2) a b = 0) :
    (n : ℝ) * (x n a b - x n b a) =
      -∑ i ∈ Ioo 0 n, ((n - i : ℕ) : ℝ) *
        ∑ c, (x i c a * x (n - i) c b - x (n - i) c a * x i c b) := by
  rw [Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk,
    sum_range_split (fun k => (((n - k : ℕ) : ℝ) - k) * gram (x k) (x (n - k)) a b) hn] at h
  simp only [Nat.sub_zero, Nat.sub_self, hx0, gram_one_left, gram_one_right, Nat.cast_zero,
    sub_zero, zero_sub] at h
  have hrefl : ∑ i ∈ Ioo 0 n, ((n - i : ℕ) : ℝ) * gram (x (n - i)) (x i) a b =
      ∑ i ∈ Ioo 0 n, (i : ℝ) * gram (x i) (x (n - i)) a b := by
    refine Finset.sum_nbij' (fun i => n - i) (fun i => n - i) ?_ ?_ ?_ ?_ ?_
    · intro i hi
      simp only [mem_Ioo] at hi ⊢
      omega
    · intro i hi
      simp only [mem_Ioo] at hi ⊢
      omega
    · intro i hi
      simp only [mem_Ioo] at hi
      omega
    · intro i hi
      simp only [mem_Ioo] at hi
      omega
    · intro i hi
      simp only [mem_Ioo] at hi
      have : n - (n - i) = i := by omega
      simp only [this]
  have e1 : ∑ i ∈ Ioo 0 n, ((n - i : ℕ) : ℝ) *
      ∑ c, (x i c a * x (n - i) c b - x (n - i) c a * x i c b) =
      ∑ i ∈ Ioo 0 n, ((n - i : ℕ) : ℝ) * gram (x i) (x (n - i)) a b -
        ∑ i ∈ Ioo 0 n, ((n - i : ℕ) : ℝ) * gram (x (n - i)) (x i) a b := by
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    simp only [gram, Finset.sum_sub_distrib]
    ring
  have e2 : ∑ i ∈ Ioo 0 n, (((n - i : ℕ) : ℝ) - i) * gram (x i) (x (n - i)) a b =
      ∑ i ∈ Ioo 0 n, ((n - i : ℕ) : ℝ) * gram (x i) (x (n - i)) a b -
        ∑ i ∈ Ioo 0 n, (i : ℝ) * gram (x i) (x (n - i)) a b := by
    rw [← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun i _ => by ring
  rw [e1, hrefl]
  rw [e2] at h
  linarith

/-- **Formal vorticity invariant**: transport of `Ω = X₁ − X₁ᵀ` gives
`PᵀP' − P'ᵀP = Ω` to all orders. -/
theorem formal_skew {U : Set E3} {B : E3 → E3} {X : ℕ → E3 → Fin 3 → Fin 3 → ℝ}
    (hX : IsLieSeries U B X)
    (hΩ : ∀ y ∈ U, ∀ a b, fderiv ℝ (fun z => X 1 z a b - X 1 z b a) y (B y) +
      ∑ c, ((X 1 y a c - X 1 y c a) * X 1 y c b + X 1 y c a * (X 1 y c b - X 1 y b c)) = 0)
    {n : ℕ} (hn : 2 ≤ n) {y : E3} (hy : y ∈ U) (a b : Fin 3) :
    (n : ℝ) * (X n y a b - X n y b a) =
      -∑ i ∈ Ioo 0 n, ((n - i : ℕ) : ℝ) *
        ∑ c, (X i y c a * X (n - i) y c b - X (n - i) y c a * X i y c b) := by
  have hU := hX.isOpen
  have hx0 : ∀ z ∈ U, X 0 z = fun a b => if a = b then 1 else 0 := fun z hz =>
    funext fun a => funext fun b => hX.zero z hz a b
  have hV0 : ∀ z ∈ U, ∀ a b, skewCoeff (fun k => X k z) 0 a b = X 1 z a b - X 1 z b a := by
    intro z hz a b
    rw [skewCoeff, Finset.Nat.sum_antidiagonal_succ, Finset.Nat.antidiagonal_zero,
      Finset.sum_singleton]
    simp only [hx0 z hz, gram_one_left, gram_one_right]
    push_cast
    ring
  have hstep : ∀ m, ∀ y ∈ U, ∀ a b, ((m + 1 : ℕ) : ℝ) * skewCoeff (fun k => X k y) (m + 1) a b =
      fderiv ℝ (fun z => skewCoeff (fun k => X k z) m a b) y (B y) +
        ∑ c, (skewCoeff (fun k => X k y) m a c * X 1 y c b +
          X 1 y c a * skewCoeff (fun k => X k y) m c b) := by
    intro m y hy a b
    rw [lie_skewCoeff hX m hy a b]
    refine skewCoeff_succ (fun k => X k y) (fun k a b => fderiv ℝ (fun z => X k z a b) y (B y))
      ?_ m a b
    intro k a b
    have := hX.succ k y hy a b
    linarith
  have hzero : ∀ m, ∀ y ∈ U, ∀ a b, skewCoeff (fun k => X k y) (m + 1) a b = 0 := by
    intro m
    induction m with
    | zero =>
      intro y hy a b
      have h := hstep 0 y hy a b
      have hL : fderiv ℝ (fun z => skewCoeff (fun k => X k z) 0 a b) y =
          fderiv ℝ (fun z => X 1 z a b - X 1 z b a) y :=
        Filter.EventuallyEq.fderiv_eq
          (Filter.eventually_of_mem (hU.mem_nhds hy) fun z hz => hV0 z hz a b)
      rw [hL] at h
      simp only [hV0 y hy, zero_add, Nat.cast_one, one_mul] at h ⊢
      have := hΩ y hy a b
      linarith
    | succ m ih =>
      intro y hy a b
      have h := hstep (m + 1) y hy a b
      have hL : fderiv ℝ (fun z => skewCoeff (fun k => X k z) (m + 1) a b) y = 0 := by
        rw [Filter.EventuallyEq.fderiv_eq
          (Filter.eventually_of_mem (hU.mem_nhds hy) fun z hz => ih z hz a b)]
        exact fderiv_const_apply 0
      simp only [hL, ih y hy, zero_mul, mul_zero, add_zero,
        Finset.sum_const_zero] at h
      exact (mul_eq_zero.mp h).resolve_left (by positivity)
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 + 1 := ⟨n - 2, by omega⟩
  exact skew_extract (fun k => X k y) (hx0 y hy) (by omega) a b (hzero m y hy a b)

end QS.MagneticTime
