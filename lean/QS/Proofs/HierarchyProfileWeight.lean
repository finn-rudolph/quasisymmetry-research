module

public import QS.Proofs.HierarchyProfileTaylor
import QS.Proofs.ProfilePartials
import Mathlib.Analysis.SpecialFunctions.Log.Deriv

/-! Taylor derivatives of the actual profile weight in terms of its logarithmic
derivatives. Multiplication by the weight keeps its sign and normalization. -/

@[expose] public section

namespace QS.ProfileJet.Weight

open DirectionalJets
open scoped ContDiff Topology

inductive Sym
  | weight
  | logJet (i j : ℕ)

def shift : Axis → Sym → JetPoly Sym
  | .f,.weight => .atom .weight * .atom (.logJet 1 0)
  | .g,.weight => .atom .weight * .atom (.logJet 0 1)
  | .f,.logJet i j => .atom (.logJet (i+1) j)
  | .g,.logJet i j => .atom (.logJet i (j+1))

def jets (i j : ℕ) : JetPoly Sym := (List.replicate i Axis.f ++ List.replicate j Axis.g).foldr
  (fun d e => e.diff (shift d)) (.atom .weight)

noncomputable def val (w : Plane → ℝ) : Sym → Plane → ℝ
  | .weight => w
  | .logJet i j => partialFG (logProfile w) i j

theorem partial_weight {h w : Plane → ℝ} (hp : IsFormalProfile h w) (i j : ℕ) :
    partialFG w i j (1,0) = (jets i j).value (fun k => val w k (1,0)) := by
  have hL : ContDiffAt ℝ ∞ (logProfile w) (1,0) :=
    (hp.contDiffAt_w.div_const _).log (div_ne_zero hp.w_ne_zero hp.w_ne_zero)
  have reg (k : Sym) : ContDiffAt ℝ ∞ (val w k) (1,0) := by
    cases k with
    | weight => exact hp.contDiffAt_w
    | logJet a b => exact smooth_partial a b hL
  have dl (v : Plane) : dir v w =ᶠ[nhds (1,0)] fun p => w p * dir v (logProfile w) p := by
    filter_upwards [((hp.contDiffAt_w.of_le (m := 1) (by simp)).eventually (by simp)),
      hp.contDiffAt_w.continuousAt.eventually_ne hp.w_ne_zero] with y hy hn
    rw [dir,dir,fderiv_logProfile_apply (hy.differentiableAt (by simp)) hp.w_ne_zero hn]
    field_simp
  have derivs (d : Axis) (k : Sym) : dir (vec d) (val w k) =ᶠ[nhds (1,0)]
      JetPoly.evalFun (val w) (shift d k) := by
    cases k with
    | logJet a b => cases d <;> first | exact dir_X a b hL | exact dir_Y a b hL
    | weight =>
      cases d
      · change dir X w =ᶠ[_] fun p => w p * partialFG (logProfile w) 1 0 p
        simpa only [partialFG_one_zero,dir,X] using dl X
      · change dir Y w =ᶠ[_] fun p => w p * partialFG (logProfile w) 0 1 p
        simpa only [partialFG_zero_one,dir,Y] using dl Y
  have eq := (JetPoly.word_eval vec shift reg derivs (List.replicate i Axis.f ++ List.replicate j Axis.g)
    (.atom .weight)).self_of_nhds
  rw [partial_word i j (hp.contDiffAt_w.of_le (by simp))]
  have he : JetPoly.evalFun (val w) (.atom .weight) = w := rfl
  simpa only [he,jets,dirs,vec,List.map_append,List.map_replicate,JetPoly.evalFun] using eq

end QS.ProfileJet.Weight
