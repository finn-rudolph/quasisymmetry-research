module

public import QS.Lib.TaylorFieldLaurent
public import Mathlib.Algebra.MvPolynomial.Eval
import Mathlib.Algebra.MvPolynomial.Basic
import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-!
# Real positivity arguments for Taylor series (field library, lane M207)

Real data have real Taylor series; the complex field `ℂ⸨X⸩` receives them through
`realToLaurent`. Two facts used at real centers before any comparison at complex places:

* `sq_add_sq_eq_zero`: in `ℝ⟦X⟧` a vanishing sum of two squares forces both to vanish, by the
  first nonzero coefficient (X162/fields §1: the norm `p² + Y_c²` is nonzero in the field unless
  `p = Y_c = 0`); `realToLaurent_sq_add_sq_ne_zero` is the field form.
* `exists_real_relation`: a nonzero complex polynomial relation between real series gives a
  nonzero real one, by real and imaginary parts and conjugation (X156/rigidity §3, last step).
-/

@[expose] public section

namespace QS.TaylorField

open PowerSeries LaurentSeries

/-- The coefficient `2n` of a square whose coefficients below `n` vanish. -/
theorem coeff_two_mul_sq {R : Type*} [CommRing R] {φ : R⟦X⟧} {n : ℕ}
    (hφ : ∀ i < n, coeff i φ = 0) : coeff (2 * n) (φ ^ 2) = coeff n φ ^ 2 := by
  rw [sq, coeff_mul, Finset.sum_eq_single (n, n)]
  · ring
  · intro b hb hbne
    rw [Finset.HasAntidiagonal.mem_antidiagonal] at hb
    rcases lt_or_ge b.1 n with h1 | h1
    · rw [hφ _ h1, zero_mul]
    · have h2 : b.2 < n := by
        by_contra h2
        apply hbne
        ext <;> simp <;> lia
      rw [hφ _ h2, mul_zero]
  · intro hn
    exfalso
    apply hn
    rw [Finset.HasAntidiagonal.mem_antidiagonal]
    ring

/-- A vanishing sum of two squares of real power series. -/
theorem sq_add_sq_eq_zero {p q : ℝ⟦X⟧} (h : p ^ 2 + q ^ 2 = 0) : p = 0 ∧ q = 0 := by
  classical
  by_contra hne
  have hex : ∃ n, coeff n p ≠ 0 ∨ coeff n q ≠ 0 := by
    by_contra hall
    push Not at hall
    exact hne ⟨PowerSeries.ext fun n => by simpa using (hall n).1,
      PowerSeries.ext fun n => by simpa using (hall n).2⟩
  have hmin : ∀ i < Nat.find hex, coeff i p = 0 ∧ coeff i q = 0 := by
    intro i hi
    have := Nat.find_min hex hi
    push Not at this
    exact this
  have hc := congrArg (coeff (2 * Nat.find hex)) h
  rw [map_add, coeff_two_mul_sq fun i hi => (hmin i hi).1,
    coeff_two_mul_sq fun i hi => (hmin i hi).2, map_zero] at hc
  have h0 := (add_eq_zero_iff_of_nonneg (sq_nonneg _) (sq_nonneg _)).mp hc
  rcases Nat.find_spec hex with hp | hq
  · exact hp (pow_eq_zero_iff two_ne_zero |>.mp h0.1)
  · exact hq (pow_eq_zero_iff two_ne_zero |>.mp h0.2)

