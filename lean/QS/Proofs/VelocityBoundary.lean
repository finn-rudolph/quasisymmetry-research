module

public import QS.Statements.VelocityBoundary
public import QS.Lib.VelocityTorus
import QS.Lib.VelocityFaceIdeals
import QS.Lib.VelocityTorusSeeds
import QS.Lib.VelocityTorusFirst
import QS.Lib.VelocityTorusXiSecond
import QS.Lib.VelocityTorusW12Second
import QS.Lib.VelocityTorusW21Second
import Mathlib.Tactic.FinCases
import QS.Lib.VelocityFieldComputation
import QS.Lib.SpecializedRowWeights

namespace QS

open TStar TStar.Grading

/-- The nine nominal leading forms have their indicated position-unit factors. -/
public theorem torusCompare_matches (i : Fin 9) : torusCompare i = true := by
  fin_cases i
  · exact torusComparison0
  · exact torusComparison1
  · exact torusComparison2
  · exact torusComparison3
  · exact torusComparison4
  · exact torusComparison5
  · exact torusComparison6
  · exact torusComparison7
  · exact torusComparison8

/-- Unit normalization of the nine leading forms over the full position torus (X88 §3). -/
theorem velocity_top_position_formula :
  ∀ (k : Constants ℂ), k.dl * k.hF ≠ 0 → ∀ q : Fin 3 → ℂ, (∀ j, q j ≠ 0) →
    ∀ (i : Fin 9) (a u v e : ℂ),
      let G := profileG k / (16 * q 0 * q 1 * q 2)
      let vals := chartLetters (RingHom.id ℂ) k q (fun j => (q j)⁻¹) a u v e
      homogenizedAt (algebraMap ℚ ℂ) (nineIndex i) vals 1 0 =
        q 0 ^ unitExponent (nineIndex i) * q 1 * q 2 *
          MvPolynomial.aeval ![a, u, v, e, G] (boundaryForm i) :=
  fun k _ q hq i a u v e => torusFormula_of_checks torusCompare_matches k q hq i a u v e

/-- M160's two boundary chart computations over the rational polynomial ring. -/
theorem velocity_boundary_faces :
  let X : Fin 4 → MvPolynomial (Fin 4) ℚ := MvPolynomial.X
   let u := X 0
   let v := X 1
   let e := X 2
   let G := X 3
   let face := fun (i : Fin 9) (a η : MvPolynomial (Fin 4) ℚ) =>
     MvPolynomial.aeval ![a, u, v, η, G] (boundaryForm i)
   face 0 0 e = 16 * (u * (u+v) - e) * (e + v * (u+v)) ∧
   (∀ i, face i 0 (u * (u+v)) = 0 ∧ face i 0 (-v * (u+v)) = 0) ∧
   Ideal.span (Set.range fun i => face i 1 e) =
     Ideal.span {3 * (u+v) - 4 * G, 2 * e - (u-v), u*v} := by
  let x (n : ℕ) : MvPolynomial (Fin 4) ℚ := MvPolynomial.X (Fin.ofNat 4 n)
  exact ⟨zeroFace_eq x, fun i => ⟨conicFace_eq_zero x i true, conicFace_eq_zero x i false⟩, faceOne_span x⟩

public theorem VelocityBoundary.proof : VelocityBoundary :=
  ⟨fun i => universalRow_velocity_le (nineIndex i),
   fun k _ => ⟨velocityField_degree_le k, velocityField_eq k⟩,
   velocity_top_position_formula, velocity_boundary_faces⟩

end QS
