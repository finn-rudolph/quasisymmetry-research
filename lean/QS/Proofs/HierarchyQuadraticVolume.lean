module

public import QS.Proofs.HierarchyQuadraticTransport

/-! The constant and linear coefficients of the physical determinant. Only these
coefficients see the octupole in the first elimination. -/

@[expose] public section

namespace QS.Hierarchy.TaylorAxis

open BishopTube ProfileJet.Fibre DirectionalJets
open scoped Topology ComplexConjugate

noncomputable def areaS (u v : S) : S := fun i j s => mul (dx u) (dy v) i j s - mul (dy u) (dx v) i j s

noncomputable def volumeS (J : AxisSeries) : S :=
  add (add (mul (ds (J .F)) (areaS (J .G) (J .potential))) (mul (ds (J .G)) (areaS (J .potential) (J .F))))
    (mul (ds (J .potential)) (areaS (J .F) (J .G)))

variable {J : AxisSeries} {x : AxisLetters} {I : Set ℝ} (d : TaylorAxis J x I)

include d

theorem volume_eq {s : ℝ} (hs : s ∈ I) (i j : ℕ) (h : i+j ≤ 4) :
    mul (J .scale) (J .W) i j s = volumeS J i j s := by
  apply d.equation s hs .volume i j
  all_goals repeat' first | exact h | trivial | apply And.intro

theorem volume_linear {s : ℝ} (hs : s ∈ I) :
    J .W 0 1 s = 2*Complex.I * (x s 1 * J .G 1 1 s - 2 * x s 2 * J .G 0 2 s +
      2 * J .F 0 2 s * x s 6 - J .F 1 1 s * x s 5 + (x s 1/2) * (Quadratic.delta false).value (x s)) ∧
    J .W 1 0 s = - (2*Complex.I) * (x s 2 * J .G 1 1 s - 2 * x s 1 * J .G 2 0 s +
      2 * J .F 2 0 s * x s 5 - J .F 1 1 s * x s 6 + (x s 2/2) * (Quadratic.delta true).value (x s)) := by
  obtain ⟨_,_,f01,f10,g01,g10⟩ := d.onAxis s hs
  obtain ⟨c01,c10,_,_,_⟩ := d.potential s hs
  have dF := d.deriv_fixed (fun t h => (d.onAxis t h).1) hs
  have dG := d.deriv_fixed (fun t h => (d.onAxis t h).2.1) hs
  have d01 := d.deriv_fixed (fun t h => (d.potential t h).1) hs
  have d10 := d.deriv_fixed (fun t h => (d.potential t h).2.1) hs
  have d00 := d.tangent_eq hs (i := 0) (j := 0) (by decide)
  norm_num [conv,d.scale s hs,d.tangent s hs] at d00
  have z := d.volume_eq hs 0 0 (by decide)
  have a := d.volume_eq hs 0 1 (by decide)
  have b := d.volume_eq hs 1 0 (by decide)
  norm_num [volumeS,areaS,add,mul,ds,dx,dy,conv,anti1,d.scale s hs,f01,f10,g01,g10,c01,c10,d00,d01,d10,dF,dG] at z a b
  rw [z] at a b
  change J .W 0 1 s = _ * (_ + _ * (x s 1 * x s 6 - x s 2 * x s 5)) ∧
    J .W 1 0 s = _ * (_ + _ * (x s 2 * x s 5 - x s 1 * x s 6))
  constructor
  · linear_combination (norm := (ring_nf <;> norm_num [Complex.I_sq] <;> ring)) a
  · linear_combination (norm := (ring_nf <;> norm_num [Complex.I_sq] <;> ring)) b

end QS.Hierarchy.TaylorAxis
