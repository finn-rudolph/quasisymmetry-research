module

public import QS.Proofs.MeridianLabelSeries
public import Mathlib.Analysis.Complex.Basic
public import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Pow
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Analysis.Calculus.SmoothSeries
import Mathlib.Analysis.Normed.Ring.InfiniteSum
import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Analysis.Normed.Module.Convex
import Mathlib.Topology.Algebra.InfiniteSum.Module
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Lane M236. Calculus of double power series in `ζ = x + i y` and `ζ̄ = x - i y`.

`ser d p = Σ d a b ζ^a ζ̄^b` for a complex array `d` with `‖d a b‖ ≤ K (a+1)^k R^a (b+1)^k R^b`
(`IsGeo R d`), on the open ball `‖p‖ < r` with `2 r R < 1`. This class is closed under the
derivative arrays `dser u d` (`∂ᵤ ζ^a ζ̄^b = a ζ(u) ζ^(a-1) ζ̄^b + b ζ̄(u) ζ^a ζ̄^(b-1)`), so
`ser d` is differentiable termwise with `D (ser d) p u = ser (dser u d) p` (`fderiv_ser`), hence
smooth (`contDiffOn_ser`). -/

@[expose] public section

namespace QS.MeridianLabel

open Filter Topology
open scoped ContDiff

/-- `ζ = x + i y` as a real-linear map. -/
noncomputable def zl : ℝ × ℝ →L[ℝ] ℂ :=
  (ContinuousLinearMap.fst ℝ ℝ ℝ).smulRight (1 : ℂ) +
    (ContinuousLinearMap.snd ℝ ℝ ℝ).smulRight Complex.I

/-- `ζ̄ = x - i y` as a real-linear map. -/
noncomputable def zbl : ℝ × ℝ →L[ℝ] ℂ :=
  (ContinuousLinearMap.fst ℝ ℝ ℝ).smulRight (1 : ℂ) -
    (ContinuousLinearMap.snd ℝ ℝ ℝ).smulRight Complex.I

theorem zl_apply (p : ℝ × ℝ) : zl p = (p.1 : ℂ) + p.2 * Complex.I := by
  simp [zl]

theorem zbl_apply (p : ℝ × ℝ) : zbl p = (p.1 : ℂ) - p.2 * Complex.I := by
  simp [zbl]

theorem norm_zl_le (p : ℝ × ℝ) : ‖zl p‖ ≤ 2 * ‖p‖ := by
  rw [zl_apply]
  calc ‖(p.1 : ℂ) + p.2 * Complex.I‖ ≤ ‖(p.1 : ℂ)‖ + ‖(p.2 : ℂ) * Complex.I‖ := norm_add_le _ _
    _ = ‖p.1‖ + ‖p.2‖ := by simp
    _ ≤ ‖p‖ + ‖p‖ := add_le_add (norm_fst_le p) (norm_snd_le p)
    _ = 2 * ‖p‖ := by ring

theorem norm_zbl_le (p : ℝ × ℝ) : ‖zbl p‖ ≤ 2 * ‖p‖ := by
  rw [zbl_apply]
  calc ‖(p.1 : ℂ) - p.2 * Complex.I‖ ≤ ‖(p.1 : ℂ)‖ + ‖(p.2 : ℂ) * Complex.I‖ := norm_sub_le _ _
    _ = ‖p.1‖ + ‖p.2‖ := by simp
    _ ≤ ‖p‖ + ‖p‖ := add_le_add (norm_fst_le p) (norm_snd_le p)
    _ = 2 * ‖p‖ := by ring

theorem opNorm_zl_le : ‖zl‖ ≤ 2 :=
  ContinuousLinearMap.opNorm_le_bound _ (by norm_num) norm_zl_le

theorem opNorm_zbl_le : ‖zbl‖ ≤ 2 :=
  ContinuousLinearMap.opNorm_le_bound _ (by norm_num) norm_zbl_le

/-- The monomial `ζ^a ζ̄^b`. -/
noncomputable def mon (a b : ℕ) (p : ℝ × ℝ) : ℂ := zl p ^ a * zbl p ^ b

/-- The series `Σ d a b ζ^a ζ̄^b`. -/
noncomputable def ser (d : ℕ → ℕ → ℂ) (p : ℝ × ℝ) : ℂ :=
  ∑' ab : ℕ × ℕ, d ab.1 ab.2 * mon ab.1 ab.2 p

/-- The derivative of the monomial `ζ^a ζ̄^b`. -/
noncomputable def dmon (a b : ℕ) (p : ℝ × ℝ) : ℝ × ℝ →L[ℝ] ℂ :=
  ((a : ℂ) * zl p ^ (a - 1) * zbl p ^ b) • zl + ((b : ℂ) * zl p ^ a * zbl p ^ (b - 1)) • zbl

