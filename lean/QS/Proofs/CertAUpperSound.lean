module

public import QS.Lib.CertBlockDeriv
public import QS.Lib.CertChart
public import QS.Defs.TStarRows8
public import QS.Proofs.CertAUpperChecks
import QS.Proofs.CertDeriv_witness_chart
import Mathlib.Tactic

/-! Interpret the checked blocks and row bridges in the Laurent chart.
The common multiplier for each summand is 12582912 times the cube of
the bias monomial. All coefficient arithmetic takes place over ℕ or ℚ. -/

public section

namespace QS.Cert.Upper

open TStar

noncomputable abbrev bias (k : Constants ℂ) : ChartRing := mono (chartVal k) Witness.d30_B

private theorem doubleBias {A : Type} [CommMonoid A] (x : ℕ → A) :
    mono x 2105376 = mono x Witness.d30_B ^ 2 :=
  (mono_add x Witness.d30_B Witness.d30_B (noCarry_spec (by decide))).trans (sq _).symm

theorem bias_unit (k : Constants ℂ) : IsUnit (bias k) := by
  change IsUnit (mono (chartVal k) 1052688)
  rw [mono_eq_prod_of_lt _ (by decide : 1052688 < 256 ^ 3)]
  simpa [Finset.prod_range_succ, digit, chartVal] using
    (((isUnit_coord_t.pow 16).mul (isUnit_coord_c.pow 16)).mul (isUnit_coord_d.pow 16))

/-- Read a table check at its stated rational scale and any integer multiple. -/
private theorem table_value (k : Constants ℂ) {p : CPoly} {T : TermTable} {s c : ℕ} (n : ℕ)
    (h : checkTable x91Alph s (c : ℤ) T p = true) (scale : (n : ℚ) * T.scale = c) :
    eval (chartVal k) p = (n : ChartRing) * mono (chartVal k) s * proj (specialize k T) := by
  have hmap := congrArg (algebraMap ℚ ChartRing) scale
  simp only [map_mul, map_natCast] at hmap
  rw [chart_table k h, proj_specialize, Int.cast_natCast, ← hmap]
  ac_rfl

theorem row0_value (k : Constants ℂ) :
    eval (chartVal k) A1.X0 = (64 : ℕ) * bias k * row k 0 :=
  table_value k 64 bridge0 (by change (64 : ℚ) * (1 / 64) = 1; norm_num)

theorem row1_value (k : Constants ℂ) :
    eval (chartVal k) row1Packed = (1024 : ℕ) * bias k * row k 1 :=
  table_value k 1024 bridge1 (by change (1024 : ℚ) * (1 / 1024) = 1; norm_num)

theorem row2_value (k : Constants ℂ) :
    eval (chartVal k) row2Packed = (1024 : ℕ) * bias k * row k 2 :=
  table_value k 1024 bridge2 (by change (1024 : ℚ) * (1 / 1024) = 1; norm_num)

theorem row3_value (k : Constants ℂ) :
    eval (chartVal k) A1.X3 = (196608 : ℕ) * bias k * row k 3 :=
  table_value k 196608 bridge3 (by change (196608 : ℚ) * (1 / 196608) = 1; norm_num)

theorem row5_value (k : Constants ℂ) :
    eval (chartVal k) X5 = (32768 : ℕ) * bias k * row8 k 5 :=
  table_value k 32768 bridge5 (by change (32768 : ℚ) * (1 / 32768) = 1; norm_num)

theorem row6_value (k : Constants ℂ) :
    eval (chartVal k) X6 = (49152 : ℕ) * bias k * row8 k 6 :=
  table_value k 49152 bridge6 (by change (49152 : ℚ) * (1 / 49152) = 1; norm_num)

theorem row7_value (k : Constants ℂ) :
    eval (chartVal k) X7 = (196608 : ℕ) * bias k * row8 k 7 :=
  table_value k 196608 bridge7 (by change (196608 : ℚ) * (1 / 196608) = 1; norm_num)

private theorem unbias_derivative {A : Type} [CommRing A] [Algebra ℂ A]
    (D : Derivation ℂ A A) (b r : A) :
    b * (((512 : ℤ) • D.restrictScalars ℤ) ((1024 : ℕ) * b * r)) -
      ((1 : ℕ) : A) * ((1024 : ℕ) * b * r) * (((512 : ℤ) • D.restrictScalars ℤ) b) =
        (524288 : ℕ) * b ^ 2 * D r := by
  rw [smul_apply, smul_apply, Derivation.coe_restrictScalars]
  simp only [Derivation.leibniz, Derivation.map_natCast, smul_eq_mul, zsmul_eq_mul, mul_zero, add_zero]
  push_cast
  ring

private theorem derivative_value (k : Constants ℂ) (ps qs : List CPoly) (r : ChartRing)
    (hc : List.Forall₂ (fun p q => checkDeriv Witness.d30_B 1 Witness.d30_comps p q = true) ps qs)
    (hp : eval (chartVal k) ps.flatten = (1024 : ℕ) * bias k * r) :
    eval (chartVal k) (sumAll qs) = (524288 : ℕ) * bias k ^ 2 * D k r := by
  obtain ⟨hF, hz⟩ := CertDeriv_witness_chart.proof k
  rw [checkDeriv_blocks_sound _ _ hc hF hz, hp]
  exact unbias_derivative (D k) (bias k) r

