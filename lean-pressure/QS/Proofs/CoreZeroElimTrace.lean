module

public import QS.Proofs.CoreZeroElimAction
import QS.Proofs.CoreVariationSecond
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

/-! Take the trace in the physical orthogonal frame. Use the magnetic derivative in the longitudinal summand. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {x : E3} {A : V}

theorem Plane.trace (s : Plane b x) (Y : VF) :
    divergence Y x = (inner ℝ (b.B x) (b.B x))⁻¹ * inner ℝ (b.B x) (D b.B Y x) +
      inner ℝ (N b x) (D (N b) Y x) + inner ℝ (L b x) (D (L b) Y x) := by
  have a (i : Fin 3) :
      partialDeriv Y x i i =
        (b.B x i * (inner ℝ (b.B x) (b.B x))⁻¹) * D b.B Y x i +
        N b x i * D (N b) Y x i + L b x i * D (L b) Y x i := by
    rw [partialDeriv,s.expand (EuclideanSpace.single i 1),map_add,map_add,map_smul,map_smul,
      map_smul,PiLp.add_apply,PiLp.add_apply,PiLp.smul_apply,PiLp.smul_apply,PiLp.smul_apply]
    simp [EuclideanSpace.inner_single_left,D]
  rw [divergence_eq_sum3,a,a,a]
  simp only [inner_eq_coords (b.B x) (D b.B Y x),inner_eq_coords (N b x) (D (N b) Y x),
    inner_eq_coords (L b x) (D (L b) Y x)]
  ring

def divF (A : V) := rc fun z => divergence (A z)

theorem lin_div (p : VSm b A) (q : Lin b 3 0 (divF A))
    (r : Lin b 3 0 (dotF (move b.B A) b.B))
    (n : Lin b 3 0 (dotF A (D (N b) (N b)))) (l : Lin b 3 0 (dotF A (D (L b) (L b)))) :
    Lin b 3 0 (xx b (dotF A (N b)) + yy b (dotF A (L b))) := by
  apply (((q.sub (r.mul (((nsq b).inv (sq_unit b)).up (by decide)))).add n).add l).eq
  apply Same.trans _ ((dot_dir p (rotN b).sm (N b)).add (dot_dir p (rotL b).sm (L b))).symm
  filter_upwards [plane b] with x h z
  simp only [divF,rc,dotF,sq,liftR,fixed,dot,move,Pi.add_apply,Pi.mul_apply,
    Pi.sub_apply,Pi.inv_apply,h.trace]
  push_cast
  ring

theorem lin_divV (b : Background) :
    Lin b 3 0 (xx b b.projected + yy b (eta b)) := by
  have k : Lin b 3 0 (divF (right b)) := by
    apply Lin.zero.eq
    filter_upwards [plane b] with x hx z
    have h : divergence (right b z) x = 0 := (setting b).divergence_varV _ _ hx.1
    simp [divF,rc,h]
  have m : Lin b 3 0 (dotF (move b.B (right b)) b.B) :=
    (((((rotB b).up (by decide : 1 ≤ 3)).rightB le_rfl).neg).sub
      (lin_dd_left (rotGrad b))).eq (move_right b b.B).symm
  have a := lin_div (rightVSm b) k m (((rotN b).dir (rotN b) (by decide)).right le_rfl)
    (((rotL b).dir (rotL b) (by decide)).right le_rfl)
  exact a.eq (((v_same b).symm.dir (N b)).add (Same.refl _))

theorem div_left (b : Background) : Lin b 3 0 (divF (left b)) := by
  have k := (rotK b).up (by decide : 1 ≤ 3)
  have g := (((rotK b).dir (rotB b) le_rfl).up (by decide : 2 ≤ 3)).left (by decide)
  apply (((k.right le_rfl).add (k.leftB le_rfl)).sub g |>.mul
    (((naturalPair b).inv (unitPair b)).up (by decide))).eq
  filter_upwards [plane b,smoothK b] with x hx sx z
  have v := (setting b).pairing_mul_divergence_varU (fitOrigin b.K z) (fitAxis b.K z) hx.1
  have t := fderiv_inner_apply ℝ ((setting b).dB hx.1)
    (sx.differentiableAt (by simp)) (left b z x)
  change fderiv ℝ (angularPairing b.B b.K) x _ = _ at t
  change angularPairing b.B b.K x * divergence (left b z) x =
    inner ℝ (b.K x) (right b z x) + fderiv ℝ (angularPairing b.B b.K) x (left b z x) -
      lieMagneticForm b.B b.K x (left b z x) at v
  rw [t,lieMagneticForm,real_inner_comm (b.K x)] at v
  have u : ↑(angularPairing b.B b.K x) * (↑(divergence (left b z) x) : ℂ) =
      ↑(inner ℝ (b.K x) (right b z x)) + ↑(inner ℝ (b.K x)
        (fderiv ℝ b.B x (left b z x))) - ↑(inner ℝ (fderiv ℝ b.B x (b.K x)) (left b z x)) := by
    rw [← Complex.ofReal_mul,v]
    push_cast
    ring
  apply mul_left_cancel₀ (Complex.ofReal_ne_zero.mpr ((setting b).pairing_ne x hx.1))
  change ↑(angularPairing b.B b.K x) * ((↑(angularPairing b.B b.K x) : ℂ)⁻¹ * _) = _
  rw [mul_inv_cancel_left₀ (Complex.ofReal_ne_zero.mpr ((setting b).pairing_ne x hx.1))]
  exact u.symm

theorem lin_divU (b : Background) :
    Lin b 3 0 (xx b (uN b) + yy b (psi b)) :=
  lin_div (leftVSm b) (div_left b) (lin_move_left ((rotB b).up (by decide)))
    (((rotN b).dir (rotN b) (by decide)).left (by decide))
    (((rotL b).dir (rotL b) (by decide)).left (by decide))

theorem divU (b : Background) :
    Lin b 3 0 (op (yo b) (psi b) - fixed (ii*(c b)⁻¹)*xx b (phi b)) := by
  have g := (nc b).inv (c_unit b)
  have s := ((un_eq b).dir (N b)).trans (act_mul g.sm ((phi_order b).sm (input _)) (N b))
  have e := (lin_divU b).eq (s.add (Same.refl _))
  have h := (Lin.var (b := b) .u).mul (g.dir (rotN b) (by decide))
  apply ((e.sub h).mul (show Natural b 3 (-ii) from Natural.i.neg)).eq
  rw [op_y,show fixed (ii*(c b)⁻¹) = fixed ii*fixed (c b)⁻¹ from rfl,
    show fixed (-ii) = -fixed ii from rfl]
  unfold xx yy
  exact Eventually.of_forall fun x z => by
    simp only [Pi.add_apply,Pi.sub_apply,Pi.mul_apply,Pi.neg_apply]
    ring

theorem divV (b : Background) :
    Lin b 3 0 (op (yo b) (eta b) - fixed ii*xx b b.projected) := by
  apply ((lin_divV b).mul (show Natural b 3 (-ii) from Natural.i.neg)).eq
  rw [op_y,show fixed (-ii) = -fixed ii from rfl]
  unfold yy
  exact Eventually.of_forall fun x z => by
    simp only [Pi.add_apply,Pi.sub_apply,Pi.mul_apply,Pi.neg_apply]
    ring

end
end QS.CoreZero.Elim
