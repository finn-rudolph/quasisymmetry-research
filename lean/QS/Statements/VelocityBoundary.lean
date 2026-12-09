module

public import QS.Defs.TStarGradings

@[expose] public section

namespace QS

open TStar TStar.Grading

/-- Graph beca9ab9, N_proof_nodes §4 (R5), M160 boundary9 and M165 Lemma 4.
The part of D raising velocity degree by one has the displayed field. At every position
the nine normalized tops have the two conics on a=0 and the three-generator ideal on a=1. -/
def VelocityBoundary : Prop :=
  (∀ i : Fin 9, MvPolynomial.weightedTotalDegree velocityWeight (universalRow (nineIndex i)) ≤
    nominalVelocity (nineIndex i)) ∧
  (∀ k : Constants ℂ, k.dl * k.hF ≠ 0 →
    let a := coord .a
    let u := coord .u
    let v := coord .v
    let e := coord .eta
    let s := u + v
    let G := algebraMap ℂ ChartRing (profileG k / 16) * proj (xi 0) * proj (xi 1) * proj (xi 2)
    let rat := algebraMap ℚ ChartRing
    (∀ j, MvPolynomial.weightedTotalDegree (Sum.elim coordVelocityWeight (fun _ : Fin 3 => 0))
      (field k j) ≤ coordVelocityWeight j + 1) ∧
    velocityField k = fun
      | .t => -2 * a * coord .t
      | .c => coord .c * u
      | .d => coord .d * v
      | .a => -a^2
      | .u => G * a^2 - rat (1/4) * a * s + e - u * s
      | .v => G * a^2 - rat (1/4) * a * s - e - v * s
      | .eta => rat (5/4) * a^2 * (v-u) + rat (5/2) * a * e - e * s) ∧
  (∀ (k : Constants ℂ), k.dl * k.hF ≠ 0 → ∀ q : Fin 3 → ℂ, (∀ j, q j ≠ 0) →
    ∀ (i : Fin 9) (a u v e : ℂ),
      let G := profileG k / (16 * q 0 * q 1 * q 2)
      let vals := chartLetters (RingHom.id ℂ) k q (fun j => (q j)⁻¹) a u v e
      homogenizedAt (algebraMap ℚ ℂ) (nineIndex i) vals 1 0 =
        q 0 ^ unitExponent (nineIndex i) * q 1 * q 2 *
          MvPolynomial.aeval ![a, u, v, e, G] (boundaryForm i)) ∧
  (let X : Fin 4 → MvPolynomial (Fin 4) ℚ := MvPolynomial.X
   let u := X 0
   let v := X 1
   let e := X 2
   let G := X 3
   let face := fun (i : Fin 9) (a η : MvPolynomial (Fin 4) ℚ) =>
     MvPolynomial.aeval ![a, u, v, η, G] (boundaryForm i)
   face 0 0 e = 16 * (u * (u+v) - e) * (e + v * (u+v)) ∧
   (∀ i, face i 0 (u * (u+v)) = 0 ∧ face i 0 (-v * (u+v)) = 0) ∧
   Ideal.span (Set.range fun i => face i 1 e) =
     Ideal.span {3 * (u+v) - 4 * G, 2 * e - (u-v), u*v})

end QS