theorem hasFDerivAt_mon (a b : ℕ) (p : ℝ × ℝ) : HasFDerivAt (mon a b) (dmon a b p) p := by
  have h1 := (zl.hasFDerivAt (x := p)).pow a
  have h2 := (zbl.hasFDerivAt (x := p)).pow b
  refine (h1.mul h2).congr_fderiv (ContinuousLinearMap.ext fun u => ?_)
  simp only [dmon, ContinuousLinearMap.add_apply, ContinuousLinearMap.smul_apply, smul_eq_mul,
    nsmul_eq_mul]
  ring

theorem dmon_apply (a b : ℕ) (p u : ℝ × ℝ) :
    dmon a b p u = zl u * ((a : ℂ) * mon (a - 1) b p) + zbl u * ((b : ℂ) * mon a (b - 1) p) := by
  simp only [dmon, mon, ContinuousLinearMap.add_apply, ContinuousLinearMap.smul_apply, smul_eq_mul]
  ring

/-! ### The class of arrays and summability -/

/-- `‖d a b‖ ≤ K (a+1)^k R^a (b+1)^k R^b`. -/
def IsGeo (R : ℝ) (d : ℕ → ℕ → ℂ) : Prop :=
  ∃ K : ℝ, ∃ k : ℕ, ∀ a b, ‖d a b‖ ≤ K * (((a : ℝ) + 1) ^ k * R ^ a) * (((b : ℝ) + 1) ^ k * R ^ b)

/-- The weight `(n + 1)^k x^n`. -/
noncomputable def wt (k : ℕ) (x : ℝ) (n : ℕ) : ℝ := ((n : ℝ) + 1) ^ k * x ^ n

theorem wt_nonneg (k : ℕ) {x : ℝ} (hx : 0 ≤ x) (n : ℕ) : 0 ≤ wt k x n := by
  unfold wt; positivity

theorem summable_wt (k : ℕ) {x : ℝ} (h0 : 0 ≤ x) (h1 : x < 1) : Summable (wt k x) := by
  rcases h0.eq_or_lt with hx | hx
  · subst hx
    refine summable_of_ne_finset_zero (s := {0}) fun n hn => ?_
    have : n ≠ 0 := by simpa using hn
    simp [wt, zero_pow this]
  · have hs : Summable fun n : ℕ => ((n : ℝ)) ^ k * x ^ n :=
      summable_pow_mul_geometric_of_norm_lt_one k (by rw [Real.norm_eq_abs, abs_of_pos hx]; exact h1)
    have hs1 := (summable_nat_add_iff 1).mpr hs
    have : wt k x = fun n : ℕ => x⁻¹ * (((n + 1 : ℕ) : ℝ) ^ k * x ^ (n + 1)) := by
      funext n
      simp only [wt, Nat.cast_add, Nat.cast_one, pow_succ]
      field_simp
    rw [this]
    exact hs1.mul_left _

theorem summable_wt2 (k : ℕ) {x : ℝ} (h0 : 0 ≤ x) (h1 : x < 1) :
    Summable fun ab : ℕ × ℕ => wt k x ab.1 * wt k x ab.2 :=
  (summable_wt k h0 h1).mul_of_nonneg (summable_wt k h0 h1) (fun n => wt_nonneg k h0 n)
    (fun n => wt_nonneg k h0 n)

section Ball

variable {R r : ℝ}

/-- The data of a ball of convergence: `R ≥ 1`, `r > 0`, `2 r R < 1`. -/
structure Conv (R r : ℝ) : Prop where
  one_le : 1 ≤ R
  pos : 0 < r
  lt : 2 * r * R < 1

theorem Conv.x_nonneg (h : Conv R r) : 0 ≤ 2 * r * R := by
  have := h.pos; have := h.one_le; positivity

theorem norm_mon_le (a b : ℕ) {p : ℝ × ℝ} {ρ : ℝ} (hp : 2 * ‖p‖ ≤ ρ) :
    ‖mon a b p‖ ≤ ρ ^ a * ρ ^ b := by
  unfold mon
  rw [norm_mul, norm_pow, norm_pow]
  have h1 := (norm_zl_le p).trans hp
  have h2 := (norm_zbl_le p).trans hp
  have hρ : 0 ≤ ρ := le_trans (by positivity) hp
  gcongr

