module

public import QS.Lib.JetPolynomial
public import QS.Defs.Profile
import Mathlib.Data.List.OfFn
import Mathlib.Analysis.Calculus.ContDiff.Operations

/-! Successive derivatives in the frozen profile convention. These lemmas only use
smoothness at the point. No common neighbourhood of infinite regularity is assumed. -/

@[expose] public section

namespace QS.ProfileJet

open DirectionalJets
open scoped Topology ContDiff

abbrev Plane := ℝ × ℝ
def X : Plane := (1,0)
def Y : Plane := (0,1)
inductive Axis | f | g

def vec : Axis → Plane
  | .f => X
  | .g => Y

def dirs (i j : ℕ) := List.replicate i X ++ List.replicate j Y

variable {f : Plane → ℝ} {p : Plane}

theorem partial_word (i j : ℕ) (h : ContDiffAt ℝ (i+j : ℕ) f p) :
    partialFG f i j p = word (dirs i j) f p := by
  unfold partialFG
  rw [← word_ofFn_at h,List.ofFn_fin_append,List.ofFn_const,List.ofFn_const]
  rfl

private theorem finite_order (n : ℕ) : (n : ℕ∞ω) ≠ ∞ := by simp

theorem partial_germ (i j : ℕ) (h : ContDiffAt ℝ ∞ f p) :
    partialFG f i j =ᶠ[nhds p] word (dirs i j) f :=
  (((h.of_le (m := ((i+j : ℕ) : ℕ∞ω)) (by simp)).eventually (finite_order (i+j)))).mono (fun _ hy => partial_word i j hy)

theorem smooth_partial (i j : ℕ) (hf : ContDiffAt ℝ ∞ f p) : ContDiffAt ℝ ∞ (partialFG f i j) p := by
  refine (contDiffAt_infty.mpr (fun n => smooth_word_at (dirs i j) n (hf.of_le (by simp)))).congr_of_eventuallyEq
    (partial_germ i j hf)

theorem dir_X (i j : ℕ) (hf : ContDiffAt ℝ ∞ f p) :
    dir X (partialFG f i j) =ᶠ[nhds p] partialFG f (i+1) j := by
  apply (dir_congr (partial_germ i j hf) X).trans
  simpa [dirs,List.replicate_succ,word] using (partial_germ (i+1) j hf).symm

theorem dir_Y (i j : ℕ) (hf : ContDiffAt ℝ ∞ f p) :
    dir Y (partialFG f i j) =ᶠ[nhds p] partialFG f i (j+1) := by
  apply (dir_congr (partial_germ i j hf) Y).trans
  apply Filter.EventuallyEq.trans _ (partial_germ i (j+1) hf).symm
  have h : (Y :: dirs i j).Perm (dirs i (j+1)) := by
    simpa [dirs,List.replicate_succ] using (List.perm_middle (a := Y)
      (l₁ := List.replicate i X) (l₂ := List.replicate j Y)).symm
  exact ((hf.of_le (m := ((Y :: dirs i j).length : ℕ∞ω)) (by simp)).eventually (by simp)).mono
    (fun _ hy => word_perm_at h hy)

end QS.ProfileJet
