module

public import QS.Lib.PositionField
import QS.Lib.TablePolynomial
import QS.Lib.CertChart
import QS.Proofs.Places
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

/-! Recovering the velocities from the position derivatives, and the quadratic constraint on eta. -/

public section
namespace QS.TStar

open Cert
noncomputable section

/-- The numerator of row zero has exactly one word with two copies of eta. -/
private theorem quadratic_words :
    Data.R0_Xi.chunks.flatten.filter (fun w => (factors w.2).count 6 == 2) = [(-1024, 8323951)] := by
  decide +kernel

private theorem quadratic_letters : factors 8323951 = [6,6,2,1,0,0] := by decide +kernel

theorem isAlgebraic_eta_of_row_zero (k : Constants ℂ) (I : Ideal ChartRing) [I.IsPrime]
    (M : IntermediateField ℂ (FunctionField I))
    (hc : ∀ j, j ≠ Coord.eta → toFF I (coord j) ∈ M)
    (hrow : row k 0 ∈ I) : IsAlgebraic M (toFF I (coord .eta)) := by
  let _ : CharZero M := Algebra.charZero_of_charZero ℂ M
  let y := toFF I ∘ chartSymbols k
  have hinv (j : Fin 3) : toFF I (proj (xi j)) ∈ M := by
    rw [toFF_xi]
    apply M.inv_mem
    apply hc
    fin_cases j <;> decide
  have hy : ∀ j : Fin 24, j ≠ 6 → y j ∈ M := by
    intro j hj
    fin_cases j
    · exact hc .t (by decide)
    · exact hc .c (by decide)
    · exact hc .d (by decide)
    · exact hc .a (by decide)
    · exact hc .u (by decide)
    · exact hc .v (by decide)
    · exact (hj rfl).elim
    · exact hinv 0
    · exact hinv 1
    · exact hinv 2
    all_goals
      change toFF I (algebraMap ℂ ChartRing _) ∈ M
      rw [toFF_complex]
      exact M.algebraMap_mem _
  let v : Fin 24 → M := fun j => if h : j = 6 then 0 else ⟨y j, hy j h⟩
  have hv (j : Fin 24) (h : j ≠ 6) : (v j : FunctionField I) = y j := by simp [v, h]
  let P := Data.R0_Xi.inOneLetter 6 v
  refine ⟨P, ?_, ?_⟩
  · intro hz
    have hc2 := Data.R0_Xi.coeff_inOneLetter 6 v 2
    change P.coeff 2 = _ at hc2
    rw [hz, Polynomial.coeff_zero, quadratic_words] at hc2
    have he : (0 : M) = -1024 * (v 2 * (v 1 * (v 0 * v 0))) := by
      simpa [quadratic_letters] using hc2
    have hn (j : Fin 3) : v (j.castLE (by decide)) ≠ 0 := by
      intro h
      have h' := congrArg Subtype.val h
      fin_cases j
      all_goals
        rw [hv _ (by decide)] at h'
      · exact positionImage_ne_zero I 0 h'
      · exact positionImage_ne_zero I 1 h'
      · exact positionImage_ne_zero I 2 h'
    exact (mul_ne_zero (by norm_num : (-1024 : M) ≠ 0)
      (mul_ne_zero (hn 2) (mul_ne_zero (hn 1) (mul_ne_zero (hn 0) (hn 0))))) he.symm
  · change Polynomial.aeval (y 6) P = 0
    rw [show Polynomial.aeval (y 6) P = Data.R0_Xi.numerator y from
      Data.R0_Xi.aeval_inOneLetter 6 v y hv]
    have hn := Cert.numerator_eq k Data.R0_Xi 64 (by change (1 / 64 : ℚ) * 64 = 1; norm_num)
    change _ = _ * row k 0 at hn
    have h' := congrArg (toFF I) hn
    rw [Cert.numerator_map, map_mul, (toFF_eq_zero_iff_mem I _).2 hrow, mul_zero] at h'
    exact h'

theorem velocities_mem_of_position_derivatives (k : Constants ℂ) (I : Ideal ChartRing) [I.IsPrime]
    (M : IntermediateField ℂ (FunctionField I))
    (hp : ∀ j, positionImage I j ∈ M)
    (hd : ∀ j, toFF I (D k (coord (position j))) ∈ M) :
    ∀ j, j ≠ Coord.eta → toFF I (coord j) ∈ M := by
  let _ : CharZero (FunctionField I) := Algebra.charZero_of_charZero ℂ _
  let φ := toFF I
  let t := φ (coord .t)
  let c := φ (coord .c)
  let d := φ (coord .d)
  let dl := algebraMap ℂ (FunctionField I) k.dl
  have ht : t ∈ M := hp 0
  have hc : c ∈ M := hp 1
  have hd' : d ∈ M := hp 2
  have hu : t ≠ 0 := positionImage_ne_zero I 0
  have hcu : c ≠ 0 := positionImage_ne_zero I 1
  have hdu : d ≠ 0 := positionImage_ne_zero I 2
  have hdl : dl ∈ M := M.algebraMap_mem _
  have hσ : φ (sigma k) ∈ M := by
    rw [sigma, map_add, map_mul, map_mul, map_sub, map_ofNat, toFF_complex]
    exact M.add_mem (M.mul_mem hdl ht) (M.mul_mem (M.toSubalgebra.natCast_mem 2) (M.sub_mem hc hd'))
  intro j hj
  cases j with
  | t => exact ht
  | c => exact hc
  | d => exact hd'
  | eta => exact (hj rfl).elim
  | a =>
    have e : φ (coord .a) = c + d - (φ (D k (coord .t)) / t + dl*t)/2 := by
      rw [D_coord_t, map_mul, map_sub, map_mul, map_ofNat, map_sub, map_add, map_mul,
        toFF_complex]
      change _ = c + d - (t * (2 * (c + d - _) - dl*t) / t + dl*t)/2
      field_simp
      ring
    rw [e]
    exact M.sub_mem (M.add_mem hc hd') (M.div_mem
      (M.add_mem (M.div_mem (hd 0) ht) (M.mul_mem hdl ht)) (M.toSubalgebra.natCast_mem 2))
  | u =>
    have e : φ (coord .u) = φ (D k (coord .c)) / c - φ (sigma k) := by
      rw [D_coord_c, map_mul, map_add]
      change _ = c * (_ + _) / c - _
      rw [mul_div_cancel_left₀ _ hcu, add_sub_cancel_right]
    rw [e]
    exact M.sub_mem (M.div_mem (hd 1) hc) hσ
  | v =>
    have e : φ (coord .v) = φ (D k (coord .d)) / d + φ (sigma k) := by
      rw [D_coord_d, map_mul, map_sub]
      change _ = d * (_ - _) / d + _
      rw [mul_div_cancel_left₀ _ hdu, sub_add_cancel]
    rw [e]
    exact M.add_mem (M.div_mem (hd 2) hd') hσ

end
end QS.TStar