theorem term_le {d : ℕ → ℕ → ℂ} {K : ℝ} {k : ℕ}
    (hd : ∀ a b, ‖d a b‖ ≤ K * (((a : ℝ) + 1) ^ k * R ^ a) * (((b : ℝ) + 1) ^ k * R ^ b))
    (hR : 0 ≤ R) {p : ℝ × ℝ} {ρ : ℝ} (hρ : 0 ≤ ρ) (hp : 2 * ‖p‖ ≤ ρ) (a b : ℕ) :
    ‖d a b * mon a b p‖ ≤ K * (wt k (ρ * R) a * wt k (ρ * R) b) := by
  rw [norm_mul]
  have hm := norm_mon_le a b hp
  have hK : 0 ≤ K := by
    have := (norm_nonneg _).trans (hd 0 0); simpa using this
  calc ‖d a b‖ * ‖mon a b p‖
      ≤ (K * (((a : ℝ) + 1) ^ k * R ^ a) * (((b : ℝ) + 1) ^ k * R ^ b)) * (ρ ^ a * ρ ^ b) :=
        mul_le_mul (hd a b) hm (norm_nonneg _) (by positivity)
    _ = K * (wt k (ρ * R) a * wt k (ρ * R) b) := by unfold wt; rw [mul_pow, mul_pow]; ring

theorem summable_ser (h : Conv R r) {d : ℕ → ℕ → ℂ} (hd : IsGeo R d) {p : ℝ × ℝ}
    (hp : p ∈ Metric.ball (0 : ℝ × ℝ) r) :
    Summable fun ab : ℕ × ℕ => d ab.1 ab.2 * mon ab.1 ab.2 p := by
  obtain ⟨K, k, hK⟩ := hd
  have hp' : 2 * ‖p‖ ≤ 2 * r := by
    have : ‖p‖ < r := by simpa using hp
    linarith
  refine Summable.of_norm_bounded (summable_wt2 k (h.x_nonneg) h.lt |>.mul_left K) fun ab => ?_
  have := term_le hK (by linarith [h.one_le]) (by linarith [h.pos]) hp' ab.1 ab.2
  simpa [mul_comm (2 * r) R, mul_assoc] using this

/-! ### Operations on arrays -/

/-- `(a + 1) d (a + 1) b`: the array of `∂ζ`. -/
def dx (d : ℕ → ℕ → ℂ) (a b : ℕ) : ℂ := ((a : ℂ) + 1) * d (a + 1) b

/-- `(b + 1) d a (b + 1)`: the array of `∂ζ̄`. -/
def dy (d : ℕ → ℕ → ℂ) (a b : ℕ) : ℂ := ((b : ℂ) + 1) * d a (b + 1)

/-- The array of the derivative along `u`. -/
noncomputable def dser (u : ℝ × ℝ) (d : ℕ → ℕ → ℂ) (a b : ℕ) : ℂ :=
  zl u * dx d a b + zbl u * dy d a b

theorem IsGeo.K_nonneg {d : ℕ → ℕ → ℂ} {K : ℝ} {k : ℕ}
    (hd : ∀ a b, ‖d a b‖ ≤ K * (((a : ℝ) + 1) ^ k * R ^ a) * (((b : ℝ) + 1) ^ k * R ^ b)) :
    0 ≤ K := by
  have := (norm_nonneg _).trans (hd 0 0); simpa using this

theorem pow_le_pow_succ_of_one_le {x : ℝ} (hx : 1 ≤ x) (k : ℕ) : x ^ k ≤ x ^ (k + 1) :=
  pow_le_pow_right₀ hx (Nat.le_succ k)

theorem IsGeo.mono_k {d : ℕ → ℕ → ℂ} {K : ℝ} {k k' : ℕ} (hR : 0 ≤ R) (hkk : k ≤ k')
    (hd : ∀ a b, ‖d a b‖ ≤ K * (((a : ℝ) + 1) ^ k * R ^ a) * (((b : ℝ) + 1) ^ k * R ^ b)) :
    ∀ a b, ‖d a b‖ ≤ K * (((a : ℝ) + 1) ^ k' * R ^ a) * (((b : ℝ) + 1) ^ k' * R ^ b) := by
  intro a b
  have hK := IsGeo.K_nonneg hd
  have ha : ((a : ℝ) + 1) ^ k ≤ ((a : ℝ) + 1) ^ k' :=
    pow_le_pow_right₀ (by have := Nat.cast_nonneg (α := ℝ) a; linarith) hkk
  have hb : ((b : ℝ) + 1) ^ k ≤ ((b : ℝ) + 1) ^ k' :=
    pow_le_pow_right₀ (by have := Nat.cast_nonneg (α := ℝ) b; linarith) hkk
  refine (hd a b).trans ?_
  gcongr

