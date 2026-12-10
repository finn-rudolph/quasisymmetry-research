module

public import QS.Statements.PlaceTwisted
import QS.Proofs.Places
import QS.Lib.CertChart
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

namespace QS

open TStar

private theorem numerator_difference (k : Constants ℂ) :
    Data.D_u.numerator (Cert.chartSymbols k) - Data.D_v.numerator (Cert.chartSymbols k) =
    32 * (2 * coord .eta - coord .u ^ 2 + coord .v ^ 2) := by
  have h7 : factors 7 = [6] := by decide +kernel
  have h125 : factors 125 = [4, 4] := by decide +kernel
  have h150 : factors 150 = [5, 5] := by decide +kernel
  simp only [TermTable.numerator, Data.D_u, Data.D_v, Data.D_u_terms0, Data.D_v_terms0,
    List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, h7, h125, h150, List.prod_cons,
    List.prod_nil, mul_one, add_zero]
  change _ = 32 * (2 * Cert.chartSymbols k 6 - Cert.chartSymbols k 4 ^ 2 + Cert.chartSymbols k 5 ^ 2)
  push_cast
  ring

public theorem PlaceTwisted.proof : PlaceTwisted := by
  intro k
  constructor
  · intro j
    induction j with
    | zero => simp [jetR, jetS, twistC, twistD]
    | succ j ih =>
      simp only [jetR, jetS, twistC, twistD, ← ih.1, ← ih.2, Derivation.leibniz,
        smul_eq_mul, D_coord_c, D_coord_d]
      constructor <;> ring
  · change 2 * coord .eta = (D k (jetR k 1) + coord .u * jetR k 1) -
        (D k (jetS k 1) + coord .v * jetS k 1)
    rw [jetR_one, jetS_one, D, chartDerivation_coord, chartDerivation_coord]
    change _ = (proj (specialize k Data.D_u) + _) - (proj (specialize k Data.D_v) + _)
    have hu := Cert.numerator_eq k Data.D_u 32 (by norm_num [Data.D_u])
    have hv := Cert.numerator_eq k Data.D_v 32 (by norm_num [Data.D_v])
    have h := numerator_difference k
    rw [hu, hv] at h
    have hc : IsUnit (32 : ChartRing) :=
      by simpa only [map_ofNat] using (isUnit_iff_ne_zero.mpr (by norm_num : (32 : ℂ) ≠ 0)).map (algebraMap ℂ ChartRing)
    apply hc.mul_left_cancel
    linear_combination -h

end QS
