module

import QS.Proofs.ParticularConics_witness
import QS.Proofs.HalfSpeedExampleWitness
import QS.Proofs.HalfSpeedExampleRows
import QS.Proofs.HalfSpeedExampleRoot
import QS.Proofs.HalfSpeedExamplePlaces
import QS.Proofs.HalfSpeedExample
import QS.Lib.HalfSpeedExampleNewton

open QS QS.HalfSpeedExample QS.PressurePlace
open scoped WithZero

#print axioms QS.HalfSpeedExample.Newton.root
#print axioms QS.HalfSpeedExample.root
#print axioms QS.HalfSpeedExample.rows
#print axioms QS.HalfSpeedExample.halfSpeed
#print axioms QS.HalfSpeedExample.conicAlgebraic
#print axioms QS.HalfSpeedExample.fourPlaces
#print axioms QS.HalfSpeedExample.places
#print axioms QS.ParticularConics_witness.proof

-- Exact fit against the frozen conjunction, leaving 21(b) to its own lane.
example (h : ∃ (d : PressureData) (J : Set ℝ) (t : ℝ), 0 ∈ J ∧ IsPreconnected J ∧
    d.RegularOn J ∧ d.AnalyticOn J ∧ d.MovesOn J ∧ d.ParticularThrough J 3 ∧
    Pressure.P4 d J ∧ d.LowerAlgebraicAt 0 ∧ t ≠ 0 ∧ (∀ l ∈ J, d.Yc l = t) ∧ d.pD 0 = 0 ∧
    ∃ v : Valuation (d.germField 0) ℤᵐ⁰, IsPlace v ∧ 1 < v (d.coord 0 0) ∧
      1 < v (d.germX 0) ∧ 1 < v (d.coord 0 2 - d.germX 0) ∧ v (d.coord 0 3) ≤ 1) :
    ParticularPlaces_witness := ⟨HalfSpeedExample.places, h⟩

-- Rejection controls for a singular linear part, an excessively large
-- polynomial, an invalid scale and a perturbed first row.
example : Newton.check [] [] [] = false := by decide +kernel
example : small 1 [(1, 0)] = false := by decide +kernel
example : divides common [⟨0, []⟩] = false := by decide +kernel
example : checkRow Quartic.RawHalf.pQ2 1 0 [(1, 0)] = false := by decide +kernel
