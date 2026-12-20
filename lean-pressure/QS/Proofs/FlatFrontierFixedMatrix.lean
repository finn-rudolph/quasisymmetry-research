module

public import QS.Proofs.FlatFrontierFixedRank
public import QS.Proofs.FlatFrontierDephase
import QS.Proofs.FlatFrontierRowBounds
import Mathlib.Topology.Instances.Matrix
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Tactic.FinCases

/-! E2b, row six without eliminating U. The coefficient on the source
jet is continuous in the compactified slope. At an end the remainder
and the second derivative correction both vanish. -/

@[expose] public section

namespace QS.FlatFixed

open Set Filter Topology Meridian FlatCollar FrontierStrip FrontierRows FrontierSeq
open scoped Matrix ContDiff

noncomputable section

def raw (W : Model) (θ γ : Plane → ℝ) (a : Fin 3 → ℝ) (w : Param × ℝ) : Three :=
  Matrix.of fun i => W.b 6 (w.1,w.2,a i) ᵥ* FrontierPair.shift θ γ (a i) (a 0) w

def weight (d : FlatCollar) (θ γ : Plane → ℝ) (p : Plane) (m : ℝ) : ℂ :=
  ((-slopeC d θ γ p (0,m)) ^ 6 * slopeQ d (0,m) : ℝ)

end

theorem raw_smooth {W : Model} {d : FlatCollar} {ε₀ ε : ℝ} {G : E3 → E3}
    {k : ℤ × ℤ} {θ γ : Plane → ℝ} (hw : FrontierRows.Valid W d ε₀ ε G k θ γ)
    (hθ : d.IsAngleLift ε₀ G k θ γ) (a : Fin 3 → ℝ) {p : Param} (hp : p ∈ boxP) :
    ContinuousAt (raw W θ γ a) (p,0) := by
  have hx : (0:ℝ) ∈ Icc 0 ε := ⟨le_rfl,hw.width.1.le⟩
  apply continuousAt_pi.mpr
  intro i
  have hb : ContDiffAt ℝ ∞ (fun w : Param × ℝ => W.b 6 (w.1,w.2,a i)) (p,0) :=
    (hw.b_smooth 6 hp (y := (0,a i)) hx).comp (p,0)
      (contDiffAt_fst.prodMk (contDiffAt_snd.prodMk contDiffAt_const))
  apply continuousAt_pi.mpr
  intro j
  simp only [raw,Matrix.of_apply,Matrix.vecMul,dotProduct]
  exact (ContDiffAt.sum (n := ∞) fun l _ => (contDiffAt_pi.mp hb l).mul
    (FrontierPair.shift_smooth hθ p ⟨hx.1,hx.2.trans hw.width.2⟩ (a i) (a 0) l j)).continuousAt

variable {d : FlatCollar} {ε : ℝ} {G : E3 → E3} {k : ℤ × ℤ} {θ γ : Plane → ℝ}
    (hθ : d.IsAngleLift ε G k θ γ) (hε : 0 < ε)
include hθ hε

theorem shift_signal (t : ℂ) (p : Plane) (m m₀ : ℝ) :
    dx (FrontierPair.diff θ γ m m₀) ((t,p),0) =
      signal θ γ p m - signal θ γ p m₀ := by
  have hd {f : Plane → ℝ} (hf : ∀ y : Plane, y.1 ∈ Icc 0 ε → ContDiffAt ℝ ∞ f y) (m : ℝ) :
      HasDerivAt (fun z => f (z,m)) (chartX f (0,m)) 0 :=
    (((hf (0,m) ⟨le_rfl,hε.le⟩).comp 0 (f := fun z => (z,m))
      (contDiffAt_id.prodMk contDiffAt_const)).differentiableAt (by simp)).hasDerivAt
  have H := (((hd hθ.smooth_θ m).sub (hd hθ.smooth_θ m₀)).const_mul p.1).sub
    (((hd hθ.smooth_γ m).sub (hd hθ.smooth_γ m₀)).const_mul p.2)
  exact H.deriv.trans (by unfold signal; ring)

theorem raw_end {W : Model} (hw : W.lead = principal d θ γ) {p : Plane} (he : p.2 = 0)
    (a : Fin 3 → ℝ) (t : ℂ) :
    raw W θ γ a ((t,p),0) =
      Matrix.diagonal (fun i => weight d θ γ p (a i)) * samples d θ γ p a := by
  ext i j
  rw [Matrix.diagonal_mul]
  have hb : W.b 6 ((t,p),0,a i) =
      ![weight d θ γ p (a i)*slopeG d θ γ p (0,a i),0,weight d θ γ p (a i)] := by
    rw [Model.b,hw]
    simp only [he,Complex.ofReal_zero,mul_zero,zero_smul,add_zero]
    rfl
  change (W.b 6 ((t,p),0,a i) ᵥ* FrontierPair.shift θ γ (a i) (a 0) ((t,p),0)) j = _
  rw [hb]
  fin_cases j
  all_goals
    simp [Matrix.vecMul,dotProduct,Fin.sum_univ_succ,FrontierPair.shift,
      shift_signal hθ hε,FrontierPair.u,he,samples,sampleRow]
    <;> ring

end QS.FlatFixed
