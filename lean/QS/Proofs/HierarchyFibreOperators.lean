module

public import QS.Proofs.HierarchyFibreProduct
public import QS.Proofs.HierarchyPotentialJet
public import QS.Proofs.HierarchyFibreTime

/-! The identities translating the two Cartesian partial derivatives into the Z and
conjugate-Z coefficients in an actual Bishop fibre. -/

@[expose] public section

namespace QS.BishopTube

open DirectionalJets
open scoped ContDiff Topology
open ProfileJet.Fibre

noncomputable section

def cf (f : Sheet → ℝ) (s : ℝ) := taylorCoeff (fun y => f (s,y))

theorem cf_congr {f g : Sheet → ℝ} {s : ℝ} (h : f =ᶠ[nhds (s,0)] g) (i j : ℕ) :
    cf f s i j = cf g s i j := by
  have hh : (fun y => f (s,y)) =ᶠ[nhds 0] fun y => g (s,y) := (continuous_const.prodMk continuous_id).continuousAt.tendsto.eventually h
  have hd (a b : ℕ) : partialFG (fun y => f (s,y)) a b 0 = partialFG (fun y => g (s,y)) a b 0 := by
    unfold partialFG
    rw [(hh.iteratedFDeriv ℝ (a+b)).self_of_nhds]
  simp only [cf,taylorCoeff,hd]

private theorem dir_shift {U : Set Sheet} (hU : IsOpen U) {f : Sheet → ℝ} (hf : ContDiffOn ℝ ∞ f U)
    {s : ℝ} (hp : (s,0) ∈ U) (v : Sheet) (l m : ℕ) :
    partialFG (fun y => dir v f (s,y)) l m 0 =
      word ((List.replicate l ex ++ List.replicate m ey) ++ [v]) f (s,0) := by
  rw [slice_partial hU (smooth_dir hU hf v) hp]
  have hword (vs : List Sheet) : word vs (dir v f) = word (vs ++ [v]) f := by
    induction vs with
    | nil => rfl
    | cons a vs ih => simp only [List.cons_append,word,ih]
  exact hword _ ▸ rfl

theorem cf_dx {U : Set Sheet} (hU : IsOpen U) {f : Sheet → ℝ} (hf : ContDiffOn ℝ ∞ f U)
    {s : ℝ} (hp : (s,0) ∈ U) {i j : ℕ} (h : i+j ≤ 4) :
    cf (dir ex f) s i j = (i+1 : ℕ) * cf f s (i+1) j + (j+1 : ℕ) * cf f s i (j+1) := by
  have dx (a b : ℕ) : partialFG (fun y => dir ex f (s,y)) a b 0 = partialFG (fun y => f (s,y)) (a+1) b 0 := by
    rw [dir_shift hU hf hp ex,slice_partial hU hf hp]
    apply word_perm hU hf _ hp
    simp only [List.replicate_zero,List.nil_append,List.replicate_succ',List.append_assoc]
    exact (List.perm_append_comm (l₁ := List.replicate b ey) (l₂ := [ex])).append_left _
  simpa only [cf,moment_actual,dx] using moment_dx (fun a b => (partialFG (fun y => f (s,y)) a b 0 : ℂ)) h

theorem cf_dy {U : Set Sheet} (hU : IsOpen U) {f : Sheet → ℝ} (hf : ContDiffOn ℝ ∞ f U)
    {s : ℝ} (hp : (s,0) ∈ U) {i j : ℕ} (h : i+j ≤ 4) :
    cf (dir ey f) s i j = Complex.I * ((i+1 : ℕ) * cf f s (i+1) j - (j+1 : ℕ) * cf f s i (j+1)) := by
  have dy (a b : ℕ) : partialFG (fun y => dir ey f (s,y)) a b 0 = partialFG (fun y => f (s,y)) a (b+1) 0 := by
    rw [dir_shift hU hf hp ey,slice_partial hU hf hp]
    simp [jet,List.replicate_succ',List.append_assoc]
  simpa only [cf,moment_actual,dy] using moment_dy (fun a b => (partialFG (fun y => f (s,y)) a b 0 : ℂ)) h

end
end QS.BishopTube
