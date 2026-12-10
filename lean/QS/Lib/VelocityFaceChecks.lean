module

public import QS.Lib.VelocityBoundaryCharts
import Mathlib.Tactic.FinCases

public section
namespace QS.TStar.Grading
open Cert Cert.Place

/-- The reduction of the unit chart to a concrete numerator over a positive denominator. -/
theorem faceOneValue_matches (i : Fin 9) : matchesPoly (faceOneValue i) (modelOne i) = true := sorry

theorem conicValue_matches (i : Fin 9) (upper : Bool) : matchesPoly (conicValue i upper) .zero = true := sorry

theorem zeroFaceProduct_matches : samePoly zeroFaceValue zeroFaceProduct = true := by decide +kernel

end QS.TStar.Grading
