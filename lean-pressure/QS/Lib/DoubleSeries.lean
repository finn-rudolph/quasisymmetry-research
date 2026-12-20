module

public import Mathlib.Analysis.Analytic.Basic
public import Mathlib.Analysis.Normed.Module.Multilinear.Curry
public import Mathlib.Algebra.Order.Antidiag.Prod
public import Mathlib.Topology.Algebra.InfiniteSum.ENNReal
public import Mathlib.Analysis.Normed.Operator.Bilinear
import Mathlib.Data.Nat.Choose.Vandermonde

/-! Formal double power series Σ f(j,k) tʲ sᵏ with coefficients in a normed space, as functions
`ℕ × ℕ → F`: Cauchy products through a bilinear map (`conv`), Cauchy powers through a multilinear
map (`mpow`), formal substitution into a formal multilinear series (`subst`), the formal
derivatives `ds`, `dt` and the formal integral `it` in t. Weighted ℓ¹ norms
`∑' m, w m * ‖f m‖ₑ` (in `ℝ≥0∞`, so no summability side conditions) are submultiplicative for a
submultiplicative weight. The weight `binomWeight a b (j,k) = aʲ bᵏ / C(j+k, j)` is
submultiplicative (Vandermonde) and makes f ↦ ∫₀ᵗ (g · ∂ₛf) bounded with norm a/b: this is the
estimate behind the Cauchy–Kovalevskaya kernel (M324). -/

@[expose] public section

open scoped ENNReal NNReal

namespace QS

namespace DS

open Finset

variable {F G H : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F] [NormedAddCommGroup G]
  [NormedSpace ℝ G] [NormedAddCommGroup H] [NormedSpace ℝ H]

noncomputable section

/-- Cauchy product of two double series through a bilinear map. -/
def conv (β : F →L[ℝ] G →L[ℝ] H) (f : ℕ × ℕ → F) (g : ℕ × ℕ → G) (m : ℕ × ℕ) : H :=
  ∑ p ∈ antidiagonal m, β (f p.1) (g p.2)

/-- The n-th Cauchy power of a double series through an n-linear map. -/
def mpow : (n : ℕ) → ContinuousMultilinearMap ℝ (fun _ : Fin n => F) G → (ℕ × ℕ → F) →
    ℕ × ℕ → G
  | 0, φ, _, m => if m = 0 then φ 0 else 0
  | n + 1, φ, x, m => ∑ p ∈ antidiagonal m, mpow n (φ.curryLeft (x p.1)) x p.2

/-- Formal substitution of a double series x into a formal multilinear series p. The sum is
truncated at the total degree of m, which loses nothing when x has no constant term
(`mpow_eq_zero_of_lt`). -/
def subst (p : FormalMultilinearSeries ℝ F G) (x : ℕ × ℕ → F) (m : ℕ × ℕ) : G :=
  ∑ n ∈ range (m.1 + m.2 + 1), mpow n (p n) x m

/-- Formal derivative in s (the second variable). -/
def ds (f : ℕ × ℕ → F) (m : ℕ × ℕ) : F := ((m.2 + 1 : ℕ) : ℝ) • f (m.1, m.2 + 1)

/-- Formal derivative in t (the first variable). -/
def dt (f : ℕ × ℕ → F) (m : ℕ × ℕ) : F := ((m.1 + 1 : ℕ) : ℝ) • f (m.1 + 1, m.2)

/-- Formal integral from 0 in t. -/
def it (f : ℕ × ℕ → F) : ℕ × ℕ → F
  | (0, _) => 0
  | (j + 1, k) => ((j + 1 : ℕ) : ℝ)⁻¹ • f (j, k)

/-- The sum Σ f(j,k) tʲ sᵏ at z = (t, s) (junk 0 where it does not converge). -/
def eval (f : ℕ × ℕ → F) (z : ℝ × ℝ) : F := ∑' m : ℕ × ℕ, (z.1 ^ m.1 * z.2 ^ m.2) • f m

/-- The weight aʲ bᵏ / C(j+k, j). -/
def binomWeight (a b : ℝ≥0) (m : ℕ × ℕ) : ℝ≥0∞ :=
  ((a ^ m.1 * b ^ m.2 * (((m.1 + m.2).choose m.1 : ℕ) : ℝ≥0)⁻¹ : ℝ≥0) : ℝ≥0∞)

/-- The weighted ℓ¹ norm. -/
def wnorm (w : ℕ × ℕ → ℝ≥0∞) (f : ℕ × ℕ → F) : ℝ≥0∞ := ∑' m, w m * ‖f m‖ₑ

