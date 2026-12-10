module

public import QS.Lib.VelocityBoundaryCharts
import Mathlib.Tactic.FinCases

public section
namespace QS.TStar.Grading
open Cert Cert.Place

/- The reduction of the unit chart to a concrete numerator over a positive denominator. -/
-- Check the nine finite polynomial comparisons separately in the kernel.
set_option maxHeartbeats 1800000 in
theorem faceOneValue_matches (i : Fin 9) : matchesPoly (faceOneValue i) (modelOne i) = true := by
  fin_cases i <;> as_aux_lemma => decide +kernel

-- Each direction gives nine polynomial evaluations into the rational chart.
set_option maxHeartbeats 2400000 in
theorem conicValue_matches (i : Fin 9) (upper : Bool) : matchesPoly (conicValue i upper) .zero = true := by
  fin_cases i <;> cases upper <;> as_aux_lemma => decide +kernel

theorem zeroFaceProduct_matches : samePoly zeroFaceValue zeroFaceProduct = true := by decide +kernel

end QS.TStar.Grading