theorem IsGeo.add (hR : 0 ≤ R) {d e : ℕ → ℕ → ℂ} (hd : IsGeo R d) (he : IsGeo R e) :
    IsGeo R fun a b => d a b + e a b := by
  obtain ⟨K, k, hK⟩ := hd
  obtain ⟨L, l, hL⟩ := he
  refine ⟨K + L, max k l, fun a b => ?_⟩
  have h1 := IsGeo.mono_k hR (le_max_left k l) hK a b
  have h2 := IsGeo.mono_k hR (le_max_right k l) hL a b
  calc ‖d a b + e a b‖ ≤ ‖d a b‖ + ‖e a b‖ := norm_add_le _ _
    _ ≤ _ := by linarith

theorem IsGeo.smul {d : ℕ → ℕ → ℂ} (hd : IsGeo R d) (c : ℂ) : IsGeo R fun a b => c * d a b := by
  obtain ⟨K, k, hK⟩ := hd
  refine ⟨‖c‖ * K, k, fun a b => ?_⟩
  rw [norm_mul, mul_assoc, mul_assoc]
  have := hK a b
  gcongr
  linarith

private theorem succ_mul_pow_le (n k : ℕ) :
    ((n : ℝ) + 1) * (((n + 1 : ℕ) : ℝ) + 1) ^ k ≤ 2 ^ k * ((n : ℝ) + 1) ^ (k + 1) := by
  have hn : (0 : ℝ) ≤ n := Nat.cast_nonneg n
  have h : ((n + 1 : ℕ) : ℝ) + 1 ≤ 2 * ((n : ℝ) + 1) := by push_cast; linarith
  calc ((n : ℝ) + 1) * (((n + 1 : ℕ) : ℝ) + 1) ^ k ≤ ((n : ℝ) + 1) * (2 * ((n : ℝ) + 1)) ^ k := by
        gcongr
    _ = 2 ^ k * ((n : ℝ) + 1) ^ (k + 1) := by rw [mul_pow]; ring

theorem IsGeo.dx (h1 : 1 ≤ R) {d : ℕ → ℕ → ℂ} (hd : IsGeo R d) : IsGeo R (dx d) := by
  obtain ⟨K, k, hK⟩ := hd
  have hK0 := IsGeo.K_nonneg hK
  refine ⟨2 ^ k * K * R, k + 1, fun a b => ?_⟩
  have hb : ((b : ℝ) + 1) ^ k ≤ ((b : ℝ) + 1) ^ (k + 1) :=
    pow_le_pow_succ_of_one_le (by have := Nat.cast_nonneg (α := ℝ) b; linarith) k
  have hs := succ_mul_pow_le a k
  have hR0 : 0 ≤ R := by linarith
  unfold MeridianLabel.dx
  rw [norm_mul]
  have hn : ‖(a : ℂ) + 1‖ = (a : ℝ) + 1 := by
    rw [show (a : ℂ) + 1 = ((a + 1 : ℕ) : ℂ) by push_cast; ring, Complex.norm_natCast]; push_cast; ring
  rw [hn]
  calc ((a : ℝ) + 1) * ‖d (a + 1) b‖
      ≤ ((a : ℝ) + 1) * (K * ((((a + 1 : ℕ) : ℝ) + 1) ^ k * R ^ (a + 1)) *
          (((b : ℝ) + 1) ^ k * R ^ b)) := by gcongr; exact hK (a + 1) b
    _ = K * R * (((a : ℝ) + 1) * (((a + 1 : ℕ) : ℝ) + 1) ^ k) * R ^ a *
          (((b : ℝ) + 1) ^ k * R ^ b) := by ring
    _ ≤ K * R * (2 ^ k * ((a : ℝ) + 1) ^ (k + 1)) * R ^ a *
          (((b : ℝ) + 1) ^ (k + 1) * R ^ b) := by gcongr
    _ = 2 ^ k * K * R * (((a : ℝ) + 1) ^ (k + 1) * R ^ a) *
          (((b : ℝ) + 1) ^ (k + 1) * R ^ b) := by ring

