module

import QS.Statements.NoSurfaceOfLeaves
import QS.Statements.GermCellII
import QS.Statements.GermTypeIIFirst
import QS.Statements.PlaceLeaf
import Mathlib.FieldTheory.IsAlgClosed.AlgebraicClosure

open QS QS.TStar

-- F' = FunctionField I meets the instance hypotheses of the place statements.
example (I : Ideal ChartRing) [I.IsPrime] : IsScalarTower ℂ (FunctionField I) (FunctionField I) := inferInstance
example (I : Ideal ChartRing) [I.IsPrime] : Module.Finite (FunctionField I) (FunctionField I) := inferInstance
noncomputable example (I : Ideal ChartRing) [I.IsPrime] : Field (FunctionField I) := inferInstance

-- toExt sends complex scalars of the chart ring to complex scalars of F' (needed to read
-- `val (xMean k - algebraMap ℂ ChartRing b)` against `ResidueIndep`).
example (I : Ideal ChartRing) [I.IsPrime] (b : ℂ) :
    toExt I (FunctionField I) (algebraMap ℂ ChartRing b) = algebraMap ℂ (FunctionField I) b := by
  simp [toExt, toFF, ← IsScalarTower.algebraMap_apply]

-- The residue field of a valuation on a ℂ-algebra carries no ℂ-algebra instance:
-- uncomment to see the failure.
-- example (F : Type) [Field F] [Algebra ℂ F] (ν : AddValuation F (WithTop ℤ)) :
--     Algebra ℂ (ResField ν) := inferInstance

#check @GermCellII
#check @GermTypeIIFirst
#check @IsGerm

-- G1 and G2 are universe-polymorphic in the coefficient field (`Type*`).
#check GermCellII.{0}
#check GermTypeIIFirst.{0}
