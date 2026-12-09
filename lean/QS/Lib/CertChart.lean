module

public import QS.Defs.CertChart
public import QS.Defs.CertTable
public import QS.Defs.TStarSystem
public import QS.Lib.CertTable
import Mathlib.Tactic

/-! The certificate format at X91's chart: the chart values `chartVal k` and letter values `chartSymbols k`
agree under X91's alphabet, a table's packed copy evaluates to its numerator times a monomial, and
`proj (specialize k T)` is the table's scale times its numerator at `chartSymbols k`. This is what turns a
kernel-checked certificate into a statement in `ChartRing` (`QS/Proofs/CertA1.lean` is the example). -/

public section

namespace QS.Cert

open TStar

/-! ### The chart ring -/

theorem coord_mul_inv (i : Fin 3) : coord (position i) * proj (xi i) = 1 := by
  have h : proj (x (position i) * xi i - 1) = 0 := by
    rw [proj, Ideal.Quotient.mkₐ_eq_mk, Ideal.Quotient.eq_zero_iff_mem]
    exact Ideal.subset_span ⟨i, rfl⟩
  rw [map_sub, map_mul, map_one, sub_eq_zero] at h
  exact h

theorem coord_t_mul_inv : coord .t * proj (xi 0) = 1 := coord_mul_inv 0
theorem coord_c_mul_inv : coord .c * proj (xi 1) = 1 := coord_mul_inv 1
theorem coord_d_mul_inv : coord .d * proj (xi 2) = 1 := coord_mul_inv 2

theorem isUnit_coord_t : IsUnit (coord .t) := IsUnit.of_mul_eq_one _ coord_t_mul_inv
theorem isUnit_coord_c : IsUnit (coord .c) := IsUnit.of_mul_eq_one _ coord_c_mul_inv
theorem isUnit_coord_d : IsUnit (coord .d) := IsUnit.of_mul_eq_one _ coord_d_mul_inv

/-! ### Letters and variables agree under X91's alphabet -/

theorem chart_pos (k : Constants ℂ) (l : Fin 24) (j : ℕ) (h : x91Alph[(l : ℕ)]? = some (j, false)) :
    chartSymbols k l = chartVal k j := by
  fin_cases l <;> simp [x91Alph] at h <;> subst h <;> simp [chartSymbols, symbols, chartVal]

theorem chart_neg (k : Constants ℂ) (l : Fin 24) (j : ℕ) (h : x91Alph[(l : ℕ)]? = some (j, true)) :
    chartVal k j * chartSymbols k l = 1 := by
  fin_cases l <;> simp [x91Alph] at h <;> subst h <;> simp [chartSymbols, symbols, chartVal] <;>
    first | exact coord_t_mul_inv | exact coord_c_mul_inv | exact coord_d_mul_inv

/-- **The bridge at the chart.** A table whose packed copy passes `checkTable` with X91's alphabet. -/
theorem chart_table (k : Constants ℂ) {s : ℕ} {c : ℤ} {T : TermTable} {P : CPoly}
    (h : checkTable x91Alph s c T P = true) :
    eval (chartVal k) P = (c : ChartRing) * mono (chartVal k) s * T.numerator (chartSymbols k) :=
  checkTable_sound x91Alph s c T P h (chartVal k) (chartSymbols k) (chart_pos k) (chart_neg k)

/-! ### Tables in the chart ring -/

theorem numerator_map {A B : Type*} [CommRing A] [CommRing B] (f : A →+* B) (T : TermTable)
    (z : Fin 24 → A) : f (T.numerator z) = T.numerator (f ∘ z) := by
  unfold TermTable.numerator
  simp [map_list_sum, map_list_prod, List.map_map, Function.comp_def]

theorem proj_symbols (k : Constants ℂ) :
    (proj : Poly →+* ChartRing) ∘ symbols (x .t) (x .c) (x .d) (x .a) (x .u) (x .v) (x .eta)
      (xi 0) (xi 1) (xi 2) MvPolynomial.C k = chartSymbols k := by
  funext l
  fin_cases l <;> simp [chartSymbols, symbols, coord, ← MvPolynomial.algebraMap_eq]

theorem proj_specialize (k : Constants ℂ) (T : TermTable) :
    proj (specialize k T) = algebraMap ℚ ChartRing T.scale * T.numerator (chartSymbols k) := by
  unfold specialize TermTable.eval
  rw [map_mul, ← proj_symbols k, ← numerator_map]
  congr 1

/-- The numerator of a table of scale `1 / s` is `s` times its value in the chart ring. -/
theorem numerator_eq (k : Constants ℂ) (T : TermTable) (s : ℕ) (hs : T.scale * s = 1) :
    T.numerator (chartSymbols k) = (s : ChartRing) * proj (specialize k T) := by
  rw [proj_specialize, ← mul_assoc, ← map_natCast (algebraMap ℚ ChartRing), ← map_mul, mul_comm (s : ℚ),
    hs, map_one, one_mul]

/-- X91's derivation on a coordinate: its field table at the chart. -/
theorem D_coord (k : Constants ℂ) (i : Coord) :
    D k (coord i) = algebraMap ℚ ChartRing (fieldTable i).scale * (fieldTable i).numerator (chartSymbols k) := by
  rw [D, chartDerivation_coord, field, proj_specialize]

/-! ### Monomials of explicit codes -/

theorem digit_eq_zero_of_lt_pow {m i : ℕ} (h : m < 256 ^ i) : digit m i = 0 := by
  simp [digit, Nat.div_eq_of_lt h]

/-- The monomial of a code below `256 ^ N` is the product over the first `N` variables. -/
theorem mono_eq_prod_of_lt {A : Type*} [CommMonoid A] (x : ℕ → A) {m N : ℕ} (h : m < 256 ^ N) :
    mono x m = ∏ i ∈ Finset.range N, x i ^ digit m i := by
  rw [mono_eq_prod x (le_max_left m N)]
  symm
  apply Finset.prod_subset (Finset.range_subset_range.mpr (le_max_right m N))
  intro i _ hi
  have hNi : N ≤ i := by simpa using hi
  rw [digit_eq_zero_of_lt_pow (lt_of_lt_of_le h (Nat.pow_le_pow_right (by norm_num) hNi)), pow_zero]

end QS.Cert
