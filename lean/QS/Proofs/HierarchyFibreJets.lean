module

public import QS.Lib.DirectionalJets
public import QS.Defs.Tube
public import Mathlib.Analysis.Calculus.IteratedDeriv.Defs
import Mathlib.Data.List.OfFn

/-! The formal Cartesian coefficients of a moving fibre are mixed directional derivatives
in a three-dimensional parameter space. Restriction to a fixed fibre and differentiation
in arclength are both restrictions to affine slices. -/

@[expose] public section

namespace QS.BishopTube

open scoped ContDiff Topology
open DirectionalJets

noncomputable section

abbrev Sheet := ℝ × (ℝ × ℝ)

def es : Sheet := (1,0)
def ex : Sheet := (0,(1,0))
def ey : Sheet := (0,(0,1))

def jet {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F] (f : Sheet → F) (k i j : ℕ) : Sheet → F :=
  word (List.replicate k es ++ List.replicate i ex ++ List.replicate j ey) f

variable {U : Set Sheet} {p : Sheet} {f : Sheet → ℝ}
variable (hU : IsOpen U) (hf : ContDiffOn ℝ ∞ f U) (hp : p ∈ U)

include hU hf hp

omit hU hf hp in
theorem dir_es_jet (k i j : ℕ) :
    dir es (jet f k i j) p = jet f (k+1) i j p := by
  simp [jet,List.replicate_succ,word]

theorem dir_ex_jet (k i j : ℕ) :
    dir ex (jet f k i j) p = jet f k (i+1) j p := by
  apply word_perm hU hf (u := ex :: _) _ hp
  simpa only [List.replicate_succ, List.cons_append, List.append_assoc] using
    (List.perm_middle (a := ex) (l₁ := List.replicate k es)
      (l₂ := List.replicate i ex ++ List.replicate j ey)).symm

theorem dir_ey_jet (k i j : ℕ) :
    dir ey (jet f k i j) p = jet f k i (j+1) p := by
  apply word_perm hU hf (u := ey :: _) _ hp
  simpa only [List.replicate_succ] using (List.perm_middle (a := ey)
    (l₁ := List.replicate k es ++ List.replicate i ex) (l₂ := List.replicate j ey)).symm

theorem slice_partial (i j : ℕ) : partialFG (fun y => f (p.1,y)) i j p.2 = jet f 0 i j p := by
  let L := ContinuousLinearMap.inr ℝ ℝ (ℝ × ℝ)
  let t : Sheet := (p.1,0)
  have he (y : ℝ × ℝ) : t + L y = (p.1,y) := by simp [t,L]
  have hA : Continuous (fun y : ℝ × ℝ => (p.1,y)) := continuous_const.prodMk continuous_id
  have hS := hU.preimage hA
  have hs : ContDiffOn ℝ ∞ (fun y => f (p.1,y)) ((fun y : ℝ × ℝ => (p.1,y)) ⁻¹' U) :=
    hf.comp (contDiff_const.prodMk contDiff_id).contDiffOn (fun _ hy => hy)
  have hp' : (p.1,p.2) ∈ U := hp
  rw [partialFG,← word_ofFn hS hs hp',List.ofFn_fin_append,List.ofFn_const,List.ofFn_const]
  have h := word_affine hU hf L t
    (List.replicate i ((1:ℝ), (0:ℝ)) ++ List.replicate j ((0:ℝ),(1:ℝ))) (by simpa only [he] using hp' : t + L p.2 ∈ U)
  simpa [he,jet,L,t,ex,ey] using h

theorem slice_arclength (k : ℕ) :
    iteratedDeriv k (fun s => f (s,p.2)) p.1 = jet f k 0 0 p := by
  let L := ContinuousLinearMap.inl ℝ ℝ (ℝ × ℝ)
  let t : Sheet := (0,p.2)
  have he (s : ℝ) : t + L s = (s,p.2) := by simp [t,L]
  have hA : Continuous (fun s : ℝ => (s,p.2)) := continuous_id.prodMk continuous_const
  have hS := hU.preimage hA
  have hs : ContDiffOn ℝ ∞ (fun s => f (s,p.2)) ((fun s : ℝ => (s,p.2)) ⁻¹' U) :=
    hf.comp (contDiff_id.prodMk contDiff_const).contDiffOn (fun _ hy => hy)
  have hp' : (p.1,p.2) ∈ U := hp
  rw [iteratedDeriv_eq_iteratedFDeriv,← word_ofFn hS hs hp',List.ofFn_const]
  have h := word_affine hU hf L t (List.replicate k 1) (by simpa only [he] using hp' : t + L p.1 ∈ U)
  simpa [he,jet,L,t,es] using h

omit hp in
theorem taylorCoeff_slice (a b : ℕ) {s : ℝ} (h : (s,0) ∈ U) :
    taylorCoeff (fun y => f (s,y)) a b =
    (∑ u ∈ Finset.antidiagonal a, ∑ v ∈ Finset.antidiagonal b,
      (a.choose u.2 : ℂ) * (b.choose v.2 : ℂ) * (-Complex.I)^u.2 * Complex.I^v.2 *
        ((jet f 0 (u.1+v.1) (u.2+v.2) (s,0) : ℝ) : ℂ)) /
      (2^(a+b) * (a.factorial : ℂ) * (b.factorial : ℂ)) := by
  unfold taylorCoeff
  simp only [slice_partial (p := (s,0)) hU hf h]

end
end QS.BishopTube
