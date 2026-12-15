module

public import QS.Proofs.CoreZeroElimTiny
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
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

/-! Use the fit based at x only in estimating the background strain. Every comparison field in the pressure calculation retains its original parameters. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {W : Set E3} {X Y : VF}

def skewPart (b : Background) (X Y : VF) (x : E3) :=
  inner ℝ (X x) (spinMap b x (Y x))

theorem smallK (hw : b.Ready W) (hs : b.SmallFit W) (p : Sm b X) (s : Sm b Y) :
    Tiny b (dot X (D Y b.K) - skewPart b X Y) := by
  obtain ⟨V,o,a,sub,M,mp,fitEst⟩ := hs
  obtain ⟨A,ap,ax,ay⟩ := ((eventually_gt_atTop (0:ℝ)).and (p.bound.and s.bound)).exists
  refine ⟨A*(M*A),by positivity,?_⟩
  filter_upwards [o.mem_nhdsSet.mpr a,ax,ay,b.around_small mp,smoothK b] with x hx px py u kx z
  have g := fitEst x hx 0 ⟨le_rfl,period_pos.le⟩ 1 (by decide)
  rw [b.core.extended.action.zero _ (hw.within (sub hx)).1,norm_iteratedFDeriv_one] at g
  have m := size_pos b x
  have h := g.trans (mul_le_mul_of_nonneg_left (pow_le_of_le_one m u.1 (by decide : (2:ℕ) ≠ 0)) mp.le)
  change ‖inner ℝ (X x) (fderiv ℝ b.K x (Y x)) - inner ℝ (X x) (spinMap b x (Y x))‖ ≤ _
  have e : fderiv ℝ (b.K-fit b.K x) x (Y x) = fderiv ℝ b.K x (Y x) - spinMap b x (Y x) := by
    rw [fit,fderiv_sub (kx.differentiableAt (by simp)) (differentiableAt_rot _ _ _),
      sub_apply,fderiv_rot_apply,spin_eq]
  rw [← inner_sub_right,← e,Real.norm_eq_abs]
  apply (abs_real_inner_le_norm _ _).trans
  have t := ((fderiv ℝ (b.K-fit b.K x) x).le_opNorm (Y x)).trans
    (mul_le_mul h py (norm_nonneg _) (mul_nonneg mp.le m))
  exact (mul_le_mul px t (norm_nonneg _) ap.le).trans_eq (by unfold fixed; ring)

theorem small_entry (hw : b.Ready W) (hs : b.SmallFit W) (p : Sm b X) (s : Sm b Y)
    (e : ∀ᶠ x in 𝓝ˢ b.Γ, inner ℝ (X x) (b.B x) = 0)
    (t : Tilt b (dot b.K X)) :
    Tiny b (q b * dot X (D Y b.B) - skewPart b X Y) := by
  have n := (tiltN b).val.left ((rotN b).sm.dot (p.dir s))
  have l := (tiltL b).val.left ((rotL b).sm.dot (p.dir s))
  apply ((((smallK hw hs p s).sub (t.der s)).add n).add l).eq
  filter_upwards [p,smoothK b,smoothB b,near e,plane b] with x hx kx bx ex i
  have w : dot X b.B =ᶠ[𝓝 x] (fun _ => 0) := ex
  have d := fderiv_inner_apply ℝ (hx.differentiableAt (by simp))
    (bx.differentiableAt (by simp)) (Y x)
  change fderiv ℝ (dot X b.B) x (Y x) = _ at d
  rw [w.fderiv_eq,fderiv_const_apply,zero_apply] at d
  have k := fderiv_inner_apply ℝ (kx.differentiableAt (by simp))
    (hx.differentiableAt (by simp)) (Y x)
  change fderiv ℝ (dot b.K X) x (Y x) = _ at k
  rw [i.split,inner_add_left,inner_add_left,real_inner_smul_left,real_inner_smul_left,
    real_inner_smul_left,real_inner_comm _ (b.B x),real_inner_comm _ (fderiv ℝ b.K x (Y x))] at k
  simp only [Pi.sub_apply,Pi.add_apply,Pi.mul_apply,D,k]
  unfold dot D
  linear_combination q b x * d

