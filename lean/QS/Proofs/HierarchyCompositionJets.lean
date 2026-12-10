module

public import QS.Proofs.HierarchyProfileTaylor
public import QS.Defs.Tube
import QS.Proofs.ProfilePartials
import Mathlib.Analysis.Calculus.FDeriv.Prod

/-! The chain rule for Taylor coefficients of a two-variable profile composed with
two transverse fields. The component functions need only be smooth at the fibre centre. -/

@[expose] public section

namespace QS.ProfileJet.Composition

open DirectionalJets
open scoped ContDiff Topology

inductive Sym
  | u (i j : ℕ)
  | v (i j : ℕ)
  | profile (i j : ℕ)

def shift : Axis → Sym → JetPoly Sym
  | .f,.u i j => .atom (.u (i+1) j)
  | .g,.u i j => .atom (.u i (j+1))
  | .f,.v i j => .atom (.v (i+1) j)
  | .g,.v i j => .atom (.v i (j+1))
  | d,.profile i j =>
    let a := if d matches .f then 1 else 0
    let b := if d matches .g then 1 else 0
    .atom (.profile (i+1) j) * .atom (.u a b) + .atom (.profile i (j+1)) * .atom (.v a b)

noncomputable def val (h u v : Plane → ℝ) : Sym → Plane → ℝ
  | .u i j => partialFG u i j
  | .v i j => partialFG v i j
  | .profile i j => fun y => partialFG h i j (u y,v y)

def coefficient (i j : ℕ) : JetPoly Sym := (List.replicate i Axis.f ++ List.replicate j Axis.g).foldr
  (fun d e => e.diff (shift d)) (.atom (.profile 0 0))

private theorem dir_comp_pair {p : Plane} {h u v : Plane → ℝ} {d : Plane}
    (hf : ContDiffAt ℝ ∞ h (u p,v p)) (hu : ContDiffAt ℝ ∞ u p) (hv : ContDiffAt ℝ ∞ v p) (i j : ℕ) :
    dir d (fun y => partialFG h i j (u y,v y)) =ᶠ[nhds p] fun y =>
      partialFG h (i+1) j (u y,v y) * dir d u y + partialFG h i (j+1) (u y,v y) * dir d v y := by
  let pair := fun y => (u y,v y)
  have hc : ContinuousAt pair p := hu.continuousAt.prodMk hv.continuousAt
  have hz (r : Plane → ℝ) (z : Plane) (h : ContDiffAt ℝ ∞ r z) :
      ∀ᶠ y in nhds z, DifferentiableAt ℝ r y :=
    ((h.of_le (m := 1) (by simp)).eventually (by simp)).mono (fun _ hy => hy.differentiableAt (by simp))
  filter_upwards [hz u p hu,hz v p hv,hc.tendsto.eventually (hz _ _ (smooth_partial i j hf)),
    hc.tendsto.eventually (dir_X i j hf),hc.tendsto.eventually (dir_Y i j hf)] with y du dv dh dx dy
  change fderiv ℝ (partialFG h i j ∘ pair) y d = _
  rw [(dh.hasFDerivAt.comp y (du.hasFDerivAt.prodMk dv.hasFDerivAt)).fderiv]
  change fderiv ℝ (partialFG h i j) (pair y) (dir d u y,dir d v y) = _
  rw [fderiv_apply_partialFG,partialFG_one_zero,partialFG_zero_one]
  change dir d u y * dir X (partialFG h i j) (pair y) + dir d v y * dir Y (partialFG h i j) (pair y) = _
  rw [dx,dy]
  ring

theorem partial_comp {p : Plane} {h u v : Plane → ℝ} (hf : ContDiffAt ℝ ∞ h (u p,v p))
    (hu : ContDiffAt ℝ ∞ u p) (hv : ContDiffAt ℝ ∞ v p) (i j : ℕ) :
    partialFG (fun y => h (u y,v y)) i j p = (coefficient i j).value (fun s => val h u v s p) := by
  have reg (s : Sym) : ContDiffAt ℝ ∞ (val h u v s) p := by
    cases s with
    | u i j => exact smooth_partial i j hu
    | v i j => exact smooth_partial i j hv
    | profile i j => exact (smooth_partial i j hf).comp p (hu.prodMk hv)
  have derivs (d : Axis) (s : Sym) : dir (vec d) (val h u v s) =ᶠ[nhds p]
      JetPoly.evalFun (val h u v) (shift d s) := by
    cases d <;> cases s with
    | u i j => first | exact dir_X i j hu | exact dir_Y i j hu
    | v i j => first | exact dir_X i j hv | exact dir_Y i j hv
    | profile i j =>
      apply Filter.EventuallyEq.trans (dir_comp_pair (d := _) hf hu hv i j)
      apply Filter.Eventually.of_forall
      intro y
      first
      | change _ * dir X u y + _ * dir X v y = _ * partialFG u 1 0 y + _ * partialFG v 1 0 y
        rw [partialFG_one_zero,partialFG_one_zero]
        rfl
      | change _ * dir Y u y + _ * dir Y v y = _ * partialFG u 0 1 y + _ * partialFG v 0 1 y
        rw [partialFG_zero_one,partialFG_zero_one]
        rfl
  have he := JetPoly.word_eval vec shift reg derivs (List.replicate i Axis.f ++ List.replicate j Axis.g)
    (.atom (.profile 0 0))
  change partialFG (h ∘ fun y => (u y,v y)) i j p = _
  rw [partial_word i j ((hf.comp p (hu.prodMk hv)).of_le (by simp))]
  have eq : JetPoly.evalFun (val h u v) (.atom (.profile 0 0)) = h ∘ (fun y => (u y,v y)) := by
    funext y
    exact partialFG_zero_zero _ _
  have he := he.self_of_nhds
  rw [eq] at he
  simpa only [coefficient,List.map_append,List.map_replicate,dirs,vec,JetPoly.evalFun] using he

end QS.ProfileJet.Composition