theorem deriv1_value (k : Constants ℂ) :
    eval (chartVal k) deriv1Packed = (524288 : ℕ) * bias k ^ 2 * D k (row k 1) :=
  derivative_value k _ _ _ steps1 (row1_value k)

theorem deriv2_value (k : Constants ℂ) :
    eval (chartVal k) deriv2Packed = (524288 : ℕ) * bias k ^ 2 * D k (row k 2) :=
  derivative_value k _ _ _ steps2 (row2_value k)


/-- Multiplying a cofactor and an operand clears the same denominator in every column. -/
private theorem weighted_product {A : Type} [CommRing A] (b c r : A) (m n e d : ℕ)
    (hm : m * n = 12582912) (hd : e + d = 3) :
    ((m : A) * b ^ e * c) * ((n : A) * b ^ d * r) =
      (12582912 : ℕ) * b ^ 3 * (c * r) := by
  rw [← hm, ← hd, Nat.cast_mul, pow_add]
  ac_rfl

/-- The integer by which the cofactor numerator is multiplied in the table check. -/
abbrev cofactorMultiple (n : ℕ) (T : TermTable) : ℕ := 12582912 / n / T.scale.den

theorem regular_product (k : Constants ℂ) {q p : CPoly} {T : TermTable} {r : ChartRing} {n : ℕ}
    (hp : eval (chartVal k) p = (n : ChartRing) * bias k * r)
    (hc : checkTable x91Alph 2105376 (cofactorMultiple n T : ℤ) T q = true)
    (scale : ((12582912 / n : ℕ) : ℚ) * T.scale = (cofactorMultiple n T : ℕ))
    (hn : 12582912 / n * n = 12582912) :
    eval (chartVal k) q * eval (chartVal k) p =
      (12582912 : ℕ) * bias k ^ 3 * (proj (specialize k T) * r) := by
  rw [hp, table_value k _ hc scale, doubleBias]
  simpa only [pow_one] using weighted_product (bias k) (proj (specialize k T)) r _ n 2 1 hn rfl

theorem derivative_product (k : Constants ℂ) {q p : CPoly} {T : TermTable} {r : ChartRing}
    (hp : eval (chartVal k) p = (524288 : ℕ) * bias k ^ 2 * r)
    (hc : checkTable x91Alph Witness.d30_B (cofactorMultiple 524288 T : ℤ) T q = true)
    (scale : (24 : ℚ) * T.scale = (cofactorMultiple 524288 T : ℕ)) :
    eval (chartVal k) q * eval (chartVal k) p =
      (12582912 : ℕ) * bias k ^ 3 * (proj (specialize k T) * r) := by
  rw [hp, table_value k 24 hc scale]
  simpa only [pow_one] using weighted_product (bias k) (proj (specialize k T)) r 24 524288 1 2 rfl rfl

private theorem target_product_generic {A : Type} [CommRing A] (x : ℕ → A) {p : CPoly} {r : A} {n : ℕ}
    (hp : eval x p = (n : A) * mono x Witness.d30_B * r)
    (hn : 12582912 / n * n = 12582912) :
    eval x [(-((12582912 / n : ℕ) : ℤ), 2105376)] * eval x p =
      -((12582912 : ℕ) * mono x Witness.d30_B ^ 3 * r) := by
  simp only [eval_cons, eval_nil, add_zero, hp, Int.cast_neg, Int.cast_natCast, doubleBias]
  nth_rw 2 [← hn]
  rw [Nat.cast_mul]
  ring

theorem target_product (k : Constants ℂ) {p : CPoly} {r : ChartRing} {n : ℕ}
    (hp : eval (chartVal k) p = (n : ChartRing) * bias k * r)
    (hn : 12582912 / n * n = 12582912) :
    eval (chartVal k) [(-((12582912 / n : ℕ) : ℤ), 2105376)] * eval (chartVal k) p =
      -((12582912 : ℕ) * bias k ^ 3 * r) :=
  target_product_generic _ hp hn

theorem expansion_of_sum (k : Constants ℂ) (i : Fin 4) (r : ChartRing)
    (ps : Fin 6 → CPoly × CPoly) {l p : CPoly}
    (hc : checkSum ((l, p) :: List.ofFn ps) = true)
    (hl : eval (chartVal k) l * eval (chartVal k) p = -((12582912 : ℕ) * bias k ^ 3 * r))
    (hp : ∀ j, eval (chartVal k) (ps j).1 * eval (chartVal k) (ps j).2 =
      (12582912 : ℕ) * bias k ^ 3 * (proj (specialize k (UpperSeed.coefficients i j)) *
        theoremAGenerators k j)) : r = upperRowExpansion k i := by
  have h := checkSum_sound (chartVal k) _ hc
  rw [List.map_cons, List.sum_cons, List.map_ofFn, List.sum_ofFn] at h
  simp only [Function.comp_apply, hp, hl, ← Finset.mul_sum] at h
  have hn := (isUnit_iff_ne_zero.mpr (by decide : ((12582912 : ℕ) : ℚ) ≠ 0)).map (algebraMap ℚ ChartRing)
  rw [map_natCast] at hn
  apply (hn.mul ((bias_unit k).pow 3)).mul_right_injective
  exact neg_add_eq_zero.mp h

end QS.Cert.Upper