theorem IsGeo.dy (h1 : 1 ≤ R) {d : ℕ → ℕ → ℂ} (hd : IsGeo R d) : IsGeo R (dy d) := by
  obtain ⟨K, k, hK⟩ := hd
  have hK0 := IsGeo.K_nonneg hK
  refine ⟨2 ^ k * K * R, k + 1, fun a b => ?_⟩
  have ha : ((a : ℝ) + 1) ^ k ≤ ((a : ℝ) + 1) ^ (k + 1) :=
    pow_le_pow_succ_of_one_le (by have := Nat.cast_nonneg (α := ℝ) a; linarith) k
  have hs := succ_mul_pow_le b k
  have hR0 : 0 ≤ R := by linarith
  unfold MeridianLabel.dy
  rw [norm_mul]
  have hn : ‖(b : ℂ) + 1‖ = (b : ℝ) + 1 := by
    rw [show (b : ℂ) + 1 = ((b + 1 : ℕ) : ℂ) by push_cast; ring, Complex.norm_natCast]; push_cast; ring
  rw [hn]
  calc ((b : ℝ) + 1) * ‖d a (b + 1)‖
      ≤ ((b : ℝ) + 1) * (K * (((a : ℝ) + 1) ^ k * R ^ a) *
          ((((b + 1 : ℕ) : ℝ) + 1) ^ k * R ^ (b + 1))) := by gcongr; exact hK a (b + 1)
    _ = K * R * (((a : ℝ) + 1) ^ k * R ^ a) *
          (((b : ℝ) + 1) * (((b + 1 : ℕ) : ℝ) + 1) ^ k) * R ^ b := by ring
    _ ≤ K * R * (((a : ℝ) + 1) ^ (k + 1) * R ^ a) *
          (2 ^ k * ((b : ℝ) + 1) ^ (k + 1)) * R ^ b := by gcongr
    _ = 2 ^ k * K * R * (((a : ℝ) + 1) ^ (k + 1) * R ^ a) *
          (((b : ℝ) + 1) ^ (k + 1) * R ^ b) := by ring

theorem IsGeo.dser (h1 : 1 ≤ R) {d : ℕ → ℕ → ℂ} (hd : IsGeo R d) (u : ℝ × ℝ) :
    IsGeo R (dser u d) :=
  IsGeo.add (by linarith) ((hd.dx h1).smul _) ((hd.dy h1).smul _)

/-! ### Reindexing -/

theorem tsum_dx (d : ℕ → ℕ → ℂ) (p : ℝ × ℝ) :
    ∑' ab : ℕ × ℕ, (ab.1 : ℂ) * d ab.1 ab.2 * mon (ab.1 - 1) ab.2 p = ser (dx d) p := by
  have hg : Function.Injective fun ab : ℕ × ℕ => (ab.1 + 1, ab.2) := by
    intro x y h; simp only [Prod.mk.injEq] at h; ext <;> omega
  rw [ser, ← hg.tsum_eq]
  · refine tsum_congr fun ab => ?_
    simp [dx]
  · intro ab hab
    have h1 : ab.1 ≠ 0 := by
      intro h0; apply hab; simp [h0]
    exact ⟨(ab.1 - 1, ab.2), by ext <;> simp; omega⟩

theorem tsum_dy (d : ℕ → ℕ → ℂ) (p : ℝ × ℝ) :
    ∑' ab : ℕ × ℕ, (ab.2 : ℂ) * d ab.1 ab.2 * mon ab.1 (ab.2 - 1) p = ser (dy d) p := by
  have hg : Function.Injective fun ab : ℕ × ℕ => (ab.1, ab.2 + 1) := by
    intro x y h; simp only [Prod.mk.injEq] at h; ext <;> omega
  rw [ser, ← hg.tsum_eq]
  · refine tsum_congr fun ab => ?_
    simp [dy]
  · intro ab hab
    have h1 : ab.2 ≠ 0 := by
      intro h0; apply hab; simp [h0]
    exact ⟨(ab.1, ab.2 - 1), by ext <;> simp; omega⟩

theorem summable_dx_iff (d : ℕ → ℕ → ℂ) (p : ℝ × ℝ) :
    (Summable fun ab : ℕ × ℕ => (ab.1 : ℂ) * d ab.1 ab.2 * mon (ab.1 - 1) ab.2 p) ↔
      Summable fun ab : ℕ × ℕ => dx d ab.1 ab.2 * mon ab.1 ab.2 p := by
  have hg : Function.Injective fun ab : ℕ × ℕ => (ab.1 + 1, ab.2) := by
    intro x y h; simp only [Prod.mk.injEq] at h; ext <;> omega
  rw [← hg.summable_iff]
  · apply summable_congr; intro ab; simp [dx]
  · intro ab hab
    have h0 : ab.1 = 0 := by
      by_contra h1; exact hab ⟨(ab.1 - 1, ab.2), by ext <;> simp; omega⟩
    simp [h0]

theorem summable_dy_iff (d : ℕ → ℕ → ℂ) (p : ℝ × ℝ) :
    (Summable fun ab : ℕ × ℕ => (ab.2 : ℂ) * d ab.1 ab.2 * mon ab.1 (ab.2 - 1) p) ↔
      Summable fun ab : ℕ × ℕ => dy d ab.1 ab.2 * mon ab.1 ab.2 p := by
  have hg : Function.Injective fun ab : ℕ × ℕ => (ab.1, ab.2 + 1) := by
    intro x y h; simp only [Prod.mk.injEq] at h; ext <;> omega
  rw [← hg.summable_iff]
  · apply summable_congr; intro ab; simp [dy]
  · intro ab hab
    have h0 : ab.2 = 0 := by
      by_contra h1; exact hab ⟨(ab.1, ab.2 - 1), by ext <;> simp; omega⟩
    simp [h0]

