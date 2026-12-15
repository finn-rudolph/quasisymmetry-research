module

public import QS.Proofs.CoreZeroElimPlane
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

/-! The transverse components of K and their first spatial derivatives are bounded by the primitive size, without selection of an orbit. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

def Tiny (b : Background) (f : RF) := Bound b (fixed f) (fixed (size b.Ψ))

variable {b : Background} {X Y : VF} {f g : RF} {W : Set E3}

theorem size_pos (b : Background) (x : E3) : 0 ≤ size b.Ψ x :=
  add_nonneg (norm_nonneg _) (norm_nonneg (fderiv ℝ (fderiv ℝ b.Ψ) x))

theorem Tiny.eq (p : Tiny b f) (e : f =ᶠ[𝓝ˢ b.Γ] g) : Tiny b g :=
  Bound.eq p (e.mono fun _ h _ => h)

theorem Tiny.add (p : Tiny b f) (q : Tiny b g) : Tiny b (f+g) := Bound.add p q
theorem Tiny.sub (p : Tiny b f) (q : Tiny b g) : Tiny b (f-g) := Bound.sub p q

theorem Tiny.left (p : Tiny b f) (s : Sm b g) : Tiny b (g*f) := by
  obtain ⟨M,mp,m⟩ := ((eventually_gt_atTop (0:ℝ)).and s.bound).exists
  obtain ⟨D,dp,d⟩ := p
  refine ⟨M*D,by positivity,?_⟩
  filter_upwards [m,d] with x mx dx z
  change ‖g x * f x‖ ≤ _
  rw [norm_mul,mul_assoc]
  exact mul_le_mul mx (dx z) (norm_nonneg _) mp.le

theorem Tiny.complex (p : Tiny b f) :
    Bound b (fixed (liftR f)) (fixed (size b.Ψ)) := by
  obtain ⟨M,mp,h⟩ := p
  refine ⟨M,mp,?_⟩
  filter_upwards [h] with x hx z
  change ‖(↑(f x) : ℂ)‖ ≤ _
  rw [Complex.norm_real]
  exact hx z

theorem tinyD (b : Background) (s : Sm b X) : Tiny b (D X b.Ψ) := by
  obtain ⟨M,p,q⟩ := ((eventually_gt_atTop (0:ℝ)).and s.bound).exists
  refine ⟨M,p,?_⟩
  filter_upwards [q] with x hx z
  apply ((fderiv ℝ b.Ψ x).le_opNorm (X x)).trans
  rw [mul_comm]
  exact mul_le_mul hx (le_add_of_nonneg_right (norm_nonneg (fderiv ℝ (fderiv ℝ b.Ψ) x)))
    (norm_nonneg _) p.le

theorem tinyDD (b : Background) (s : Sm b X) (t : Sm b Y) :
    Tiny b (D X (D Y b.Ψ)) := by
  let a : RF := fun x => fderiv ℝ (fderiv ℝ b.Ψ) x (X x) (Y x)
  have h : Tiny b a := by
    obtain ⟨M,p,hx,hy⟩ := ((eventually_gt_atTop (0:ℝ)).and (s.bound.and t.bound)).exists
    refine ⟨M*M,by positivity,?_⟩
    filter_upwards [hx,hy] with x px py z
    let d := fderiv ℝ (fderiv ℝ b.Ψ) x
    have k := (d (X x)).le_opNorm (Y x)
    refine k.trans ((mul_le_mul ((d.le_opNorm _).trans
      (mul_le_mul_of_nonneg_left px (norm_nonneg _))) py (norm_nonneg _)
      (mul_nonneg (norm_nonneg _) p.le)).trans ?_)
    rw [mul_assoc,mul_comm ‖d‖]
    exact mul_le_mul_of_nonneg_left (le_add_of_nonneg_left (norm_nonneg _)) (by positivity)
  apply (h.add (tinyD b (t.dir s))).eq
  filter_upwards [t,smoothΨ b] with x tx qx
  exact (d_d X tx qx).symm

structure Tilt (b : Background) (f : RF) : Prop where
  val : Tiny b f
  der : ∀ {X}, Sm b X → Tiny b (D X f)

theorem Tilt.prim (s : Sm b Y) (u : Sm b g) (e : g*D Y b.Ψ =ᶠ[𝓝ˢ b.Γ] f) :
    Tilt b f := by
  refine ⟨((tinyD b s).left u).eq e,?_⟩
  intro X t
  apply (((tinyDD b t s).left u).add ((tinyD b s).left (u.dir t))).eq
  filter_upwards [u,(smoothΨ b).dir s,near e] with x hx sx ex
  have a : g*D Y b.Ψ =ᶠ[𝓝 x] f := ex
  rw [D,← a.fderiv_eq,fderiv_mul (hx.differentiableAt (by simp))
    (sx.differentiableAt (by simp))]
  simp [D,mul_comm]

theorem tiltN (b : Background) : Tilt b (dot b.K (N b)) :=
  Tilt.prim (rotL b).sm (invSpeed b) ((plane b).mono fun _ h => h.tiltN.symm)

theorem tiltL (b : Background) : Tilt b (dot b.K (L b)) :=
  Tilt.prim (rotN b).sm (g := -(speed b)⁻¹) ((invSpeed b).mono fun _ h => h.neg)
    ((plane b).mono fun _ h => h.tiltL.symm)

end
end QS.CoreZero.Elim
