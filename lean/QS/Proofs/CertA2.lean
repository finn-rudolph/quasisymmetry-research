module

public import QS.Statements.CertA2
import QS.Proofs.CertAUpperSound
import Mathlib.Tactic.FinCases

open QS.Cert QS.Cert.Upper QS.TStar in
public theorem QS.CertA2.proof : QS.CertA2 := by
  intro k
  let pairs : Fin 6 → CPoly × CPoly :=
    ![(q2_0, A1.X0), (q2_1, row1Packed), (q2_2, row2Packed), (q2_3, A1.X3),
      (q2_4, deriv1Packed), (q2_5, deriv2Packed)]
  refine expansion_of_sum k 1 (row8 k 5) pairs (l := lhs2) (p := X5) identity2
    (target_product k (n := 32768) (row5_value k) (by decide)) ?_
  intro j
  fin_cases j
  · exact regular_product k (T := UpperSeed.coefficients 1 0) (q := q2_0)
      (row0_value k) (by decide +kernel) (by decide +kernel) (by decide)
  · exact regular_product k (T := UpperSeed.coefficients 1 1) (q := q2_1)
      (row1_value k) (by decide +kernel) (by decide +kernel) (by decide)
  · exact regular_product k (T := UpperSeed.coefficients 1 2) (q := q2_2)
      (row2_value k) (by decide +kernel) (by decide +kernel) (by decide)
  · exact regular_product k (T := UpperSeed.coefficients 1 3) (q := q2_3)
      (row3_value k) (by decide +kernel) (by decide +kernel) (by decide)
  · exact derivative_product k (T := UpperSeed.coefficients 1 4) (q := q2_4)
      (deriv1_value k) (by decide +kernel) (by decide +kernel)
  · exact derivative_product k (T := UpperSeed.coefficients 1 5) (q := q2_5)
      (deriv2_value k) (by decide +kernel) (by decide +kernel)
