module

public import QS.Proofs.PairInvariants
import QS.Lib.GradientCross
import QS.Proofs.N_witness_lemmas
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! The flux of the symmetry field weighted by W is the cross product of two gradients. -/

public section

namespace QS

open scoped ContDiff Topology
open NWitness

variable {γ : ℝ → E3} {N : Set E3} {B u : E3 → E3}

theorem IsPair.contDiffOn_W (hp : IsPair ∞ γ N B u) : ContDiffOn ℝ ∞ (fieldW B) N := by
  intro x hx
  have hn := hp.isOpen.mem_nhds hx
  exact ((contDiffAt_cross (contDiffAt_gradient (hp.contDiffOn_F.contDiffAt hn))
    (contDiffAt_gradient (hp.contDiffOn_G.contDiffAt hn))).inner ℝ (hp.contDiffOn_B.contDiffAt hn)).contDiffWithinAt

private theorem cross_decomposition (a b c d : E3) :
    inner ℝ c d • cross a b = inner ℝ (cross a b) d • c +
      inner ℝ a c • cross d b + inner ℝ b c • cross a d := by
  ext i
  fin_cases i <;> simp [inner_eq, cross_eq] <;> ring

theorem IsPair.W_smul_u (hp : IsPair ∞ γ N B u) {x : E3} (hx : x ∈ N) :
    fieldW B x • u x = cross (gradient (fieldF B) x) (gradient (fieldG B) x) := by
  have h := cross_decomposition (gradient (fieldF B) x) (gradient (fieldG B) x) (u x) (B x)
  rw [hp.inner_eq_one x hx, one_smul, inner_gradient_left, inner_gradient_left] at h
  change _ = fieldW B x • u x + fieldDeriv u (fieldF B) x • _ + fieldDeriv u (fieldG B) x • _ at h
  simpa [hp.u_F hx, hp.u_G hx] using h.symm

theorem IsPair.u_W (hp : IsPair ∞ γ N B u) {x : E3} (hx : x ∈ N) : fieldDeriv u (fieldW B) x = 0 := by
  have hn := hp.isOpen.mem_nhds hx
  have he : (fun y => fieldW B y • u y) =ᶠ[𝓝 x] (fun y => cross (gradient (fieldF B) y) (gradient (fieldG B) y)) :=
    Filter.eventuallyEq_of_mem hn (fun _ => hp.W_smul_u)
  have hdiv : divergence (fun y => fieldW B y • u y) x = 0 := by
    simpa only [divergence, partialDeriv, he.fderiv_eq] using
      (divergence_cross_gradients (hp.contDiffOn_F.contDiffAt hn) (hp.contDiffOn_G.contDiffAt hn))
  rw [divergence_fun_smul ((hp.contDiffOn_W.contDiffAt hn).differentiableAt (by simp))
    (hp.differentiableAt_u hx), hp.div_u x hx, mul_zero, add_zero] at hdiv
  exact hdiv

theorem IsPair.W_axis_eq (hp : IsPair ∞ γ N B u) {L : ℝ} (hc : IsClosedCurve γ L) (t r : ℝ) :
    fieldW B (γ t) = fieldW B (γ r) :=
  hp.const_on_axis hc (hp.contDiffOn_W.differentiableOn (by simp)) (fun _ => hp.u_W) t r

end QS
