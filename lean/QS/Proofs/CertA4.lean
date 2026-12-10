module

public import QS.Statements.CertA4
import QS.Proofs.CertAUpperSound
import Mathlib.Tactic.FinCases

open QS.Cert QS.Cert.Upper QS.TStar in
public theorem QS.CertA4.proof : QS.CertA4 := by
  intro k
  let pairs : Fin 6 → CPoly × CPoly :=
    ![(q4_0, A1.X0), (q4_1, row1Packed), (q4_2, row2Packed), (q4_3, A1.X3),
      (q4_4, deriv1Packed), (q4_5, deriv2Packed)]
  refine expansion_of_sum k 3 (row8 k 7) pairs (l := lhs4) (p := X7) identity4
    (target_product k (n := 196608) (row7_value k) (by decide)) ?_
  intro j
  fin_cases j
  · exact regular_product k (T := UpperSeed.coefficients 3 0) (q := q4_0)
      (row0_value k) (by decide +kernel) (by decide +kernel) (by decide)
  · exact regular_product k (T := UpperSeed.coefficients 3 1) (q := q4_1)
      (row1_value k) (by decide +kernel) (by decide +kernel) (by decide)
  · exact regular_product k (T := UpperSeed.coefficients 3 2) (q := q4_2)
      (row2_value k) (by decide +kernel) (by decide +kernel) (by decide)
  · exact regular_product k (T := UpperSeed.coefficients 3 3) (q := q4_3)
      (row3_value k) (by decide +kernel) (by decide +kernel) (by decide)
  · exact derivative_product k (T := UpperSeed.coefficients 3 4) (q := q4_4)
      (deriv1_value k) (by decide +kernel) (by decide +kernel)
  · exact derivative_product k (T := UpperSeed.coefficients 3 5) (q := q4_5)
      (deriv2_value k) (by decide +kernel) (by decide +kernel)
