module

public import QS.Proofs.HierarchyQuadraticSlope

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
    J .H 1 1 s = Quadratic.h11.value (x s) ∧ J .H 0 2 s = Quadratic.h02.value (x s) := by
  obtain ⟨f11,f02,_⟩ := d.norm_quadratic hs
  refine ⟨f11,f02,?_⟩
  obtain ⟨_,_,_,_,g01,g10⟩ := d.onAxis s hs
  obtain ⟨g02,g20⟩ := d.fieldG_pure hs
  obtain ⟨c12,c21⟩ := d.mixed_cubic hs
  have h0 := d.deriv_fixed (fun t ht => (d.onAxis t ht).2.1) hs
  obtain ⟨a,b,_⟩ := d.transport_quadratic hs (d.along_G hs) h0
  have da := d.deriv_repr (p := Quadratic.g false) (fun t ht => (d.onAxis t ht).2.2.2.2.1) hs
  have db := d.deriv_repr (p := Quadratic.g true) (fun t ht => (d.onAxis t ht).2.2.2.2.2) hs
  rw [d.deriv_repr (fun t ht => d.fieldG_mixed ht) hs,da,db,g02,g20,g01,g10,c12,c21] at b
  rw [d.deriv_repr (fun t ht => (d.fieldG_pure ht).1) hs,da,g01,g10,c12,d.fieldG_mixed hs] at a
  refine ⟨b,?_⟩
  change _ = _ + 3 * x s 6 * (Quadratic.octupole false).value (x s)
  rw [← d.octupole_eq hs]
  rw [a]
  congr 1
  ring

end QS.Hierarchy.TaylorAxis
