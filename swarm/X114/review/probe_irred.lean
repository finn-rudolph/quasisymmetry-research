module

import QS.Statements.CertLowDegreeIrredSound
import QS.Data.CertIrredC4
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! Referee probe: the polynomial in QS.CertLowDegreeIrredSound for C4's cubic and quadratic
is the source's, so the consumer can rewrite the conclusion. -/

open QS QS.Cert Polynomial

example : (Polynomial.C (1 / (C4.cubic.poly.den : ℚ)) *
    eval (fun _ => (X : ℚ[X])) C4.cubic.poly.num) = 96*X^3 - 632*X^2 - 1293*X - 288 := by
  simp [C4.cubic, Cert.eval, Cert.mono, Cert.digit, Finset.prod_range_succ]
  ring

example : (Polynomial.C (1 / (C4.quadratic.poly.den : ℚ)) *
    eval (fun _ => (X : ℚ[X])) C4.quadratic.poly.num) = 96*X^2 + 104*X - 81 := by
  simp [C4.quadratic, Cert.eval, Cert.mono, Cert.digit, Finset.prod_range_succ]
  ring
