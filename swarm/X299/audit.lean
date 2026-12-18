module

import QS.Proofs.CubicExample
import QS.Proofs.CubicExampleRoot
import QS.Proofs.CubicExampleRows
import QS.Proofs.ParticularAlgebraicity_witness
import QS.Proofs.CubicFirstExclusion_witness

open QS
#print axioms QuarticExample.Lower.terminals
#print axioms QuarticExample.Lower.lower
#print axioms QuarticExample.Lower.half
#print axioms CubicExample.analytic
#print axioms CubicExample.root
#print axioms CubicExample.Arithmetic.check_ok
#print axioms CubicExample.Arithmetic.subst_ok
#print axioms CubicExample.inverse
#print axioms CubicExample.rows
#print axioms CubicExample.target
#print axioms CubicExample.force_P5
#print axioms CubicExample.lower_P4
#print axioms CubicExample.late_P4
#print axioms CubicExample.halfSpeed
#print axioms ParticularAlgebraicity_witness.proof
#print axioms CubicFirstExclusion_witness.proof

-- Rejection controls for a changed inverse equation, an unsupported
-- variable, zero denominator and incomplete polynomial division.
open CubicExample CubicExample.Arithmetic
example : clears [(-2,0), (1,256^1 + 256^4)] [] = false := by decide +kernel
example : clears [(1,256^3)] [] = false := by decide +kernel
example : check Input.equation [bad] = false := by decide +kernel
example : divides 2 [3] 1 [2,3] = false := by decide +kernel
example : divides 2 [3] 2 [2,3] = true := by decide +kernel
