module

public import QS.Proofs.CoreZeroElimResolve
public import QS.Proofs.CoreZeroElimTest
import QS.Proofs.CoreZeroFaces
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

/-! Reduce any frozen equivariant slot to Z, −iY and the magnetic direction. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {P : F → Prop} {u : F} {k : ℕ} {a : Slot} {l : Word}

theorem basisN (b : Background) :
    Alike b (mult (fun _ => 2) (zo b) - yo b) (basis (N b)) := by
  exact Eventually.of_forall fun x i => by
    simp only [zo,mult,Pi.sub_apply,Pi.add_apply,Pi.mul_apply]
    ring

theorem basisL (b : Background) : Alike b (mult ii (yo b)) (basis (L b)) := by
  exact Eventually.of_forall fun x i => by
    simp only [yo,mult,Pi.neg_apply,Pi.mul_apply,ii,← mul_assoc,mul_neg,Complex.I_mul_I]
    ring

theorem zo_ne (b : Background) : zo b ≠ yo b := by
  intro e
  obtain ⟨x,hx⟩ := b.core_pt
  have h := core (plane b) hx
  have g := core (basisN b) hx
  have z : N b x = 0 := by
    ext i
    specialize g i
    rw [e] at g
    simp only [yo,mult,basis,Pi.sub_apply,Pi.mul_apply,liftR,Pi.neg_apply,ii] at g
    have r := congrArg Complex.re g
    simpa using r.symm
  have q := h.NN
  simp [z] at q

theorem basis_split (b : Background) (X : VF) :
    Alike b (mult (liftR (dot X (N b))) (basis (N b)) +
      mult (liftR (dot X (L b))) (basis (L b)) +
      mult (liftR (dot X b.B) * (sq b)⁻¹) (basis b.B)) (basis X) := by
  filter_upwards [plane b] with x hx i
  have g := hx.bMag X
  change (sq b x)⁻¹ * ↑(inner ℝ (b.B x) (X x)) = _ at g
  rw [real_inner_comm (X x)] at g
  simp only [mult,Pi.add_apply,Pi.mul_apply,Pi.inv_apply,basis,liftR,dot,
    mul_comm _ (sq b x)⁻¹,g]
  conv_rhs => rw [hx.resolve (X x)]
  rw [← hx.speedT]
  simp only [PiLp.add_apply,PiLp.smul_apply,smul_eq_mul,Complex.ofReal_add,Complex.ofReal_mul]
  have m : (↑(speed b x) : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (speed_ne hx)
  rw [mul_assoc (↑(inner ℝ (X x) (T b x)) : ℂ),inv_mul_cancel_left₀ m]
  ring

theorem Closed.split (c : Closed b P) (s : Good b k a) (e : k ≤ 12)
    (z : P (fr (zo b::l) u)) (y : P (fr (yo b::l) u)) (d : P (fr (basis b.B::l) u)) :
    P (fr (a::l) u) := by
  induction s with
  | @real X s =>
    have h := s.up e
    have n := (rotN b).up (by decide : 2 ≤ 12)
    have w := (rotL b).up (by decide : 2 ≤ 12)
    have r := (rotB b).up (by decide : 1 ≤ 12)
    have v : P (fr (basis (N b)::l) u) := by
      apply c.eq _ (fr_congr (basisN b) _ _)
      rw [show ∀ x y : Slot, fr ((x-y)::l) u = fr (x::l) u - fr (y::l) u by
        intro x y
        funext z x
        simp only [fr,bySlot,Pi.sub_apply,Pi.add_apply,Pi.mul_apply,fixed]
        ring,fr_mult]
      exact c.sub (c.mul z (Natural.const _)) y
    have m : P (fr (basis (L b)::l) u) := by
      apply c.eq _ (fr_congr (basisL b) _ _)
      rw [fr_mult]
      exact c.mul y Natural.i
    apply c.eq _ (fr_congr (basis_split b X) _ _)
    rw [fr_add,fr_add,fr_mult,fr_mult,fr_mult]
    exact c.add (c.add (c.mul v (h.dot n)) (c.mul m (h.dot w)))
      (c.mul d ((h.dot r).mul ((r.dot r).inv (sq_unit b))))
  | add _ _ p q => rw [fr_add]; exact c.add p q
  | scale _ t p => rw [fr_mult]; exact c.mul p (t.up e)
  | eq _ t p => exact c.eq p (fr_congr t _ _)

end
end QS.CoreZero.Elim
