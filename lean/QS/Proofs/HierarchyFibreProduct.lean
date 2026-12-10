module

public import QS.Proofs.HierarchyPlanePolynomial
import QS.Proofs.ProfilePartials
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Ring

/-! Product and transverse-derivative rules in the complex fibre coordinates through
the orders used in the hierarchy. Each assertion is a universal identity in Cartesian jets. -/

@[expose] public section

namespace QS.ProfileJet.Fibre

open DirectionalJets
open scoped ContDiff

noncomputable section

-- The degree-four product expands into all Cartesian mixed partials before normalization.
set_option maxHeartbeats 4000000

def conv (F G : ℕ → ℕ → ℂ) (i j : ℕ) : ℂ :=
  ∑ u ∈ Finset.antidiagonal i, ∑ v ∈ Finset.antidiagonal j, F u.1 v.1 * G u.2 v.2

private theorem antidiag1 : Finset.antidiagonal 1 = {(0,1),(1,0)} := by decide
private theorem antidiag2 : Finset.antidiagonal 2 = {(0,2),(1,1),(2,0)} := by decide
private theorem antidiag3 : Finset.antidiagonal 3 = {(0,3),(1,2),(2,1),(3,0)} := by decide
private theorem antidiag4 : Finset.antidiagonal 4 = {(0,4),(1,3),(2,2),(3,1),(4,0)} := by decide
private theorem antidiag5 : Finset.antidiagonal 5 = {(0,5),(1,4),(2,3),(3,2),(4,1),(5,0)} := by decide

private def seed : Poly Bool := .atom (false,0,0) * .atom (true,0,0)

private def productJet (u v : Plane → ℝ) (a b : ℕ) : ℝ :=
  (part a b seed).value (fun k => partialFG (if k.1 then v else u) k.2.1 k.2.2 0)

private theorem productJet_actual {u v : Plane → ℝ} (hu : ContDiffAt ℝ ∞ u 0)
    (hv : ContDiffAt ℝ ∞ v 0) (a b : ℕ) :
    partialFG (fun y => u y * v y) a b 0 = productJet u v a b := by
  let f := fun (k : Bool) => if k then v else u
  have hf (k : Bool) : ContDiffAt ℝ ∞ (f k) 0 := by cases k <;> assumption
  have h : JetPoly.evalFun (values f) seed = fun y => u y * v y := by
    funext y
    change partialFG u 0 0 y * partialFG v 0 0 y = _
    rw [partialFG_zero_zero,partialFG_zero_zero]
  rw [← h]
  exact partial_eval hf seed a b

theorem moment_dx (A : ℕ → ℕ → ℂ) {i j : ℕ} (h : i+j ≤ 4) :
    moment (fun a b => A (a+1) b) i j =
      (i+1 : ℕ) * moment A (i+1) j + (j+1 : ℕ) * moment A i (j+1) := by
  have hi : i ≤ 4 := by omega
  have hj : j ≤ 4 := by omega
  interval_cases i <;> interval_cases j <;> first | omega |
    (norm_num [moment,conv,antidiag1,antidiag2,antidiag3,antidiag4,antidiag5,
      Nat.factorial,Nat.choose,Complex.I_sq,Complex.I_mul_I] <;> ring_nf <;>
      norm_num [Complex.I_sq] <;> ring)

theorem moment_dy (A : ℕ → ℕ → ℂ) {i j : ℕ} (h : i+j ≤ 4) :
    moment (fun a b => A a (b+1)) i j =
      Complex.I * ((i+1 : ℕ) * moment A (i+1) j - (j+1 : ℕ) * moment A i (j+1)) := by
  have hi : i ≤ 4 := by omega
  have hj : j ≤ 4 := by omega
  interval_cases i <;> interval_cases j <;> first | omega |
    (norm_num [moment,conv,antidiag1,antidiag2,antidiag3,antidiag4,antidiag5,
      Nat.factorial,Nat.choose,Complex.I_sq,Complex.I_mul_I] <;> ring_nf <;>
      norm_num [Complex.I_sq] <;> ring)

theorem taylor_mul {u v : Plane → ℝ} (hu : ContDiffAt ℝ ∞ u 0) (hv : ContDiffAt ℝ ∞ v 0)
    {i j : ℕ} (h : i+j ≤ 4) :
    taylorCoeff (fun y => u y * v y) i j = conv (taylorCoeff u) (taylorCoeff v) i j := by
  have hi : i ≤ 4 := by omega
  have hj : j ≤ 4 := by omega
  simp only [moment_actual,productJet_actual hu hv]
  interval_cases i <;> interval_cases j <;> first | omega |
    (norm_num [moment_actual,moment,conv,antidiag1,antidiag2,antidiag3,antidiag4,productJet,
      part,seed,List.replicate_succ,JetPoly.diff,shift,JetPoly.value,Complex.I_sq,
      Complex.I_mul_I,Nat.choose,Nat.factorial] <;>
      push_cast <;> try ring_nf <;> norm_num [Complex.I_sq] <;> try ring)

end
end QS.ProfileJet.Fibre
