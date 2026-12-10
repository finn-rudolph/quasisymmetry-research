module

import QS.Data.CertPlaceRegular

/-! Referee probes (X99 review) of the guards of Lemma C1 that the witnesses do not exercise: the reciprocal
(numerical leading coefficient, proposed expansion and its precision), the carry guard of products, and a
missing coefficient derivative in a congruence chart. Every `example` is expected to pass. -/

open QS.Cert QS.Cert.Place QS.Cert.Place.Examples

private def one : Place.Poly := ⟨[(1, 0)], 1⟩
private def two : Place.Poly := ⟨[(2, 0)], 1⟩
private def half : Place.Poly := ⟨[(1, 0)], 2⟩
private def x0 : Place.Poly := ⟨[(1, 1)], 1⟩
private def negx0 : Place.Poly := ⟨[(-1, 1)], 1⟩

/-- `1 / a` in a curve chart with `D p = 1`, read at orders 0, 1, ... against `expected`. -/
private def recip (a answer : Window) (expected : List Place.Poly) : SeriesCert where
  arity := 2
  inputs := [a]
  speed := .coeff one
  residual := .inv (.input 0) answer
  first := 0
  expected := expected

-- 1 / (1 + x0 p + O(p^3)) = 1 - x0 p + O(p^2): accepted.
example : checkSeries .curve
    (recip ⟨[(0, one), (1, x0)], some 3⟩ ⟨[(0, one), (1, negx0)], some 2⟩ [one, negx0]) = true := by
  decide +kernel

-- The same expansion claimed to p^3 (its p^2 coefficient is x0^2, not 0): rejected.
example : checkSeries .curve
    (recip ⟨[(0, one), (1, x0)], some 3⟩ ⟨[(0, one), (1, negx0)], some 3⟩ [one, negx0]) = false := by
  decide +kernel

-- A wrong first-order coefficient: rejected.
example : checkSeries .curve
    (recip ⟨[(0, one), (1, x0)], some 3⟩ ⟨[(0, one), (1, x0)], some 2⟩ [one, x0]) = false := by
  decide +kernel

-- A numerical leading coefficient other than 1: 1 / (2 + O(p^3)) = 1/2 + O(p^3), accepted.
example : checkSeries .curve (recip ⟨[(0, two)], some 3⟩ ⟨[(0, half)], some 3⟩ [half]) = true := by
  decide +kernel

-- A leading coefficient that is a letter (not a number): rejected, even with the true expansion
-- 1 / (x0 + O(p^3)) whose value at x0 = 1 would be 1.
example : checkSeries .curve (recip ⟨[(0, x0)], some 3⟩ ⟨[(0, one)], some 1⟩ [one]) = false := by
  decide +kernel

-- The carry guard: x0^255 * x0 would carry into x1; rejected.
example : checkSeries .curve
    { arity := 2, inputs := [], speed := .coeff one,
      residual := .mul (.coeff ⟨[(1, 255)], 1⟩) (.coeff x0), first := 0,
      expected := [⟨[(1, 256)], 1⟩] } = false := by
  decide +kernel

-- In the congruence chart of `dreg_a5f03b8f_first.json`, letter 12 (c6) has no declared derivative:
-- D(c6) is refused, and D(c5) = c6 is accepted.
example : checkSeries regMode
    (regularCert (.deriv (.coeff ⟨[(1, 256 ^ 12)], 1⟩)) 0 ⟨[(1, 256 ^ 12)], 1⟩) = false := by
  decide +kernel
example : checkSeries regMode
    (regularCert (.deriv (.coeff ⟨[(1, 256 ^ 11)], 1⟩)) 0 ⟨[(1, 256 ^ 12)], 1⟩) = true := by
  decide +kernel
