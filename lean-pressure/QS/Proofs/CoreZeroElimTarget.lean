module

public import QS.Proofs.CoreZeroElimFrozen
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
import Mathlib.Tactic.NormNum

/-! Identify Π₁₆ exactly with the frozen test Z⁷(−iY)⁸X and keep the normalization common at all three degrees. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

def sig (b : Background) (j : ℕ) :=
  List.replicate 7 (zo b) ++ (List.replicate 8 (yo b) ++ List.replicate (j-15) (basis (N b)))

def factor : C := fun _ => (Nat.factorial 16 : ℂ)⁻¹
def pick (b : Background) (j : ℕ) (f : F) := fixed factor * fr (sig b j) f

variable (b : Background)

theorem factor_nat {n} : Natural b n factor := Natural.const _

theorem factor_unit : UnitAt b factor := by
  intro x hx
  exact inv_ne_zero (Nat.cast_ne_zero.mpr (Nat.factorial_ne_zero 16))

theorem liveSig (j) : Live b (sig b j) := by
  have p := SlotSm.basis (rotN b).sm
  have q : SlotSm b (yo b) := (SlotSm.basis (rotL b).sm).mult (Sm.cnst (-Complex.I))
  have k : SlotSm b (zo b) := (p.add q).mult (Sm.cnst _)
  intro a ha
  simp only [sig,List.mem_append,List.mem_replicate] at ha
  rcases ha with ⟨_,rfl⟩|⟨_,rfl⟩|⟨_,rfl⟩
  · exact k
  · exact q
  · exact p

theorem projected_order : Row b 0 b.projected :=
  ((aRight b (variations b)).dot (rotN b).sm).eq
    (Eventually.of_forall fun _ _ => congrArg Complex.ofReal (real_inner_comm _ _))

theorem frozen_sig {f : C} {x : E3} (s : ∀ᶠ y in 𝓝 x, ContDiffAt ℝ ∞ f y) :
    frozen x (sig b 16) f x =
      (dzeta (N b x) (L b x))^[7] ((along (L b x))^[8] (along (N b x) f)) x := by
  have k : frozen x (List.replicate (16-15) (basis (N b))) f = along (N b x) f :=
    step_basis _ _ _
  have t : ∀ᶠ y in 𝓝 x, ContDiffAt ℝ ∞ (along (N b x) f) y :=
    s.mono fun _ h => (h.fderiv_right (m := ∞) (by simp)).clm_apply contDiffAt_const
  have e := (frozen_y b 8 t).1
  have i : (-Complex.I)^8 = 1 := by
    rw [show 8 = 2*4 from rfl,pow_mul,neg_sq,Complex.I_sq]
    norm_num
  rw [i,show (fun _ : E3 => (1:ℂ)) = 1 from rfl,one_mul] at e
  rw [sig,frozen_append,frozen_append,k,(frozen_eq e _).eq_of_nhds,frozen_z]

theorem amplitude_eq : Same b (pick b 16 b.projected) b.amplitude := by
  filter_upwards [near ((projected_order b).sm (input b))] with x hx z
  have s := hx.mono fun _ h => h z
  rw [pick,Pi.mul_apply,Pi.mul_apply,fr_eval z s,frozen_sig b s]
  exact (mul_comm _ _).trans (div_eq_mul_inv _ _).symm

theorem amplitude_sm : Smooth b b.amplitude :=
  ((((projected_order b).sm (input b)).fr (liveSig b 16)).mul (Sm.cnst _)).eq (amplitude_eq b)

end
end QS.CoreZero.Elim