theorem skew_pair (b : Background) (X Y : VF) (x) :
    skewPart b X Y x = -skewPart b Y X x := by
  unfold skewPart
  rw [real_inner_comm,skew]

theorem q_cancel {f : RF} (k : Tiny b (q b*f)) : Tiny b f := by
  have s : Sm b (q b)⁻¹ :=
    ((q_sm b).and (plane b)).mono fun _ h => h.1.inv h.2.q_ne
  exact (k.left s).eq ((plane b).mono fun _ h => inv_mul_cancel_left₀ h.q_ne _)

theorem tinyShear (hw : b.Ready W) (hs : b.SmallFit W) :
    Small b (shear b.B) := by
  have n {X} (p : Sm b X) :=
    small_entry hw hs (rotN b).sm p ((plane b).mono fun _ h => h.NB) (tiltN b)
  have l {X} (p : Sm b X) :=
    small_entry hw hs (rotL b).sm p ((plane b).mono fun _ h => h.LB) (tiltL b)
  have r : Tiny b (dot (N b) (D (N b) b.B) - dot (L b) (D (L b) b.B)) := by
    apply q_cancel
    apply ((n (rotN b).sm).sub (l (rotL b).sm)).eq
    refine Eventually.of_forall fun x => ?_
    simp only [Pi.sub_apply,Pi.mul_apply]
    linarith only [skew_pair b (N b) (N b) x,skew_pair b (L b) (L b) x]
  have i : Tiny b (dot (N b) (D (L b) b.B) + dot (L b) (D (N b) b.B)) := by
    apply q_cancel
    apply ((n (rotL b).sm).add (l (rotN b).sm)).eq
    refine Eventually.of_forall fun x => ?_
    simp only [Pi.sub_apply,Pi.add_apply,Pi.mul_apply,skew_pair b (N b) (L b) x]
    ring
  exact ⟨(naturalShear b).sm,r.complex.add (i.complex.mul (Sm.cnst Complex.I))⟩

theorem Geometry.full (hw : b.Ready W) (hs : b.SmallFit W) :
    Geometry b (ep b) (Elim.alpha b) := by
  have s := tinyShear hw hs
  have k := invSpeed b
  have p := (plane b).mono fun _ h => h.eN
  have q := (plane b).mono fun _ h => h.eL
  refine ⟨(rotN b).sm,(rotL b).sm,(naturalShear b).up (by decide),s,?_,naturalE b,
    naturalAlpha b,alphaK b,⟨(naturalE b).sm.applyTo (smoothK _),?_⟩,?_,p,q⟩
  · intro x hx
    obtain ⟨M,_,h⟩ := s.bound
    have i : ‖shear b.B x‖ ≤ M * size b.Ψ x := core h hx x
    rw [b.flat_size x hx,mul_zero] at i
    exact norm_le_zero_iff.mp i
  · apply ((tiltN b).val.complex.add ((tiltL b).val.complex.mul (Sm.cnst Complex.I))).eq
    exact Eventually.of_forall fun _ _ => by
      simp only [fixed,liftR,Pi.add_apply,Pi.mul_apply,dot,applyTo,ep,ii,times,
        add_apply,smul_apply,smul_eq_mul,covector,Function.comp_apply,flat_eq,real_inner_comm (b.K _)]
  refine ⟨_,_,(Sm.cnst Complex.I).mul (show Sm b (-(speed b)⁻¹) from k.mono fun _ h => h.neg).complex,k.complex,?_⟩
  filter_upwards [plane b] with x hx
  have h := hx.tiltN
  have g := hx.tiltL
  unfold dot D N L at h g
  simp only [spinP,ep,times,ii,covector,Function.comp_apply,flat_eq,Pi.add_apply,
    Pi.mul_apply,add_apply,smul_apply,smul_eq_mul,liftR,Pi.neg_apply,
    real_inner_comm (b.K x),h,g,Pi.inv_apply,N,L]
  push_cast
  ring

end
end QS.CoreZero.Elim