/-! ### Termwise differentiation -/

private theorem nat_mul_pow_pred_le (a : ℕ) {ρ : ℝ} (hρ : 0 < ρ) :
    (a : ℝ) * ρ ^ (a - 1) ≤ ((a : ℝ) + 1) * ρ ^ a * ρ⁻¹ := by
  cases a with
  | zero => simp; positivity
  | succ a =>
    simp only [Nat.add_sub_cancel, pow_succ]
    field_simp
    push_cast
    nlinarith [pow_pos hρ a]

theorem norm_dmon_le (a b : ℕ) {q : ℝ × ℝ} {ρ : ℝ} (hρ : 0 < ρ) (hq : 2 * ‖q‖ ≤ ρ) :
    ‖dmon a b q‖ ≤ 4 * ρ⁻¹ * (((a : ℝ) + 1) * ρ ^ a) * (((b : ℝ) + 1) * ρ ^ b) := by
  have h1 := (norm_zl_le q).trans hq
  have h2 := (norm_zbl_le q).trans hq
  have ha := nat_mul_pow_pred_le a hρ
  have hb := nat_mul_pow_pred_le b hρ
  have e1 : ‖(a : ℂ) * zl q ^ (a - 1) * zbl q ^ b‖ ≤ (a : ℝ) * ρ ^ (a - 1) * ρ ^ b := by
    rw [norm_mul, norm_mul, norm_pow, norm_pow, Complex.norm_natCast]
    gcongr
  have e2 : ‖(b : ℂ) * zl q ^ a * zbl q ^ (b - 1)‖ ≤ (b : ℝ) * ρ ^ a * ρ ^ (b - 1) := by
    rw [norm_mul, norm_mul, norm_pow, norm_pow, Complex.norm_natCast]
    gcongr
  have hA : (0 : ℝ) ≤ (a : ℝ) + 1 := by positivity
  have hB : (0 : ℝ) ≤ (b : ℝ) + 1 := by positivity
  have hpa : 0 ≤ ρ ^ a := by positivity
  have hpb : 0 ≤ ρ ^ b := by positivity
  have hi : 0 ≤ ρ⁻¹ := by positivity
  unfold dmon
  calc ‖((a : ℂ) * zl q ^ (a - 1) * zbl q ^ b) • zl + ((b : ℂ) * zl q ^ a * zbl q ^ (b - 1)) • zbl‖
      ≤ ‖(a : ℂ) * zl q ^ (a - 1) * zbl q ^ b‖ * ‖zl‖ +
        ‖(b : ℂ) * zl q ^ a * zbl q ^ (b - 1)‖ * ‖zbl‖ :=
        (norm_add_le _ _).trans (add_le_add (ContinuousLinearMap.opNorm_smul_le _ _)
          (ContinuousLinearMap.opNorm_smul_le _ _))
    _ ≤ ((a : ℝ) * ρ ^ (a - 1) * ρ ^ b) * 2 + ((b : ℝ) * ρ ^ a * ρ ^ (b - 1)) * 2 := by
        gcongr
        · exact opNorm_zl_le
        · exact opNorm_zbl_le
    _ ≤ (((a : ℝ) + 1) * ρ ^ a * ρ⁻¹) * ρ ^ b * 2 + ρ ^ a * (((b : ℝ) + 1) * ρ ^ b * ρ⁻¹) * 2 := by
        nlinarith [mul_le_mul_of_nonneg_right ha hpb, mul_le_mul_of_nonneg_left hb hpa]
    _ ≤ 4 * ρ⁻¹ * (((a : ℝ) + 1) * ρ ^ a) * (((b : ℝ) + 1) * ρ ^ b) := by
        have : ((a : ℝ) + 1) + ((b : ℝ) + 1) ≤ 2 * (((a : ℝ) + 1) * ((b : ℝ) + 1)) := by
          have := Nat.cast_nonneg (α := ℝ) a; have := Nat.cast_nonneg (α := ℝ) b; nlinarith
        have hP : 0 ≤ ρ⁻¹ * ρ ^ a * ρ ^ b := by positivity
        nlinarith [mul_le_mul_of_nonneg_right this hP]

