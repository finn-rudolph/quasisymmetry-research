module

public import QS.Proofs.HierarchyQuadraticAlgebra
public import QS.Proofs.AxisJetRegularity
public import QS.Proofs.LevelTwo
import Mathlib.Analysis.Calculus.Deriv.Star
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.IntervalCases

/-! Under level two, evaluating formal arclength derivatives on the real axis commutes
with differentiation. This includes the two curvature inverses and all quadrupole jets. -/

public section

namespace QS.Hierarchy.Quadratic

open DirectionalJets
open scoped ContDiff ComplexConjugate Topology

variable {N : Set E3} {B : E3 → E3} {σ e₁ e₂ : ℝ → E3} {h w : ℝ × ℝ → ℝ} {a b : ℝ}
    (hv : IsVacuumArc N B σ (Set.Ioo a b)) (hf : IsBishopFrameOn σ e₁ e₂ (Set.Ioo a b))
    (hp : IsFormalProfile h w) (lv : IsLevel 2 B σ e₁ e₂ h w (Set.Ioo a b))

include hv hf hp lv

theorem axis_hasDerivAt {s : ℝ} (hs : s ∈ Set.Ioo a b) (hn : complexCurvature σ e₁ e₂ s ≠ 0) (e : P) :
    HasDerivAt (fun t => e.value (axisJets B σ e₁ e₂ (profileConstants h w) t))
      ((D e).value (axisJets B σ e₁ e₂ (profileConstants h w) s)) s := by
  let x := axisJets B σ e₁ e₂ (profileConstants h w)
  let c := complexCurvature σ e₁ e₂
  let v := axisG B σ e₁ e₂
  let q := quadrupole B σ e₁ e₂
  obtain ⟨dc,dv,_,_⟩ := ((LevelTwo.proof N B σ a b hv e₁ e₂ hf h w hp).mp lv) s hs
  have dc' : HasDerivAt (fun t => conj (c t)) (conj (v s) - 2 * c s * conj (q s)) s := by
    simpa [c,v,q] using dc.star
  have dv' : HasDerivAt (fun t => conj (v t)) ((profileConstants h w).hF * conj (c s) - 2 * v s * conj (q s)) s := by
    simpa [c,v,q,profileConstants] using dv.star
  obtain ⟨_,_,hQ⟩ := hv.contDiffOn_axisData isOpen_Ioo hf
  have smoothQ (k : ℕ) : ContDiffOn ℝ ∞ (iteratedDeriv k q) (Set.Ioo a b) := by
    induction k with
    | zero => simpa [q] using hQ
    | succ k ih => rw [iteratedDeriv_succ]; exact ih.deriv_of_isOpen isOpen_Ioo (by simp)
  have firstQ (k : ℕ) : HasDerivAt (iteratedDeriv k q) (iteratedDeriv (k+1) q s) s := by
    rw [iteratedDeriv_succ]
    exact ((smoothQ k).contDiffAt (isOpen_Ioo.mem_nhds hs)).differentiableAt (by simp) |>.hasDerivAt
  have k0 : (dK false).value (fun j => x s j) = v s - 2 * conj (c s) * q s := rfl
  have k1 : (dK true).value (fun j => x s j) = conj (v s) - 2 * c s * conj (q s) := rfl
  have const (z : ℂ) : HasDerivAt (fun _ : ℝ => z) ((0 : P).value (x s)) s := by
    change HasDerivAt _ ((0 : ℚ) : ℂ) _
    simpa only [Rat.cast_zero] using hasDerivAt_const s z
  apply JetPoly.hasDerivAt (A := fun i t => x t i) (shift := rate)
  intro i
  by_cases hi : i < 20
  · interval_cases i <;> first
      | exact dc | exact dc' | exact dv | exact dv'
      | exact const _
      | change HasDerivAt (fun t => (c t)⁻¹) (-( (c s)⁻¹ * (c s)⁻¹ * _)) s
        convert dc.inv hn using 1 <;> simp [k0,c,q,v,div_eq_mul_inv,pow_two,mul_comm,mul_left_comm,mul_assoc] <;> ring
      | change HasDerivAt (fun t => (conj (c t))⁻¹) (-( (conj (c s))⁻¹ * (conj (c s))⁻¹ * _)) s
        convert dc'.inv ((map_ne_zero _).mpr hn) using 1 <;> simp [k1,div_eq_mul_inv,pow_two,mul_comm,mul_left_comm,mul_assoc] <;> ring
  · obtain ⟨n,rfl⟩ := Nat.exists_eq_add_of_le (show 20 ≤ i by omega)
    rw [Nat.add_comm 20 n]
    change HasDerivAt (fun t => if n%2 = 0 then iteratedDeriv (n/2) q t else conj (iteratedDeriv (n/2) q t))
      (x s (n+22)) s
    have id : n+22 = (n+2)+20 := by omega
    rw [id]
    change HasDerivAt _ (if (n+2)%2 = 0 then iteratedDeriv ((n+2)/2) q s else conj (iteratedDeriv ((n+2)/2) q s)) s
    have hdiv : (n+2)/2 = n/2+1 := by omega
    by_cases hz : n%2 = 0
    · simpa [hz,Nat.add_mod,hdiv] using firstQ (n/2)
    · simpa [hz,Nat.add_mod,hdiv] using (firstQ (n/2)).star

end QS.Hierarchy.Quadratic