end

theorem tsum_antidiagonal {A : Type*} [AddCommMonoid A] [HasAntidiagonal A]
    (Φ : A → A → ℝ≥0∞) :
    ∑' m, ∑ p ∈ antidiagonal m, Φ p.1 p.2 = ∑' m₁, ∑' m₂, Φ m₁ m₂ := by
  rw [← tsum_prod, ← (HasAntidiagonal.sigmaAntidiagonalEquivProd (A := A)).tsum_eq,
    tsum_sigma']
  refine tsum_congr fun m => ?_
  rw [← Finset.tsum_subtype (antidiagonal m) (fun p => Φ p.1 p.2)]
  rfl

/-- The weighted norm of a Cauchy product. -/
theorem wnorm_conv_le {w : ℕ × ℕ → ℝ≥0∞} (hw : ∀ m₁ m₂, w (m₁ + m₂) ≤ w m₁ * w m₂)
    (β : F →L[ℝ] G →L[ℝ] H) (f : ℕ × ℕ → F) (g : ℕ × ℕ → G) :
    wnorm w (conv β f g) ≤ ‖β‖ₑ * wnorm w f * wnorm w g := by
  unfold wnorm
  calc ∑' m, w m * ‖conv β f g m‖ₑ
      ≤ ∑' m, ∑ p ∈ antidiagonal m, ‖β‖ₑ * (w p.1 * ‖f p.1‖ₑ) * (w p.2 * ‖g p.2‖ₑ) := by
        refine tsum_le_tsum fun m => ?_
        calc w m * ‖conv β f g m‖ₑ
            ≤ w m * ∑ p ∈ antidiagonal m, ‖β (f p.1) (g p.2)‖ₑ := by
              gcongr
              exact eNorm_sum_le _ _
          _ = ∑ p ∈ antidiagonal m, w m * ‖β (f p.1) (g p.2)‖ₑ := Finset.mul_sum _ _ _
          _ ≤ _ := by
              refine Finset.sum_le_sum fun p hp => ?_
              have hm : m = p.1 + p.2 := (mem_antidiagonal.1 hp).symm
              calc w m * ‖β (f p.1) (g p.2)‖ₑ
                  ≤ (w p.1 * w p.2) * (‖β‖ₑ * ‖f p.1‖ₑ * ‖g p.2‖ₑ) := by
                    gcongr
                    · rw [hm]; exact hw _ _
                    · exact β.le_opENorm₂ _ _
                _ = _ := by ring
    _ = ∑' m₁, ∑' m₂, ‖β‖ₑ * (w m₁ * ‖f m₁‖ₑ) * (w m₂ * ‖g m₂‖ₑ) :=
        tsum_antidiagonal (fun m₁ m₂ => ‖β‖ₑ * (w m₁ * ‖f m₁‖ₑ) * (w m₂ * ‖g m₂‖ₑ))
    _ = _ := by
        rw [show (∑' m₁, ∑' m₂, ‖β‖ₑ * (w m₁ * ‖f m₁‖ₑ) * (w m₂ * ‖g m₂‖ₑ)) =
            ∑' m₁, (‖β‖ₑ * (w m₁ * ‖f m₁‖ₑ)) * ∑' m₂, (w m₂ * ‖g m₂‖ₑ) from
          tsum_congr fun m₁ => ENNReal.tsum_mul_left]
        rw [ENNReal.tsum_mul_right, ENNReal.tsum_mul_left]

/-- The weighted norm of a Cauchy power. -/
theorem wnorm_mpow_le {w : ℕ × ℕ → ℝ≥0∞} (hw : ∀ m₁ m₂, w (m₁ + m₂) ≤ w m₁ * w m₂)
    (hw0 : w 0 ≤ 1) (n : ℕ) (φ : ContinuousMultilinearMap ℝ (fun _ : Fin n => F) G)
    (x : ℕ × ℕ → F) : wnorm w (mpow n φ x) ≤ ‖φ‖ₑ * wnorm w x ^ n := by
  induction n with
  | zero =>
    unfold wnorm
    rw [tsum_eq_single 0 (fun m hm => by simp [mpow, hm])]
    simp only [mpow, ↓reduceIte, pow_zero, mul_one]
    have h1 : ‖φ 0‖ₑ ≤ ‖φ‖ₑ := by
      have := φ.le_opNNNorm 0
      simp only [Finset.univ_eq_empty, Finset.prod_empty, mul_one] at this
      exact ENNReal.coe_le_coe.2 this
    calc w 0 * ‖φ 0‖ₑ ≤ 1 * ‖φ‖ₑ := by gcongr
      _ = ‖φ‖ₑ := one_mul _
  | succ n ih =>
    unfold wnorm at ih ⊢
    calc ∑' m, w m * ‖mpow (n + 1) φ x m‖ₑ
        ≤ ∑' m, ∑ p ∈ antidiagonal m,
            w p.1 * (w p.2 * ‖mpow n (φ.curryLeft (x p.1)) x p.2‖ₑ) := by
          refine tsum_le_tsum fun m => ?_
          calc w m * ‖mpow (n + 1) φ x m‖ₑ
              ≤ w m * ∑ p ∈ antidiagonal m, ‖mpow n (φ.curryLeft (x p.1)) x p.2‖ₑ := by
                gcongr
                exact eNorm_sum_le _ _
            _ = ∑ p ∈ antidiagonal m, w m * ‖mpow n (φ.curryLeft (x p.1)) x p.2‖ₑ :=
                Finset.mul_sum _ _ _
            _ ≤ _ := by
                refine Finset.sum_le_sum fun p hp => ?_
                have hm : m = p.1 + p.2 := (mem_antidiagonal.1 hp).symm
                calc w m * ‖mpow n (φ.curryLeft (x p.1)) x p.2‖ₑ
                    ≤ (w p.1 * w p.2) * ‖mpow n (φ.curryLeft (x p.1)) x p.2‖ₑ := by
                      gcongr
                      rw [hm]; exact hw _ _
                  _ = _ := by ring
      _ = ∑' m₁, ∑' m₂, w m₁ * (w m₂ * ‖mpow n (φ.curryLeft (x m₁)) x m₂‖ₑ) :=
          tsum_antidiagonal (fun m₁ m₂ => w m₁ * (w m₂ * ‖mpow n (φ.curryLeft (x m₁)) x m₂‖ₑ))
      _ = ∑' m₁, w m₁ * ∑' m₂, w m₂ * ‖mpow n (φ.curryLeft (x m₁)) x m₂‖ₑ := by
          simp_rw [ENNReal.tsum_mul_left]
      _ ≤ ∑' m₁, w m₁ * (‖φ‖ₑ * ‖x m₁‖ₑ * (∑' m, w m * ‖x m‖ₑ) ^ n) := by
          refine tsum_le_tsum fun m₁ => ?_
          gcongr
          refine (ih _).trans ?_
          gcongr
          refine (φ.curryLeft.le_opENorm (x m₁)).trans ?_
          gcongr
          rw [eNorm_eq_nnNorm, eNorm_eq_nnNorm, ENNReal.coe_le_coe, ← NNReal.coe_le_coe,
            coe_nnNorm, coe_nnNorm, ContinuousMultilinearMap.curryLeft_norm]
      _ = ‖φ‖ₑ * (∑' m, w m * ‖x m‖ₑ) ^ (n + 1) := by
          simp_rw [show ∀ m₁, w m₁ * (‖φ‖ₑ * ‖x m₁‖ₑ * (∑' m, w m * ‖x m‖ₑ) ^ n) =
            (‖φ‖ₑ * (∑' m, w m * ‖x m‖ₑ) ^ n) * (w m₁ * ‖x m₁‖ₑ) from fun m₁ => by ring]
          rw [ENNReal.tsum_mul_left]
          ring

/-- The weighted norm of a formal substitution. -/
theorem wnorm_subst_le {w : ℕ × ℕ → ℝ≥0∞} (hw : ∀ m₁ m₂, w (m₁ + m₂) ≤ w m₁ * w m₂)
    (hw0 : w 0 ≤ 1) (p : FormalMultilinearSeries ℝ F G) (x : ℕ × ℕ → F) :
    wnorm w (subst p x) ≤ ∑' n, ‖p n‖ₑ * wnorm w x ^ n := by
  calc wnorm w (subst p x) ≤ ∑' m, ∑' n, w m * ‖mpow n (p n) x m‖ₑ := by
        refine tsum_le_tsum fun m => ?_
        calc w m * ‖subst p x m‖ₑ
            ≤ w m * ∑ n ∈ range (m.1 + m.2 + 1), ‖mpow n (p n) x m‖ₑ := by
              gcongr
              exact eNorm_sum_le _ _
          _ ≤ w m * ∑' n, ‖mpow n (p n) x m‖ₑ := by
              gcongr
              exact sum_le_tsum _
          _ = _ := ENNReal.tsum_mul_left.symm
    _ = ∑' n, wnorm w (mpow n (p n) x) := tsum_comm
    _ ≤ _ := tsum_le_tsum fun n => wnorm_mpow_le hw hw0 n (p n) x

/-- Two double series agree on the rows j < n. -/
def AgreeBelow (n : ℕ) (f g : ℕ × ℕ → F) : Prop := ∀ m : ℕ × ℕ, m.1 < n → f m = g m

private theorem fst_le_of_mem {m : ℕ × ℕ} {p : (ℕ × ℕ) × (ℕ × ℕ)} (hp : p ∈ antidiagonal m) :
    p.1.1 ≤ m.1 ∧ p.2.1 ≤ m.1 := by
  have h := congrArg Prod.fst (mem_antidiagonal.1 hp)
  simp only [Prod.fst_add] at h
  omega

theorem AgreeBelow.conv {n : ℕ} {β : F →L[ℝ] G →L[ℝ] H} {f f' : ℕ × ℕ → F} {g g' : ℕ × ℕ → G}
    (hf : AgreeBelow n f f') (hg : AgreeBelow n g g') :
    AgreeBelow n (conv β f g) (conv β f' g') := fun m hm => by
  unfold DS.conv
  refine Finset.sum_congr rfl fun p hp => ?_
  have h := fst_le_of_mem hp
  rw [hf p.1 (by omega), hg p.2 (by omega)]

theorem AgreeBelow.mpow {n : ℕ} {x x' : ℕ × ℕ → F} (hx : AgreeBelow n x x') (d : ℕ)
    (φ : ContinuousMultilinearMap ℝ (fun _ : Fin d => F) G) :
    AgreeBelow n (mpow d φ x) (mpow d φ x') := by
  induction d with
  | zero => intro m _; rfl
  | succ d ih =>
    intro m hm
    simp only [DS.mpow]
    refine Finset.sum_congr rfl fun p hp => ?_
    have h := fst_le_of_mem hp
    rw [hx p.1 (by omega), ih _ p.2 (by omega)]

theorem AgreeBelow.subst {n : ℕ} {x x' : ℕ × ℕ → F} (hx : AgreeBelow n x x')
    (p : FormalMultilinearSeries ℝ F G) : AgreeBelow n (subst p x) (subst p x') := fun m hm => by
  unfold DS.subst
  exact Finset.sum_congr rfl fun d _ => hx.mpow d (p d) m hm

theorem AgreeBelow.ds {n : ℕ} {f f' : ℕ × ℕ → F} (hf : AgreeBelow n f f') :
    AgreeBelow n (ds f) (ds f') := fun m hm => by
  unfold DS.ds
  rw [hf (m.1, m.2 + 1) hm]

theorem AgreeBelow.add {n : ℕ} {f f' g g' : ℕ × ℕ → F} (hf : AgreeBelow n f f')
    (hg : AgreeBelow n g g') : AgreeBelow n (f + g) (f' + g') := fun m hm => by
  simp only [Pi.add_apply, hf m hm, hg m hm]

theorem AgreeBelow.it {n : ℕ} {f f' : ℕ × ℕ → F} (hf : AgreeBelow n f f') :
    AgreeBelow (n + 1) (it f) (it f') := by
  rintro ⟨_ | j, k⟩ hm
  · rfl
  · simp only [DS.it]
    rw [hf (j, k) (by simp only at hm ⊢; omega)]

theorem dt_it (f : ℕ × ℕ → F) : dt (it f) = f := by
  funext m
  obtain ⟨j, k⟩ := m
  simp only [DS.dt, DS.it, smul_smul]
  rw [mul_inv_cancel₀ (by positivity), one_smul]

theorem it_zero (f : ℕ × ℕ → F) (k : ℕ) : it f (0, k) = 0 := rfl

theorem it_add (f g : ℕ × ℕ → F) : it (f + g) = it f + it g := by
  funext m
  obtain ⟨_ | j, k⟩ := m
  · simp [DS.it]
  · simp [DS.it, smul_add]

/-- A series agreeing below every row with members of a bounded family is bounded. -/
theorem wnorm_le_of_agreeBelow {w : ℕ × ℕ → ℝ≥0∞} {V : ℕ × ℕ → F} {U : ℕ → ℕ × ℕ → F}
    (hU : ∀ n, AgreeBelow n V (U n)) {c : ℝ≥0∞} (hc : ∀ n, wnorm w (U n) ≤ c) :
    wnorm w V ≤ c := by
  unfold wnorm
  rw [tsum_eq_iSup_sum]
  refine iSup_le fun S => ?_
  set N := S.sup (fun m => m.1) + 1
  calc ∑ m ∈ S, w m * ‖V m‖ₑ = ∑ m ∈ S, w m * ‖U N m‖ₑ := by
        refine Finset.sum_congr rfl fun m hm => ?_
        rw [hU N m (Nat.lt_succ_of_le (Finset.le_sup (f := fun m : ℕ × ℕ => m.1) hm))]
    _ ≤ ∑' m, w m * ‖U N m‖ₑ := sum_le_tsum _
    _ ≤ c := hc N

theorem binomWeight_zero (a b : ℝ≥0) : binomWeight a b 0 = 1 := by
  simp [binomWeight]

theorem binomWeight_mul (a b : ℝ≥0) (m₁ m₂ : ℕ × ℕ) :
    binomWeight a b (m₁ + m₂) ≤ binomWeight a b m₁ * binomWeight a b m₂ := by
  unfold binomWeight
  rw [← ENNReal.coe_mul, ENNReal.coe_le_coe]
  obtain ⟨j₁, k₁⟩ := m₁
  obtain ⟨j₂, k₂⟩ := m₂
  simp only [Prod.mk_add_mk]
  have hc : (j₁ + k₁).choose j₁ * (j₂ + k₂).choose j₂ ≤
      (j₁ + j₂ + (k₁ + k₂)).choose (j₁ + j₂) := by
    rw [show j₁ + j₂ + (k₁ + k₂) = (j₁ + k₁) + (j₂ + k₂) by ring,
      Nat.add_choose_eq (j₁ + k₁) (j₂ + k₂) (j₁ + j₂)]
    exact Finset.single_le_sum
      (f := fun ij : ℕ × ℕ => (j₁ + k₁).choose ij.1 * (j₂ + k₂).choose ij.2)
      (s := antidiagonal (j₁ + j₂)) (fun _ _ => Nat.zero_le _) (a := (j₁, j₂))
      (mem_antidiagonal.2 rfl)
  have h1 : 0 < (j₁ + k₁).choose j₁ := Nat.choose_pos (by omega)
  have h2 : 0 < (j₂ + k₂).choose j₂ := Nat.choose_pos (by omega)
  have hinv : (((j₁ + j₂ + (k₁ + k₂)).choose (j₁ + j₂) : ℕ) : ℝ≥0)⁻¹ ≤
      (((j₁ + k₁).choose j₁ : ℕ) : ℝ≥0)⁻¹ * (((j₂ + k₂).choose j₂ : ℕ) : ℝ≥0)⁻¹ := by
    rw [← mul_inv]
    apply inv_anti₀
    · exact mul_pos (by exact_mod_cast h1) (by exact_mod_cast h2)
    · exact_mod_cast hc
  calc a ^ (j₁ + j₂) * b ^ (k₁ + k₂) * (((j₁ + j₂ + (k₁ + k₂)).choose (j₁ + j₂) : ℕ) : ℝ≥0)⁻¹
      ≤ a ^ (j₁ + j₂) * b ^ (k₁ + k₂) * ((((j₁ + k₁).choose j₁ : ℕ) : ℝ≥0)⁻¹ *
          (((j₂ + k₂).choose j₂ : ℕ) : ℝ≥0)⁻¹) := by gcongr
    _ = _ := by ring

/-- The binomial weight dominates the isotropic weight of half the radius a ≤ b. -/
theorem pow_le_binomWeight {a b : ℝ≥0} (hab : a ≤ b) (m : ℕ × ℕ) :
    (((a / 2 : ℝ≥0) : ℝ≥0∞)) ^ (m.1 + m.2) ≤ binomWeight a b m := by
  unfold binomWeight
  rw [← ENNReal.coe_pow, ENNReal.coe_le_coe]
  obtain ⟨j, k⟩ := m
  simp only
  have hC : 0 < (j + k).choose j := Nat.choose_pos (by omega)
  have hC2 : (((j + k).choose j : ℕ) : ℝ≥0) ≤ 2 ^ (j + k) := by
    exact_mod_cast Nat.choose_le_two_pow (j + k) j
  rw [div_pow, div_eq_mul_inv, pow_add]
  calc a ^ j * a ^ k * (2 ^ (j + k))⁻¹ ≤ a ^ j * b ^ k * (((j + k).choose j : ℕ) : ℝ≥0)⁻¹ := by
        gcongr

end DS

end QS
