module

public import QS.Defs.TStarGradings
public import QS.Defs.CertChart
import QS.Lib.CertChart
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.FinCases

/-! Specialization of the universal Laurent rows commutes with cancellation of
inverse letters, with the derivation, and with iteration of charged derivatives. -/

public section
namespace QS.TStar.Grading

open MvPolynomial

private theorem cancel_inverse_powers {A : Type*} [CommMonoid A] (x y : A)
    (h : x*y = 1) (m n : ℕ) :
    x^(m-n) * y^(n-m) = x^m * y^n := by
  have hm : m - n + min m n = m := by omega
  have hn : n - m + min m n = n := by omega
  calc
    _ = x^(m-n) * y^(n-m) * (x*y)^min m n := by simp [h]
    _ = (x^(m-n) * x^min m n) * (y^(n-m) * y^min m n) := by rw [mul_pow]; ac_rfl
    _ = _ := by rw [← pow_add, ← pow_add, hm, hn]

private theorem prod_letters {A : Type*} [CommMonoid A] (f : Fin 24 → A) :
    (∏ i, f i) =
      (∏ j : Fin 3, f ((j.castAdd 4).castAdd 17) * f (Fin.natAdd 7 (j.castAdd 14))) *
      (∏ j : Fin 4, f ((Fin.natAdd 3 j).castAdd 17)) *
      ∏ j : Fin 14, f (Fin.natAdd 7 (Fin.natAdd 3 j)) := by
  rw [Fin.prod_univ_add (a := 7) (b := 17), Fin.prod_univ_add (a := 3) (b := 4),
    Fin.prod_univ_add (a := 3) (b := 14), Finset.prod_mul_distrib]
  ac_rfl

/-- Normalizing opposite exponents preserves evaluation wherever the inverse relations hold. -/
theorem aeval_laurentNormal {A : Type*} [CommRing A] [Algebra ℚ A]
    (v : Fin 24 → A) (hv : ∀ j : Fin 3,
      v ((j.castAdd 4).castAdd 17) * v (Fin.natAdd 7 (j.castAdd 14)) = 1) (p : Universal) :
    aeval v (laurentNormal p) = aeval v p := by
  classical
  conv_rhs => rw [p.as_sum]
  simp only [laurentNormal, map_sum]
  apply Finset.sum_congr rfl
  intro m _
  simp only [aeval_monomial]
  congr 1
  rw [Finsupp.prod_fintype _ _ (fun _ => pow_zero _),
    Finsupp.prod_fintype _ _ (fun _ => pow_zero _), prod_letters, prod_letters (fun i => v i ^ m i)]
  congr 1
  · congr 1
    · apply Finset.prod_congr rfl
      intro j _
      fin_cases j <;> exact cancel_inverse_powers _ _ (hv _) _ _
@[expose] noncomputable def chartSpecialization (k : Constants ℂ) : Universal →ₐ[ℚ] ChartRing :=
  aeval (Cert.chartSymbols k)

private theorem chartSpecialization_letter (k : Constants ℂ) (i : Fin 24) :
    chartSpecialization k (letter i) = Cert.chartSymbols k i := aeval_X _ _

private theorem chartSpecialization_normal (k : Constants ℂ) (p : Universal) :
    chartSpecialization k (laurentNormal p) = chartSpecialization k p := by
  apply aeval_laurentNormal
  intro j
  fin_cases j
  · exact Cert.coord_t_mul_inv
  · exact Cert.coord_c_mul_inv
  · exact Cert.coord_d_mul_inv

theorem chartSpecialization_table (k : Constants ℂ) (T : TermTable) :
    chartSpecialization k (T.eval letter) = proj (specialize k T) := by
  rw [Cert.proj_specialize, TermTable.eval, map_mul, AlgHom.commutes]
  rw [show chartSpecialization k (T.numerator letter) = _ from
    Cert.numerator_map (chartSpecialization k).toRingHom T letter]
  congr 2
  funext i
  exact aeval_X _ _

