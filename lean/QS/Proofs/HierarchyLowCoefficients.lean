module

public import QS.Proofs.HierarchyCompositionJets
public import QS.Proofs.HierarchyPlanePolynomial
import Mathlib.Tactic.Ring

/-! Explicit chain rule at degrees one and two in the complex fibre coordinates. -/

public section

namespace QS.ProfileJet.Fibre

open DirectionalJets
open scoped ContDiff

private theorem antidiag1 : Finset.antidiagonal 1 = {(0,1),(1,0)} := by decide
private theorem antidiag2 : Finset.antidiagonal 2 = {(0,2),(1,1),(2,0)} := by decide

theorem taylor01 (u : Plane → ℝ) : taylorCoeff u 0 1 =
    ((partialFG u 1 0 0 : ℂ) + Complex.I * (partialFG u 0 1 0 : ℂ))/2 := by
  norm_num [taylorCoeff,antidiag1]
  ring

theorem taylor10 (u : Plane → ℝ) : taylorCoeff u 1 0 =
    ((partialFG u 1 0 0 : ℂ) - Complex.I * (partialFG u 0 1 0 : ℂ))/2 := by
  norm_num [taylorCoeff,antidiag1]
  ring

theorem taylor11 (u : Plane → ℝ) : taylorCoeff u 1 1 =
    ((partialFG u 2 0 0 : ℂ) + (partialFG u 0 2 0 : ℂ))/4 := by
  norm_num [taylorCoeff,antidiag1,Complex.I_mul_I]
  ring

theorem taylor02 (u : Plane → ℝ) : taylorCoeff u 0 2 =
    ((partialFG u 2 0 0 : ℂ) - (partialFG u 0 2 0 : ℂ) + 2*Complex.I*(partialFG u 1 1 0 : ℂ))/8 := by
  norm_num [taylorCoeff,antidiag2,Complex.I_sq,Nat.factorial]
  ring

private theorem chain_cart {h u v : Plane → ℝ} (hh : ContDiffAt ℝ ∞ h (u 0,v 0))
    (hu : ContDiffAt ℝ ∞ u 0) (hv : ContDiffAt ℝ ∞ v 0) (a b : Bool) :
    let x := if a then (0:ℕ) else 1
    let y := if a then (1:ℕ) else 0
    let X := if b then (0:ℕ) else 1
    let Y := if b then (1:ℕ) else 0
    let A := fun i j => partialFG h i j (u 0,v 0)
    let U := fun i j => partialFG u i j 0
    let V := fun i j => partialFG v i j 0
    partialFG (fun z => h (u z,v z)) (x+X) (y+Y) 0 =
      A 1 0 * U (x+X) (y+Y) + A 0 1 * V (x+X) (y+Y) +
      A 2 0 * U x y * U X Y + A 1 1 * (U x y * V X Y + U X Y * V x y) +
      A 0 2 * V x y * V X Y := by
  dsimp only
  cases a <;> cases b <;> rw [Composition.partial_comp hh hu hv] <;>
    norm_num [Composition.coefficient,List.replicate_succ,JetPoly.diff,Composition.shift,JetPoly.value,
      Composition.val] <;> ring

theorem compose_linear {h u v : Plane → ℝ} (hh : ContDiffAt ℝ ∞ h (u 0,v 0))
    (hu : ContDiffAt ℝ ∞ u 0) (hv : ContDiffAt ℝ ∞ v 0) :
    taylorCoeff (fun y => h (u y,v y)) 0 1 =
      (partialFG h 1 0 (u 0,v 0) : ℂ) * taylorCoeff u 0 1 + (partialFG h 0 1 (u 0,v 0) : ℂ) * taylorCoeff v 0 1 := by
  rw [taylor01,taylor01,taylor01,Composition.partial_comp hh hu hv 1 0,Composition.partial_comp hh hu hv 0 1]
  norm_num [Composition.coefficient,List.replicate_succ,JetPoly.diff,Composition.shift,JetPoly.value,Composition.val]
  push_cast
  ring

theorem compose_quadratic {h u v : Plane → ℝ} (hh : ContDiffAt ℝ ∞ h (u 0,v 0))
    (hu : ContDiffAt ℝ ∞ u 0) (hv : ContDiffAt ℝ ∞ v 0) :
    let C := fun i j => (partialFG h i j (u 0,v 0) : ℂ)
    let U := taylorCoeff u
    let V := taylorCoeff v
    let p := taylorCoeff (fun z => h (u z,v z))
    p 1 1 = C 1 0 * U 1 1 + C 0 1 * V 1 1 + C 2 0 * U 0 1 * U 1 0 +
       C 1 1 * (U 0 1 * V 1 0 + U 1 0 * V 0 1) + C 0 2 * V 0 1 * V 1 0 ∧
    p 0 2 = C 1 0 * U 0 2 + C 0 1 * V 0 2 + C 2 0 / 2 * U 0 1 ^ 2 +
       C 1 1 * U 0 1 * V 0 1 + C 0 2 / 2 * V 0 1 ^ 2 := by
  have A := chain_cart hh hu hv false false
  have B := chain_cart hh hu hv true true
  have C := chain_cart hh hu hv false true
  dsimp at A B C
  dsimp only
  constructor <;> simp only [taylor01,taylor10,taylor11,taylor02,A,B,C] <;>
    push_cast <;> ring_nf <;> simp [Complex.I_sq] <;> ring

end QS.ProfileJet.Fibre
