module

public import QS.Proofs.HierarchyTaylorAxis

/-! The degree-two field calculation in the local Taylor equations, before subtracting
the separately verified profile composition. -/

public section

namespace QS.Hierarchy.TaylorAxis

open BishopTube ProfileJet.Fibre DirectionalJets
open scoped Topology ComplexConjugate

variable {J : AxisSeries} {x : AxisLetters} {I : Set ℝ} (d : TaylorAxis J x I)

include d

theorem quadratic_fields {s : ℝ} (hs : s ∈ I) :
    J .F 1 1 s = Quadratic.f11.value (x s) ∧
    J .F 0 2 s = (Quadratic.f02 false).value (x s) ∧
    J .H 1 1 s = Quadratic.h11.value (x s) ∧ J .H 0 2 s = Quadratic.h02.value (x s) := sorry

end QS.Hierarchy.TaylorAxis