private theorem chartSpecialization_derivative_letter (k : Constants ℂ) (i : Fin 24) :
    chartSpecialization k (universalD (letter i)) = D k (chartSpecialization k (letter i)) := by
  have h (j : Coord) : chartSpecialization k (universalField j) = proj (field k j) :=
    chartSpecialization_table k _
  have hd (j : Coord) : D k (coord j) = proj (field k j) := chartDerivation_coord _ j
  have hi (j : Fin 3) : D k (proj (xi j)) =
      -(proj (xi j))^2 * proj (field k (position j)) := by
    simp [D, chartDerivation_proj, polyDerivation, xi]
    ring
  rw [show ∀ i, chartSpecialization k (letter i) = Cert.chartSymbols k i from fun i => aeval_X _ _]
  unfold universalD letter
  rw [mkDerivation_X]
  split_ifs with h₇ h₁₀
  · let j : Coord := ![Coord.t, .c, .d, .a, .u, .v, .eta] ⟨i, h₇⟩
    have he : Cert.chartSymbols k i = coord j := by
      fin_cases i <;> first | exact False.elim (of_decide_eq_false rfl h₇) | rfl
    exact (h j).trans (he ▸ (hd j).symm)
  · let j : Fin 3 := ⟨i.val - 7, by omega⟩
    have he : Cert.chartSymbols k i = proj (xi j) := by
      fin_cases i <;> first | exact False.elim (h₇ (by decide)) | exact False.elim (of_decide_eq_false rfl h₁₀) | rfl
    change chartSpecialization k (-(letter i)^2 * universalField (position j)) = _
    rw [map_mul, map_neg, map_pow, h, show chartSpecialization k (letter i) = _ from
      aeval_X (Cert.chartSymbols k) i, he, hi]
  · have hconst : ∃ z : ℂ, Cert.chartSymbols k i = algebraMap ℂ ChartRing z := by
      fin_cases i <;> first | exact False.elim (h₁₀ (by decide)) | exact ⟨_, rfl⟩
    obtain ⟨z, hz⟩ := hconst
    rw [map_zero, hz, Derivation.map_algebraMap]

theorem chartSpecialization_universalD (k : Constants ℂ) (p : Universal) :
    chartSpecialization k (universalD p) = D k (chartSpecialization k p) := by
  induction p using MvPolynomial.induction_on with
  | C c =>
    rw [← MvPolynomial.algebraMap_eq, Derivation.map_algebraMap, map_zero, AlgHom.commutes]
    rw [IsScalarTower.algebraMap_apply ℚ ℂ ChartRing, Derivation.map_algebraMap]
  | add p q hp hq => simp only [map_add, hp, hq]
  | mul_X p i hp =>
    simp only [Derivation.leibniz, smul_eq_mul, map_add, map_mul, hp]
    rw [show chartSpecialization k (universalD (X i)) = _ from chartSpecialization_derivative_letter k i]

/-- Rows 0–8 specialize to the frozen charged derivatives in their original order. -/
theorem chartSpecialization_nineRow (k : Constants ℂ) (i : Fin 9) :
    chartSpecialization k (universalRow (nineIndex i)) = chargedRow k i := by
  let b : Fin 3 := ⟨i.val / 3, by omega⟩
  let m : ℤ := ![0, 1, -1] b
  have hb : (seedIndex (nineIndex i)).val < 4 := by dsimp [seedIndex, nineIndex]; omega
  have hm : seedCharge (seedIndex (nineIndex i)) = m := by fin_cases i <;> rfl
  let F := chartSpecialization k
  let du := fun f : Universal => universalD f + (m : Universal) * (letter 3 - 2 * letter 1) * f
  let dc := fun f : ChartRing => D k f + (m : ChartRing) * (coord .a - 2 * coord .c) * f
  have hcomm : Function.Semiconj F du dc := by
    intro f
    simp only [du, dc, F, map_add, map_mul, map_intCast, map_sub, map_ofNat,
      chartSpecialization_universalD, chartSpecialization_letter]
    rfl
  unfold universalRow
  rw [chartSpecialization_normal, hm, universalSeed, dif_pos hb]
  change F (du^[i.val % 3] ((rowTable b.castSucc).eval letter)) = dc^[i.val % 3] (row k b.castSucc)
  rw [hcomm.iterate_right (i.val % 3) _, show F ((rowTable b.castSucc).eval letter) = row k b.castSucc from
    chartSpecialization_table k _]

end QS.TStar.Grading
