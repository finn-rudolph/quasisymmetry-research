module

public import QS.Statements.CertA1
import QS.Data.CertA1
import QS.Lib.CertChart
import QS.Lib.CertSum
import Mathlib.Tactic

/-! Theorem A's identity A1 by certificate (`swarm/M169/design.md`): five kernel checks of the data in
`QS/Data/CertA1Rows.lean` and `CertA1.lean` (the linear identity of the packed rows, and the bridge of each packed row to its
table), then soundness (`checkSum_sound`, `chart_table`) and a few lines of algebra in the chart ring.
The kernel checks take about 50 s and 3 GB together (M169, 9 Dec).

All arithmetic is done in `a1_generic`, over any commutative `ℚ`-algebra: in `ChartRing` itself, terms that
come out of the generic soundness lemmas carry other instance paths than the statement's, and the kernel
unfolded their large numerals (M169, 9 Dec: deep recursion, then above 6 GB). -/

namespace QS.Cert.A1

open TStar

/-- The linear identity of the packed rows: 24012 products. -/
theorem check_sum : checkSum a1 = true := by decide +kernel

theorem check_R4 : checkTable x91Alph 1052688 1 R4_H13 X4 = true := by decide +kernel
theorem check_R3 : checkTable x91Alph 1052688 1 Data.R3_H04 X3 = true := by decide +kernel
theorem check_R1 : checkTable x91Alph 1052688 1 Data.R1_W12 X1 = true := by decide +kernel
theorem check_R0 : checkTable x91Alph 1052688 1 Data.R0_Xi X0 = true := by decide +kernel

/-- A table of scale `1 / s`: its numerator is `s` times its value. -/
theorem numerator_of_scale {A : Type} [CommRing A] [Algebra ℚ A] (T : TermTable) (z : Fin 24 → A)
    (s : ℕ) (R : A) (hs : T.scale * s = 1) (e : R = algebraMap ℚ A T.scale * T.numerator z) :
    T.numerator z = (s : A) * R := by
  rw [e, ← mul_assoc, ← map_natCast (algebraMap ℚ A), ← map_mul, mul_comm (s : ℚ), hs, map_one, one_mul]