/-- The field form: for real series not both zero, `P² + Q² ≠ 0` in `ℂ⸨X⸩`. -/
theorem realToLaurent_sq_add_sq_ne_zero {p q : ℝ⟦X⟧} (h : ¬(p = 0 ∧ q = 0)) :
    realToLaurent p ^ 2 + realToLaurent q ^ 2 ≠ 0 := by
  intro h'
  apply h
  apply sq_add_sq_eq_zero
  apply realToLaurent_injective
  rw [map_add, map_pow, map_pow, h', map_zero]

/-! ### Complex relations between real series -/

variable {σ : Type*}

/-- Coefficientwise real part of a complex polynomial. -/
noncomputable def rePoly (q : MvPolynomial σ ℂ) : MvPolynomial σ ℝ :=
  AddMonoidAlgebra.ofCoeff (Finsupp.mapRange Complex.re Complex.zero_re q.coeff)

/-- Coefficientwise imaginary part of a complex polynomial. -/
noncomputable def imPoly (q : MvPolynomial σ ℂ) : MvPolynomial σ ℝ :=
  AddMonoidAlgebra.ofCoeff (Finsupp.mapRange Complex.im Complex.zero_im q.coeff)

theorem coeff_rePoly (q : MvPolynomial σ ℂ) (d : σ →₀ ℕ) :
    (rePoly q).coeff d = (q.coeff d).re := rfl

theorem coeff_imPoly (q : MvPolynomial σ ℂ) (d : σ →₀ ℕ) :
    (imPoly q).coeff d = (q.coeff d).im := rfl

theorem rePoly_add_imPoly (q : MvPolynomial σ ℂ) :
    MvPolynomial.map Complex.ofRealHom (rePoly q) +
      MvPolynomial.C Complex.I * MvPolynomial.map Complex.ofRealHom (imPoly q) = q := by
  refine MvPolynomial.ext _ _ fun d => ?_
  rw [AddMonoidAlgebra.coeff_add, Finsupp.add_apply, MvPolynomial.coeff_C_mul,
    MvPolynomial.coeff_map, MvPolynomial.coeff_map, coeff_rePoly, coeff_imPoly]
  simp only [Complex.ofRealHom_eq_coe]
  rw [mul_comm]
  exact Complex.re_add_im _

theorem ne_zero_of_rePoly_imPoly {q : MvPolynomial σ ℂ} (hq : q ≠ 0) :
    rePoly q ≠ 0 ∨ imPoly q ≠ 0 := by
  by_contra h
  push Not at h
  apply hq
  rw [← rePoly_add_imPoly q, h.1, h.2]
  simp

/-- Evaluation of a real polynomial at real series, pushed to `ℂ⸨X⸩`. -/
theorem realToLaurent_eval₂ (q : MvPolynomial σ ℝ) (a : σ → ℝ⟦X⟧) :
    realToLaurent (MvPolynomial.eval₂ PowerSeries.C a q) =
      MvPolynomial.eval₂ HahnSeries.C (fun i => realToLaurent (a i))
        (MvPolynomial.map Complex.ofRealHom q) := by
  rw [MvPolynomial.hom_eval₂, MvPolynomial.eval₂_map]
  congr 1
  ext r n
  simp [realToLaurent_apply]

/-- A nonzero complex polynomial relation between real series in `ℂ⸨X⸩` gives a nonzero real
relation in `ℝ⟦X⟧`. -/
theorem exists_real_relation {q : MvPolynomial σ ℂ} (hq : q ≠ 0) {a : σ → ℝ⟦X⟧}
    (h : MvPolynomial.eval₂ HahnSeries.C (fun i => realToLaurent (a i)) q = 0) :
    ∃ q' : MvPolynomial σ ℝ, q' ≠ 0 ∧ MvPolynomial.eval₂ PowerSeries.C a q' = 0 := by
  set A := MvPolynomial.eval₂ PowerSeries.C a (rePoly q)
  set B := MvPolynomial.eval₂ PowerSeries.C a (imPoly q)
  have hsplit : realToLaurent A + HahnSeries.C Complex.I * realToLaurent B = 0 := by
    rw [← h, ← rePoly_add_imPoly q, MvPolynomial.eval₂_add, MvPolynomial.eval₂_mul,
      MvPolynomial.eval₂_C, realToLaurent_eval₂, realToLaurent_eval₂]
  have hconj : realToLaurent A - HahnSeries.C Complex.I * realToLaurent B = 0 := by
    have := congrArg laurentConj hsplit
    rw [map_add, map_mul, laurentConj_realToLaurent, laurentConj_realToLaurent, map_zero] at this
    have hI : laurentConj (HahnSeries.C Complex.I) = -HahnSeries.C Complex.I := by
      ext n
      simp only [coeff_laurentMap, HahnSeries.C_apply, HahnSeries.coeff_single,
        HahnSeries.coeff_neg]
      split_ifs <;> simp
    rw [hI] at this
    linear_combination this
  have hI0 : (HahnSeries.C Complex.I : ℂ⸨X⸩) ≠ 0 := HahnSeries.C_ne_zero Complex.I_ne_zero
  have h20 : (2 : ℂ⸨X⸩) ≠ 0 := by
    rw [show (2 : ℂ⸨X⸩) = HahnSeries.C 2 from (map_ofNat HahnSeries.C 2).symm]
    exact HahnSeries.C_ne_zero two_ne_zero
  have hA : realToLaurent A = 0 := by
    have h2 : (2 : ℂ⸨X⸩) * realToLaurent A = 0 := by linear_combination hsplit + hconj
    exact (mul_eq_zero.mp h2).resolve_left h20
  have hB : realToLaurent B = 0 := by
    have h2 : (2 * HahnSeries.C Complex.I : ℂ⸨X⸩) * realToLaurent B = 0 := by
      linear_combination hsplit - hconj
    exact (mul_eq_zero.mp h2).resolve_left (mul_ne_zero h20 hI0)
  rcases ne_zero_of_rePoly_imPoly hq with hre | him
  · exact ⟨rePoly q, hre, realToLaurent_injective (by rw [hA, map_zero])⟩
  · exact ⟨imPoly q, him, realToLaurent_injective (by rw [hB, map_zero])⟩

end QS.TaylorField
