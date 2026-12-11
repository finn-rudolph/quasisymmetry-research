module

public import QS.Proofs.FrenetCoordinates
public import QS.Proofs.FrenetW11Check
public import QS.Proofs.FrenetC3Check

public section
namespace QS.TStar.Frenet.Expansion
open Cert

variable {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}

theorem field_trace_zero (p : RegularChartPoint k δ ν) (hz : p.z ≠ 0) :
    eval (coords p) expandedW11 = 0 := by
  let : CharZero F := charZero_of_injective_ringHom (algebraMap ℂ F).injective
  exact expanded_zero _ _ (image_eq p hz) _ _ _ _ _ W11Division W11Bound
    (raw_field k p.point one_ne_zero 1 true)

theorem field_radial_zero (p : RegularChartPoint k δ ν) (hz : p.z ≠ 0) :
    eval (coords p) expandedC3 = 0 := by
  let : CharZero F := charZero_of_injective_ringHom (algebraMap ℂ F).injective
  exact expanded_zero _ _ (image_eq p hz) _ _ _ _ _ C3Division C3Bound
    (raw_field k p.point one_ne_zero 1 false)

end QS.TStar.Frenet.Expansion
