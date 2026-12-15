module

public import QS.Proofs.CoreZeroElimMod
public import QS.Proofs.CoreZeroElimResolve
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
import Mathlib.Tactic.Linarith

/-! Longitudinal projection and the skew connection of the orthonormal normal plane. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable (b : Background)

def ax (X : VF) := proj (N b) X
def ay (X : VF) := proj (L b) X
def atime (X : VF) := (sq b)⁻¹ * proj b.B X
def jx := CoreZero.bracket b.B (N b)
def jy := CoreZero.bracket b.B (L b)

theorem rotJx : Rot b 3 (jx b) :=
  ((rotB b).up (by decide)).comm (rotN b) (by decide)
theorem rotJy : Rot b 3 (jy b) :=
  ((rotB b).up (by decide)).comm (rotL b) (by decide)

variable {b} {X Y Z : VF} {k : ℕ}

theorem Rot.ax (s : Rot b k X) (e : 2 ≤ k) : Natural b k (ax b X) := ((rotN b).up e).dot s
theorem Rot.ay (s : Rot b k X) (e : 2 ≤ k) : Natural b k (ay b X) := ((rotL b).up e).dot s
theorem Rot.atime (s : Rot b k X) (e : 1 ≤ k) : Natural b k (atime b X) :=
  ((((nsq b).inv (sq_unit b)).up e)).mul (((rotB b).up e).dot s)

theorem resolveAct (b : Background) (X : VF) (u : F) :
    Same b (act X u)
      (fixed (ax b X)*xx b u + fixed (ay b X)*yy b u + fixed (atime b X)*dd b u) :=
  act_res b X u

theorem dot_const (p : Sm b X) (q : Sm b Y) (a : ℝ)
    (e : ∀ᶠ x in 𝓝ˢ b.Γ, dot X Y x = a) (Z : VF) :
    ∀ᶠ x in 𝓝ˢ b.Γ, inner ℝ (X x) (D Z Y x) + inner ℝ (Y x) (D Z X x) = 0 := by
  have h : dot X Y =ᶠ[𝓝ˢ b.Γ] fun _ => a := e
  filter_upwards [p,q,near h] with x sx sy t
  have d : fderiv ℝ (dot X Y) x (Z x) = 0 := by
    rw [(show dot X Y =ᶠ[𝓝 x] fun _ => a from t).fderiv_eq,fderiv_const_apply,zero_apply]
  unfold dot at d
  rw [fderiv_inner_apply ℝ (sx.differentiableAt (by simp)) (sy.differentiableAt (by simp)),
    real_inner_comm (Y x) _] at d
  exact d

structure Ortho (b : Background) (x : E3) : Prop where
  plane : Plane b x
  n : inner ℝ (N b x) (D b.B (N b) x) = 0
  l : inner ℝ (L b x) (D b.B (L b) x) = 0
  skewNL : inner ℝ (N b x) (D b.B (L b) x) + inner ℝ (L b x) (D b.B (N b) x) = 0
  bn : inner ℝ (b.B x) (D b.B (N b) x) + inner ℝ (N b x) (grad b x) = 0
  bl : inner ℝ (b.B x) (D b.B (L b) x) + inner ℝ (L b x) (grad b x) = 0

theorem ortho (b : Background) : ∀ᶠ x in 𝓝ˢ b.Γ, Ortho b x := by
  have n := (rotN b).sm
  have l := (rotL b).sm
  have m := smoothB b
  filter_upwards [plane b,dot_const n n 1 ((plane b).mono fun _ h => h.NN) b.B,
    dot_const l l 1 ((plane b).mono fun _ h => h.LL) b.B,
    dot_const n l 0 ((plane b).mono fun _ _ => (real_inner_comm _ _).trans
      (inner_cross_self_right _ _)) b.B,
    dot_const m n 0 ((plane b).mono fun _ h => (real_inner_comm _ _).trans h.NB) b.B,
    dot_const m l 0 ((plane b).mono fun _ h => (real_inner_comm _ _).trans h.LB) b.B]
      with x hx a d g e f
  exact ⟨hx,by linarith only [a],by linarith only [d],g,e,f⟩

variable {x : E3}

theorem Ortho.rows (s : Ortho b x) :
    ax b (jx b) x = -nn b x ∧ ay b (jy b) x = -ll b x ∧
    ay b (jx b) x + ax b (jy b) x = -ln b x - nl b x := by
  simp only [ax,ay,jx,jy,CoreZero.bracket,Pi.sub_apply,proj,liftR,nn,ll,ln,nl,dot,
    inner_sub_right,s.n,s.l,zero_sub,Complex.ofReal_neg,Complex.ofReal_sub]
  rw [eq_neg_of_add_eq_zero_left s.skewNL,Complex.ofReal_neg]
  exact ⟨trivial,trivial,by ring⟩

theorem Ortho.flows (s : Ortho b x) :
    ax b (jx b) x + flow b (N b) (N b) x = -(nn b x + nn b x) ∧
    ay b (jy b) x + flow b (L b) (L b) x = -(ll b x + ll b x) ∧
    ax b (jy b) x + flow b (N b) (L b) x = -(nl b x + nl b x) ∧
    ay b (jx b) x + flow b (L b) (N b) x = -(ln b x + ln b x) ∧
    flow b (L b) b.B x = 0 := by
  have h := s.bl
  rw [real_inner_comm (grad b x),s.plane.gradL,add_zero] at h
  simp only [ax,ay,jx,jy,CoreZero.bracket,Pi.sub_apply,proj,liftR,nn,ll,ln,nl,dot,
    flow,stretchB,inner_sub_right,Complex.ofReal_sub]
  rw [real_inner_comm (N b x) (D b.B (N b) x),real_inner_comm (L b x) (D b.B (L b) x),
    real_inner_comm (L b x) (D b.B (N b) x),real_inner_comm (N b x) (D b.B (L b) x),
    real_inner_comm (b.B x) (D b.B (L b) x),h,show D b.B b.B = grad b from rfl,
    real_inner_comm (grad b x) (L b x),s.plane.gradL]
  rw [eq_neg_of_add_eq_zero_left s.skewNL]
  simp only [s.n,s.l,Complex.ofReal_neg,Complex.ofReal_zero]
  exact ⟨by ring,by ring,by ring,by ring,by ring⟩

end
end QS.CoreZero.Elim
