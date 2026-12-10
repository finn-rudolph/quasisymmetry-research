module

public import QS.Proofs.ProfileJetCalculus
public import QS.Defs.Tube

/-! Commuting partial derivatives of a differential polynomial in transverse scalar fields.
The formula applies to arbitrary smooth fields before imposing the vacuum equations. -/

@[expose] public section

namespace QS.ProfileJet.Fibre

open DirectionalJets
open scoped ContDiff Topology

abbrev Index (A : Type*) := A × ℕ × ℕ
abbrev Poly (A : Type*) := JetPoly (Index A)

def shift {A : Type*} : Axis → Index A → Poly A
  | .f,(i,a,b) => .atom (i,a+1,b)
  | .g,(i,a,b) => .atom (i,a,b+1)

def part {A : Type*} (a b : ℕ) (P : Poly A) : Poly A :=
  (List.replicate a Axis.f ++ List.replicate b Axis.g).foldr (fun d e => e.diff (shift d)) P

noncomputable def values {A : Type*} (f : A → Plane → ℝ) (i : Index A) := partialFG (f i.1) i.2.1 i.2.2

theorem partial_eval {A : Type*} {p : Plane} {f : A → Plane → ℝ}
    (hf : ∀ i, ContDiffAt ℝ ∞ (f i) p) (e : Poly A) (i j : ℕ) :
    partialFG (JetPoly.evalFun (values f) e) i j p = (part i j e).value (fun k => values f k p) := by
  have reg (k : Index A) := smooth_partial k.2.1 k.2.2 (hf k.1)
  have derivs (d : Axis) (k : Index A) : dir (vec d) (values f k) =ᶠ[nhds p] JetPoly.evalFun (values f) (shift d k) := by
    cases d
    · exact dir_X _ _ (hf k.1)
    · exact dir_Y _ _ (hf k.1)
  have he := JetPoly.word_eval (A := values f) vec shift reg derivs (List.replicate i Axis.f ++ List.replicate j Axis.g) e
  rw [partial_word i j ((JetPoly.smooth (A := values f) reg e).of_le (by simp))]
  simpa only [part,dirs,List.map_append,List.map_replicate,vec,JetPoly.evalFun] using he.self_of_nhds

/-- The complex Taylor transform of the Cartesian partial derivatives, with the normalization
of the frozen coefficient. -/
noncomputable def moment (J : ℕ → ℕ → ℂ) (a b : ℕ) : ℂ :=
  (∑ u ∈ Finset.antidiagonal a, ∑ v ∈ Finset.antidiagonal b,
    (a.choose u.2 : ℂ) * (b.choose v.2 : ℂ) * (-Complex.I)^u.2 * Complex.I^v.2 *
      J (u.1+v.1) (u.2+v.2)) / (2^(a+b) * (a.factorial : ℂ) * (b.factorial : ℂ))

theorem moment_actual (u : Plane → ℝ) (a b : ℕ) :
    taylorCoeff u a b = moment (fun i j => (partialFG u i j 0 : ℂ)) a b := rfl

theorem moment_sub (J K : ℕ → ℕ → ℂ) (a b : ℕ) :
    moment (fun i j => J i j - K i j) a b = moment J a b - moment K a b := by
  simp only [moment,mul_sub,Finset.sum_sub_distrib,sub_div]

theorem taylor_sub {u v : Plane → ℝ} (hu : ContDiffAt ℝ ∞ u 0) (hv : ContDiffAt ℝ ∞ v 0) (a b : ℕ) :
    taylorCoeff (fun y => u y - v y) a b = taylorCoeff u a b - taylorCoeff v a b := by
  have h (i j : ℕ) : partialFG (fun y => u y - v y) i j 0 = partialFG u i j 0 - partialFG v i j 0 := by
    unfold partialFG
    rw [fun_iteratedFDeriv_sub_apply (hu.of_le (by simp)) (hv.of_le (by simp))]
    rfl
  simp only [moment_actual,h,Complex.ofReal_sub,moment_sub]

end QS.ProfileJet.Fibre
