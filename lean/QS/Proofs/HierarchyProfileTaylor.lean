module

public import QS.Proofs.ProfileJetCalculus
public import QS.Defs.Levels
import QS.Proofs.ProfilePartials
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Tactic.Ring

/-! Equation (3) of M145, obtained by symbolic differentiation of the actual smooth
profile defect. The argument works to any finite order at the single profile point. -/

@[expose] public section

namespace QS.ProfileJet

open DirectionalJets
open scoped ContDiff Topology

inductive Letter
  | h (i j : ℕ)
  | L (i j : ℕ)
  | G

def step : Axis → Letter → JetPoly Letter
  | .f, .h i j => .atom (.h (i+1) j)
  | .g, .h i j => .atom (.h i (j+1))
  | .f, .L i j => .atom (.L (i+1) j)
  | .g, .L i j => .atom (.L i (j+1))
  | .f, .G => 0
  | .g, .G => 1

def defect : JetPoly Letter :=
  .atom (.h 0 1) - .atom .G * .atom (.L 1 0) - .atom (.h 0 0) * .atom (.L 0 1)

noncomputable def letter (h w : Plane → ℝ) : Letter → Plane → ℝ
  | .h i j => partialFG h i j
  | .L i j => partialFG (logProfile w) i j
  | .G => Prod.snd

def profileDerivative (i j : ℕ) : JetPoly Letter :=
  (List.replicate i Axis.f ++ List.replicate j Axis.g).foldr (fun d e => e.diff (step d)) defect

theorem value_profileDerivative {h w : Plane → ℝ} (hp : IsFormalProfile h w) (i j : ℕ) :
    (profileDerivative i j).value (fun s => letter h w s (1,0)) = 0 := by
  have hL : ContDiffAt ℝ ∞ (logProfile w) (1,0) :=
    (hp.contDiffAt_w.div_const _).log (div_ne_zero hp.w_ne_zero hp.w_ne_zero)
  have reg (s : Letter) : ContDiffAt ℝ ∞ (letter h w s) (1,0) := by
    cases s with
    | h a b => exact smooth_partial a b hp.contDiffAt_h
    | L a b => exact smooth_partial a b hL
    | G => exact contDiffAt_snd
  have derivs (d : Axis) (s : Letter) : dir (vec d) (letter h w s) =ᶠ[nhds ((1:ℝ),(0:ℝ))]
      JetPoly.evalFun (letter h w) (step d s) := by
    cases d <;> cases s with
    | h i j => first | exact dir_X i j hp.contDiffAt_h | exact dir_Y i j hp.contDiffAt_h
    | L i j => first | exact dir_X i j hL | exact dir_Y i j hL
    | G => exact Filter.Eventually.of_forall (fun y => by
        change fderiv ℝ Prod.snd y _ = _
        rw [fderiv_snd]
        norm_num [vec,X,Y,JetPoly.evalFun,JetPoly.value,step,OfNat.ofNat])
  have hd : JetPoly.evalFun (letter h w) defect = profileDefect h w := by
    funext y
    change _ + -_ + -_ = _ - _ - _
    simp only [JetPoly.evalFun,JetPoly.value,letter,profileDefect,partialFG_zero_zero,sub_eq_add_neg]
  have he := JetPoly.word_eval vec step reg derivs (List.replicate i Axis.f ++ List.replicate j Axis.g) defect
  have hreg := (JetPoly.smooth reg defect).of_le (m := ((i+j : ℕ) : ℕ∞ω)) (by simp)
  rw [← JetPoly.evalFun,profileDerivative,← he.self_of_nhds]
  simp only [List.map_append,List.map_replicate,vec]
  change word (dirs i j) _ (1,0) = 0
  rw [← partial_word i j hreg,hd]
  exact hp.relation i j

theorem hessian {h w : Plane → ℝ} (hp : IsFormalProfile h w) (h0 : h (1,0) = 0) :
    partialFG h 0 1 (1,0) = 0 ∧
    partialFG h 1 1 (1,0) = partialFG h 1 0 (1,0) * partialFG (logProfile w) 0 1 (1,0) ∧
    partialFG h 0 2 (1,0) = partialFG (logProfile w) 1 0 (1,0) := by
  have hz : partialFG h 0 1 (1,0) = 0 := by simpa [partialFG_zero_zero,profileDefect,h0] using hp.relation 0 0
  have A := value_profileDerivative hp 1 0
  have B := value_profileDerivative hp 0 1
  change partialFG h 1 1 (1,0) + -( (0:ℚ) * partialFG (logProfile w) 1 0 (1,0) + (0:ℝ) * _) +
    -(partialFG h 1 0 (1,0) * partialFG (logProfile w) 0 1 (1,0) + partialFG h 0 0 (1,0) * _) = 0 at A
  change partialFG h 0 2 (1,0) + -( (1:ℚ) * partialFG (logProfile w) 1 0 (1,0) + (0:ℝ) * _) +
    -(partialFG h 0 1 (1,0) * partialFG (logProfile w) 0 1 (1,0) + partialFG h 0 0 (1,0) * _) = 0 at B
  simpa [partialFG_zero_zero,h0,hz,← sub_eq_add_neg,sub_eq_zero] using And.intro hz (And.intro A B)

end QS.ProfileJet
