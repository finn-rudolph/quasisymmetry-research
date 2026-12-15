module

public import QS.Proofs.CoreZeroElimScalars
public import QS.Proofs.CoreZeroElimTarget
public import QS.Proofs.CoreZeroElimSymmetry
import Mathlib.Analysis.Calculus.FDeriv.Star
import Mathlib.Tactic.LinearCombination
import QS.Lib.FrenetCross
import QS.Lib.Vector3
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.Calculus.FDeriv.CompCLM
import Mathlib.Tactic.Module
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Real and imaginary parts recover both real transverse directions in the order-fifteen estimate. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

open scoped ComplexConjugate

variable {b : Background} {n : ℕ} {f g : F} {a : C} {X : VF}

theorem Sm.star (s : Sm b a) : Sm b (star a) :=
  s.mono fun x h => Complex.conjCLE.contDiff.contDiffAt.comp x h

theorem Small.star (s : Small b a) : Small b (star a) := by
  obtain ⟨m,p,t⟩ := s.bound
  refine ⟨s.sm.star,m,p,?_⟩
  filter_upwards [t] with x hx z
  change ‖Star.star (a x)‖ ≤ _
  rw [norm_star]
  exact hx z

theorem Same.star (e : Same b f g) : Same b (star f) (star g) :=
  e.mono fun _ h z => congrArg Star.star (h z)

theorem Order.star (s : Row b n f) : Row b n (star f) := by
  induction s with
  | zero => rw [star_zero]; exact .zero
  | jet l k h =>
    apply (Order.jet l k h).eq
    exact Eventually.of_forall fun x z => by
      simp only [atom,liftR,Pi.star_apply,Complex.star_def,Complex.conj_ofReal]
  | sub _ _ p q => rw [star_sub]; exact p.sub q
  | @mul u a _ t p =>
    rw [star_mul,mul_comm]
    exact p.mul t.star
  | eq _ e p => exact p.eq e.star

theorem Lag.star (s : Lag b n f) : Lag b n (star f) := by
  induction s with
  | row h => exact .row h.star
  | small h k => rw [star_mul,mul_comm]; exact .small h.star k.star
  | sub _ _ p q => rw [star_sub]; exact p.sub q
  | eq _ e p => exact p.eq e.star

theorem star_act (X : VF) (f : F) : star (act X f) = act X (star f) := by
  funext z x
  change star (fderiv ℝ (f z) x (X x)) = fderiv ℝ (fun y => star (f z y)) x (X x)
  rw [fderiv_star]
  rfl

theorem star_real {l : List VF} (e : star f = f) :
    star (fr (l.map basis) f) = fr (l.map basis) f := by
  induction l generalizing f with
  | nil => exact e
  | cons X l ih =>
    have k (i) := ih (f := act (unit i) f) (by rw [star_act,e])
    have h (i) : star (fixed (basis X i)) = fixed (basis X i) := by
      funext z x
      simp only [Pi.star_apply,fixed,basis,liftR,Complex.star_def,Complex.conj_ofReal]
    rw [List.map_cons,fr]
    simp only [bySlot,star_add,star_mul,k 0,k 1,k 2,h]
    ring

theorem star_phi (b : Background) : star (phi b) = phi b := by
  funext z x
  simp only [Pi.star_apply,phi,rc,Complex.star_def,Complex.conj_ofReal]

theorem join_real (l : List VF) (s : Lag b n (fr (zo b::l.map basis) (phi b))) :
    Lag b n (fr (basis (N b)::l.map basis) (phi b)) ∧
    Lag b n (fr (basis (L b)::l.map basis) (phi b)) := by
  have e := star_real (l := N b::l) (star_phi b)
  have g := star_real (l := L b::l) (star_phi b)
  rw [List.map_cons] at e g
  rw [zo,fr_mult,fr_add,yo,fr_mult] at s
  have k := s.star
  have d : star (fixed (fun _ => (2:ℂ)⁻¹)) = fixed (fun _ => (2:ℂ)⁻¹) := by
    funext z x
    simp [fixed]
  have p : star (fixed (-ii)) = fixed ii := by
    funext z x
    simp [fixed,ii,Complex.star_def]
  rw [star_mul,d,star_add,e,star_mul,p,g] at k
  constructor
  · apply (s.add k).eq
    exact Eventually.of_forall fun x z => by
      simp only [Pi.add_apply,Pi.mul_apply,Pi.neg_apply,fixed]
      ring
  apply ((s.sub k).mul (show Sm b ii from Sm.cnst _)).eq
  exact Eventually.of_forall fun x z => by
    simp only [Pi.add_apply,Pi.mul_apply,Pi.neg_apply,Pi.sub_apply,fixed,ii]
    linear_combination (-(fr (basis (L b)::l.map basis) (phi b) z x)) * Complex.I_sq

end
end QS.CoreZero.Elim