theorem hasFDerivAt_ser (h : Conv R r) {d : ℕ → ℕ → ℂ} (hd : IsGeo R d) {p : ℝ × ℝ}
    (hp : p ∈ Metric.ball (0 : ℝ × ℝ) r) :
    HasFDerivAt (ser d) (∑' ab : ℕ × ℕ, d ab.1 ab.2 • dmon ab.1 ab.2 p) p := by
  obtain ⟨K, k, hK⟩ := hd
  have hK0 := IsGeo.K_nonneg hK
  have hρ : 0 < 2 * r := by linarith [h.pos]
  have hR0 : 0 ≤ R := by linarith [h.one_le]
  have hsum := (summable_wt2 (k + 1) h.x_nonneg h.lt).mul_left (K * (4 * (2 * r)⁻¹))
  refine hasFDerivAt_tsum_of_isPreconnected hsum Metric.isOpen_ball
    (convex_ball _ _).isPreconnected (fun ab q _ => (hasFDerivAt_mon ab.1 ab.2 q).const_mul _)
    (fun ab q hq => ?_) (Metric.mem_ball_self h.pos)
    (summable_ser h ⟨K, k, hK⟩ (Metric.mem_ball_self h.pos)) hp
  have hq' : 2 * ‖q‖ ≤ 2 * r := by
    have : ‖q‖ < r := by simpa using hq
    linarith
  have hdm := norm_dmon_le ab.1 ab.2 hρ hq'
  rw [norm_smul]
  have hk := hK ab.1 ab.2
  have hw : ∀ n : ℕ, ((n : ℝ) + 1) ^ k * R ^ n * (((n : ℝ) + 1) * (2 * r) ^ n) =
      wt (k + 1) (2 * r * R) n := by
    intro n; unfold wt; rw [mul_pow]; ring
  calc ‖d ab.1 ab.2‖ * ‖dmon ab.1 ab.2 q‖
      ≤ (K * (((ab.1 : ℝ) + 1) ^ k * R ^ ab.1) * (((ab.2 : ℝ) + 1) ^ k * R ^ ab.2)) *
        (4 * (2 * r)⁻¹ * (((ab.1 : ℝ) + 1) * (2 * r) ^ ab.1) *
          (((ab.2 : ℝ) + 1) * (2 * r) ^ ab.2)) :=
        mul_le_mul hk hdm (norm_nonneg _) (by positivity)
    _ = K * (4 * (2 * r)⁻¹) * (wt (k + 1) (2 * r * R) ab.1 * wt (k + 1) (2 * r * R) ab.2) := by
        rw [← hw, ← hw]; ring

/-- **The derivative of a series**: `D (ser d) p u = ser (dser u d) p`. -/
theorem fderiv_ser (h : Conv R r) {d : ℕ → ℕ → ℂ} (hd : IsGeo R d) {p : ℝ × ℝ}
    (hp : p ∈ Metric.ball (0 : ℝ × ℝ) r) (u : ℝ × ℝ) :
    fderiv ℝ (ser d) p u = ser (dser u d) p := by
  rw [(hasFDerivAt_ser h hd hp).fderiv]
  obtain ⟨K, k, hK⟩ := hd
  have hK0 := IsGeo.K_nonneg hK
  have hρ : 0 < 2 * r := by linarith [h.pos]
  have hR0 : 0 ≤ R := by linarith [h.one_le]
  -- summability of the derivative family
  have hsx := summable_ser h ((IsGeo.dx h.one_le ⟨K, k, hK⟩)) hp
  have hsy := summable_ser h ((IsGeo.dy h.one_le ⟨K, k, hK⟩)) hp
  have hsx' := (summable_dx_iff d p).mpr hsx
  have hsy' := (summable_dy_iff d p).mpr hsy
  have hterm : ∀ ab : ℕ × ℕ, (d ab.1 ab.2 • dmon ab.1 ab.2 p) u =
      zl u * ((ab.1 : ℂ) * d ab.1 ab.2 * mon (ab.1 - 1) ab.2 p) +
        zbl u * ((ab.2 : ℂ) * d ab.1 ab.2 * mon ab.1 (ab.2 - 1) p) := by
    intro ab
    rw [ContinuousLinearMap.smul_apply, dmon_apply, smul_eq_mul]
    ring
  have hsumL : Summable fun ab : ℕ × ℕ => d ab.1 ab.2 • dmon ab.1 ab.2 p := by
    refine Summable.of_norm_bounded
      ((summable_wt2 (k + 1) h.x_nonneg h.lt).mul_left (K * (4 * (2 * r)⁻¹))) fun ab => ?_
    have hq' : 2 * ‖p‖ ≤ 2 * r := by
      have : ‖p‖ < r := by simpa using hp
      linarith
    have hdm := norm_dmon_le ab.1 ab.2 hρ hq'
    rw [norm_smul]
    have hw : ∀ n : ℕ, ((n : ℝ) + 1) ^ k * R ^ n * (((n : ℝ) + 1) * (2 * r) ^ n) =
        wt (k + 1) (2 * r * R) n := by
      intro n; unfold wt; rw [mul_pow]; ring
    calc ‖d ab.1 ab.2‖ * ‖dmon ab.1 ab.2 p‖
        ≤ (K * (((ab.1 : ℝ) + 1) ^ k * R ^ ab.1) * (((ab.2 : ℝ) + 1) ^ k * R ^ ab.2)) *
          (4 * (2 * r)⁻¹ * (((ab.1 : ℝ) + 1) * (2 * r) ^ ab.1) *
            (((ab.2 : ℝ) + 1) * (2 * r) ^ ab.2)) :=
          mul_le_mul (hK _ _) hdm (norm_nonneg _) (by positivity)
      _ = K * (4 * (2 * r)⁻¹) * (wt (k + 1) (2 * r * R) ab.1 * wt (k + 1) (2 * r * R) ab.2) := by
          rw [← hw, ← hw]; ring
  rw [show (∑' ab : ℕ × ℕ, d ab.1 ab.2 • dmon ab.1 ab.2 p) u =
      ∑' ab : ℕ × ℕ, (d ab.1 ab.2 • dmon ab.1 ab.2 p) u from
    (ContinuousLinearMap.apply ℝ ℂ u).map_tsum hsumL]
  simp_rw [hterm]
  rw [(hsx'.mul_left (zl u)).tsum_add (hsy'.mul_left (zbl u)), tsum_mul_left, tsum_mul_left,
    tsum_dx, tsum_dy, ser, ser, ser, ← tsum_mul_left, ← tsum_mul_left,
    ← (hsx.mul_left (zl u)).tsum_add (hsy.mul_left (zbl u))]
  refine tsum_congr fun ab => ?_
  simp only [dser]
  ring

theorem differentiableOn_ser (h : Conv R r) {d : ℕ → ℕ → ℂ} (hd : IsGeo R d) :
    DifferentiableOn ℝ (ser d) (Metric.ball (0 : ℝ × ℝ) r) := fun _ hp =>
  (hasFDerivAt_ser h hd hp).differentiableAt.differentiableWithinAt

/-- `ζ ↦ (x ↦ x.1 • ζ)` and `ζ ↦ (x ↦ x.2 • ζ)`. -/
noncomputable def fstC : ℝ × ℝ →L[ℝ] ℂ := (ContinuousLinearMap.fst ℝ ℝ ℝ).smulRight (1 : ℂ)

noncomputable def sndC : ℝ × ℝ →L[ℝ] ℂ := (ContinuousLinearMap.snd ℝ ℝ ℝ).smulRight (1 : ℂ)

theorem fderiv_ser_eq (h : Conv R r) {d : ℕ → ℕ → ℂ} (hd : IsGeo R d) {p : ℝ × ℝ}
    (hp : p ∈ Metric.ball (0 : ℝ × ℝ) r) :
    fderiv ℝ (ser d) p = ser (dser (1, 0) d) p • fstC + ser (dser (0, 1) d) p • sndC := by
  refine ContinuousLinearMap.ext fun u => ?_
  have hu : u = u.1 • ((1 : ℝ), (0 : ℝ)) + u.2 • ((0 : ℝ), (1 : ℝ)) := by ext <;> simp
  rw [ContinuousLinearMap.add_apply, ContinuousLinearMap.smul_apply,
    ContinuousLinearMap.smul_apply, hu, map_add, map_smul, map_smul, fderiv_ser h hd hp,
    fderiv_ser h hd hp]
  simp [fstC, sndC, Complex.real_smul]
  ring

/-- **Series are smooth** on the ball. -/
theorem contDiffOn_ser (h : Conv R r) (n : ℕ) :
    ∀ d : ℕ → ℕ → ℂ, IsGeo R d → ContDiffOn ℝ n (ser d) (Metric.ball (0 : ℝ × ℝ) r) := by
  induction n with
  | zero =>
    intro d hd
    exact contDiffOn_zero.mpr (differentiableOn_ser h hd).continuousOn
  | succ n ih =>
    intro d hd
    rw [show ((n + 1 : ℕ) : WithTop ℕ∞) = (n : WithTop ℕ∞) + 1 by push_cast; rfl,
      contDiffOn_succ_iff_fderiv_of_isOpen Metric.isOpen_ball]
    refine ⟨differentiableOn_ser h hd, by simp, ?_⟩
    have h1 := ih _ (hd.dser h.one_le (1, 0))
    have h2 := ih _ (hd.dser h.one_le (0, 1))
    have h3 : ContDiffOn ℝ n
        (fun p => ser (dser (1, 0) d) p • fstC + ser (dser (0, 1) d) p • sndC)
        (Metric.ball (0 : ℝ × ℝ) r) :=
      (h1.smul contDiffOn_const).add (h2.smul contDiffOn_const)
    exact h3.congr fun p hp => fderiv_ser_eq h hd hp

end Ball

end QS.MeridianLabel
