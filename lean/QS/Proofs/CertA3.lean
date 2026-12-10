module

public import QS.Statements.CertA3
import QS.Proofs.CertAUpperSound
import Mathlib.Tactic.FinCases

open QS.Cert QS.Cert.Upper QS.TStar in
public theorem QS.CertA3.proof : QS.CertA3 := by
  intro k
  let pairs : Fin 6 → CPoly × CPoly :=
    ![(q3_0, A1.X0), (q3_1, row1Packed), (q3_2, row2Packed), (q3_3, A1.X3),
      (q3_4, deriv1Packed), (q3_5, deriv2Packed)]
  refine expansion_of_sum k 2 (row8 k 6) pairs (l := lhs3) (p := X6) identity3
    (target_product k (n := 49152) (row6_value k) (by decide)) ?_
  intro j
  fin_cases j
  · exact regular_product k (T := UpperSeed.coefficients 2 0) (q := q3_0)
      (row0_value k) (by decide +kernel) (by decide +kernel) (by decide)
  · exact regular_product k (T := UpperSeed.coefficients 2 1) (q := q3_1)
      (row1_value k) (by decide +kernel) (by decide +kernel) (by decide)
  · exact regular_product k (T := UpperSeed.coefficients 2 2) (q := q3_2)
      (row2_value k) (by decide +kernel) (by decide +kernel) (by decide)
  · exact regular_product k (T := UpperSeed.coefficients 2 3) (q := q3_3)
      (row3_value k) (by decide +kernel) (by decide +kernel) (by decide)
  · exact derivative_product k (T := UpperSeed.coefficients 2 4) (q := q3_4)
      (deriv1_value k) (by decide +kernel) (by decide +kernel)
  · exact derivative_product k (T := UpperSeed.coefficients 2 5) (q := q3_5)
      (deriv2_value k) (by decide +kernel) (by decide +kernel)
