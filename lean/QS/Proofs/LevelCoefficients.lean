module

public import QS.Defs.Levels
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-! A level increment only tests the new homogeneous coefficients. Since the fibre functions
are real, the pure antiholomorphic coefficient also decides its holomorphic partner. -/

public section

namespace QS

open scoped ComplexConjugate

theorem conj_taylorCoeff (f : ℝ × ℝ → ℝ) (a b : ℕ) : conj (taylorCoeff f a b) = taylorCoeff f b a := by
  unfold taylorCoeff
  rw [map_div₀]
  simp only [map_mul, map_sum, map_pow, map_natCast, map_ofNat, map_neg, Complex.conj_I,
    neg_neg, Complex.conj_ofReal]
  congr 1
  · rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro q hq
    apply Finset.sum_congr rfl
    intro p hp
    rw [Nat.add_comm p.1 q.1, Nat.add_comm p.2 q.2]
    ring
  · rw [Nat.add_comm a b]
    ring

theorem conj_fibreCoeff (f : E3 → ℝ) (σ e₁ e₂ : ℝ → E3) (s : ℝ) (a b : ℕ) :
    conj (fibreCoeff f σ e₁ e₂ s a b) = fibreCoeff f σ e₁ e₂ s b a :=
  conj_taylorCoeff _ _ _

theorem IsLevel.mono {n m : ℕ} (hn : m ≤ n) {B : E3 → E3} {σ e₁ e₂ : ℝ → E3}
    {h w : ℝ × ℝ → ℝ} {I : Set ℝ} (hl : IsLevel n B σ e₁ e₂ h w I) : IsLevel m B σ e₁ e₂ h w I := by
  intro s hs
  exact ⟨fun a b hab => (hl s hs).1 a b (hab.trans hn), fun a b hab => (hl s hs).2 a b (hab.trans hn)⟩

theorem isLevel_next_iff {n : ℕ} {B : E3 → E3} {σ e₁ e₂ : ℝ → E3} {h w : ℝ × ℝ → ℝ} {I : Set ℝ}
    (hl : IsLevel (n + 1) B σ e₁ e₂ h w I) :
    IsLevel (n + 2) B σ e₁ e₂ h w I ↔ ∀ s ∈ I,
      (∀ a b, a + b = n + 1 → fibreCoeff (residualH B h) σ e₁ e₂ s a b = 0) ∧
      (∀ a b, a + b = n → fibreCoeff (residualW B w) σ e₁ e₂ s a b = 0) := by
  constructor
  · intro hn s hs
    exact ⟨fun a b hab => (hn s hs).1 a b (by omega), fun a b hab => (hn s hs).2 a b (by omega)⟩
  · intro hn s hs
    constructor <;> intro a b hab
    · by_cases eq : a + b = n + 1
      · exact (hn s hs).1 a b eq
      · exact (hl s hs).1 a b (by omega)
    · by_cases eq : a + b = n
      · exact (hn s hs).2 a b eq
      · exact (hl s hs).2 a b (by omega)

end QS