/-- Identity A1 in any commutative `ℚ`-algebra with values `x` of the variables and `z` of the letters that
agree under X91's alphabet, with `t`, `c`, `d` invertible. -/
theorem a1_generic {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (z : Fin 24 → A)
    (hpos : ∀ (l : Fin 24) (j : ℕ), x91Alph[(l : ℕ)]? = some (j, false) → z l = x j)
    (hneg : ∀ (l : Fin 24) (j : ℕ), x91Alph[(l : ℕ)]? = some (j, true) → x j * z l = 1)
    (t c d u ti dl omG A6 R0 R1 R3 R4 : A)
    (h0 : x 0 = t) (h1 : x 1 = c) (h2 : x 2 = d) (h4 : x 4 = u) (h7 : x 7 = dl) (h13 : x 13 = omG)
    (ht : t * ti = 1) (hc : IsUnit c) (hd : IsUnit d) (h6 : 6 * A6 = dl * omG)
    (e4 : R4 = algebraMap ℚ A R4_H13.scale * R4_H13.numerator z)
    (e3 : R3 = algebraMap ℚ A Data.R3_H04.scale * Data.R3_H04.numerator z)
    (e1 : R1 = algebraMap ℚ A Data.R1_W12.scale * Data.R1_W12.numerator z)
    (e0 : R0 = algebraMap ℚ A Data.R0_Xi.scale * Data.R0_Xi.numerator z) :
    R4 = 4 * ti * R3 + t * c * R1 - (-2 * c * d + c * u - A6) * R0 := by
  have hs := checkSum_sound x a1 check_sum
  simp only [a1, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, add_zero] at hs
  rw [checkTable_sound _ _ _ _ _ check_R4 x z hpos hneg, checkTable_sound _ _ _ _ _ check_R3 x z hpos hneg,
    checkTable_sound _ _ _ _ _ check_R1 x z hpos hneg, checkTable_sound _ _ _ _ _ check_R0 x z hpos hneg,
    numerator_of_scale _ z 49152 R4 (by rw [show R4_H13.scale = 1 / 49152 from rfl]; norm_num) e4,
    numerator_of_scale _ z 196608 R3 (by rw [show Data.R3_H04.scale = 1 / 196608 from rfl]; norm_num) e3,
    numerator_of_scale _ z 1024 R1 (by rw [show Data.R1_W12.scale = 1 / 1024 from rfl]; norm_num) e1,
    numerator_of_scale _ z 64 R0 (by rw [show Data.R0_Xi.scale = 1 / 64 from rfl]; norm_num) e0] at hs
  simp only [q4, q3, q1, q0, eval_cons, eval_nil] at hs
  have b0 : (1052688 : ℕ) < 256 ^ 3 := by norm_num
  have b1 : (1052687 : ℕ) < 256 ^ 3 := by norm_num
  have b2 : (1052945 : ℕ) < 256 ^ 3 := by norm_num
  have b3 : (1118480 : ℕ) < 256 ^ 3 := by norm_num
  have b4 : (4296020240 : ℕ) < 256 ^ 5 := by norm_num
  have b5 : (20282409603651742481541290266640 : ℕ) < 256 ^ 14 := by norm_num
  rw [mono_eq_prod_of_lt _ b0, mono_eq_prod_of_lt _ b1, mono_eq_prod_of_lt _ b2, mono_eq_prod_of_lt _ b3,
    mono_eq_prod_of_lt _ b4, mono_eq_prod_of_lt _ b5] at hs
  simp [Finset.prod_range_succ, digit] at hs
  rw [h0, h1, h2, h4, h7, h13] at hs
  have hu : IsUnit ((49152 : A) * (t ^ 16 * c ^ 16 * d ^ 16) ^ 2) := by
    refine IsUnit.mul ?_ (((((IsUnit.of_mul_eq_one ti ht).pow 16).mul (hc.pow 16)).mul (hd.pow 16)).pow 2)
    have : IsUnit (algebraMap ℚ A 49152) := (isUnit_iff_ne_zero.mpr (by norm_num)).map _
    rwa [map_ofNat] at this
  rw [← sub_eq_zero, ← hu.mul_right_eq_zero]
  linear_combination hs + (-196608 * c ^ 32 * d ^ 32 * t ^ 31 * R3) * ht +
    (-8192 * (t ^ 32 * c ^ 32 * d ^ 32) * R0) * h6

end QS.Cert.A1

open QS QS.Cert QS.Cert.A1 QS.TStar in
public theorem QS.CertA1.proof : QS.CertA1 := by
  intro k
  have hR3 : row k 3 = proj (specialize k Data.R3_H04) := rfl
  have hR1 : row k 1 = proj (specialize k Data.R1_W12) := rfl
  have hR0 : row k 0 = proj (specialize k Data.R0_Xi) := rfl
  have h6 : 6 * algebraMap ℂ ChartRing (k.dl * k.omG / 6) =
      algebraMap ℂ ChartRing k.dl * algebraMap ℂ ChartRing k.omG := by
    rw [← map_ofNat (algebraMap ℂ ChartRing) 6, ← map_mul, ← map_mul]
    exact congrArg (algebraMap ℂ ChartRing) (by ring)
  rw [hR3, hR1, hR0]
  exact a1_generic (chartVal k) (chartSymbols k) (chart_pos k) (chart_neg k) (coord .t) (coord .c) (coord .d)
    (coord .u) (proj (xi 0)) (algebraMap ℂ ChartRing k.dl) (algebraMap ℂ ChartRing k.omG)
    (algebraMap ℂ ChartRing (k.dl * k.omG / 6)) _ _ _ _
    (by simp [chartVal]) (by simp [chartVal]) (by simp [chartVal]) (by simp [chartVal]) (by simp [chartVal])
    (by simp [chartVal]) coord_t_mul_inv isUnit_coord_c isUnit_coord_d h6
    (proj_specialize k _) (proj_specialize k _) (proj_specialize k _) (proj_specialize k _)
