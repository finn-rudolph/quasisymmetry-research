module

public import QS.Proofs.HierarchyFibreJets
import Mathlib.Analysis.Complex.RealDeriv
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul

/-! Horizontal differentiation at fixed Bishop fibre coordinates commutes with extraction
of every transverse Taylor coefficient on an open set about the axis point. -/

public section

namespace QS.BishopTube

open DirectionalJets
open scoped ContDiff Topology

private theorem word_append {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [NormedAddCommGroup F]
    [NormedSpace ℝ F] (u v : List E) (f : E → F) : word (u ++ v) f = word u (word v f) := by
  induction u with
  | nil => rfl
  | cons a u ih => simp only [List.cons_append,word,ih]

theorem hasDerivAt_fibrePartial {U : Set Sheet} (hU : IsOpen U) {f : Sheet → ℝ} (hf : ContDiffOn ℝ ∞ f U)
    {s : ℝ} (hp : (s,0) ∈ U) (i j : ℕ) :
    HasDerivAt (fun r => partialFG (fun y => f (r,y)) i j 0)
      (partialFG (fun y => dir es f (s,y)) i j 0) s := by
  let u := List.replicate i ex ++ List.replicate j ey
  have hjet : ContDiffOn ℝ ∞ (jet f 0 i j) U := smooth_word hU hf _
  have hh : ContDiffAt ℝ ∞ (fun r : ℝ => jet f 0 i j (r,0)) s :=
    (hjet.contDiffAt (hU.mem_nhds hp)).comp s (contDiffAt_id.prodMk contDiffAt_const)
  have near : ∀ᶠ r : ℝ in nhds s, (r,(0:ℝ × ℝ)) ∈ U :=
    (continuous_id.prodMk continuous_const).continuousAt (hU.mem_nhds hp)
  have he := (slice_arclength (p := (s,0)) hU hjet hp 1)
  rw [iteratedDeriv_one] at he
  have ht := (hh.differentiableAt (by simp)).hasDerivAt
  rw [he] at ht
  rw [slice_partial hU (smooth_dir hU hf es) hp i j]
  have eq : jet (jet f 0 i j) 1 0 0 (s,0) = jet (dir es f) 0 i j (s,0) := by
    change word (es :: u) f (s,0) = word u (word [es] f) (s,0)
    rw [← word_append]
    apply word_perm hU hf _ hp
    simpa using (List.perm_middle (l₁ := u) (l₂ := []) (a := es)).symm
  rw [← eq]
  exact ht.congr_of_eventuallyEq (near.mono fun r hr => slice_partial hU hf hr i j)

theorem hasDerivAt_fibreCoeff {U : Set Sheet} (hU : IsOpen U) {f : Sheet → ℝ} (hf : ContDiffOn ℝ ∞ f U)
    {s : ℝ} (hp : (s,0) ∈ U) (a b : ℕ) :
    HasDerivAt (fun r => taylorCoeff (fun y => f (r,y)) a b)
      (taylorCoeff (fun y => dir es f (s,y)) a b) s := by
  unfold taylorCoeff
  apply HasDerivAt.div_const
  apply HasDerivAt.fun_sum
  intro p _
  apply HasDerivAt.fun_sum
  intro q _
  exact (hasDerivAt_fibrePartial hU hf hp (p.1+q.1) (p.2+q.2)).ofReal_comp.const_mul _

end QS.BishopTube
