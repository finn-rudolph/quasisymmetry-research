module

public import QS.Proofs.HierarchyTaylorAxis

/-! The flux and norm coefficients through degree two and the mixed cubic potential
coefficient, from the gradient, Laplace and norm equations. -/

@[expose] public section

namespace QS.Hierarchy.TaylorAxis

open BishopTube ProfileJet.Fibre DirectionalJets
open scoped Topology ComplexConjugate

theorem anti1 : Finset.antidiagonal 1 = {(0,1),(1,0)} := by decide
theorem anti2 : Finset.antidiagonal 2 = {(0,2),(1,1),(2,0)} := by decide
theorem anti3 : Finset.antidiagonal 3 = {(0,3),(1,2),(2,1),(3,0)} := by decide
theorem anti4 : Finset.antidiagonal 4 = {(0,4),(1,3),(2,2),(3,1),(4,0)} := by decide

variable {J : AxisSeries} {x : AxisLetters} {I : Set ℝ} (d : TaylorAxis J x I)

include d

theorem deriv_repr {f : ℝ → ℂ} {p : Quadratic.P} (h : ∀ r ∈ I, f r = p.value (x r)) {s : ℝ} (hs : s ∈ I) :
    deriv f s = (Quadratic.D p).value (x s) := by
  have he : f =ᶠ[nhds s] fun r => p.value (x r) := Filter.eventuallyEq_of_mem (d.isOpen.mem_nhds hs) h
  exact he.deriv_eq.trans (d.rate s hs p).deriv

theorem deriv_fixed {f : ℝ → ℂ} {v : ℂ} (h : ∀ r ∈ I, f r = v) {s : ℝ} (hs : s ∈ I) : deriv f s = 0 :=
  (Filter.eventuallyEq_of_mem (d.isOpen.mem_nhds hs) h).deriv_eq.trans (deriv_const s v)

theorem normal_x {s : ℝ} (hs : s ∈ I) {i j : ℕ} (h : i+j ≤ 4) : J .normalX i j s =
    (i+1 : ℕ) * J .potential (i+1) j s + (j+1 : ℕ) * J .potential i (j+1) s :=
  (d.equation s hs .gradientX i j ⟨h,trivial⟩ trivial).symm

theorem normal_y {s : ℝ} (hs : s ∈ I) {i j : ℕ} (h : i+j ≤ 4) : J .normalY i j s =
    Complex.I * ((i+1 : ℕ) * J .potential (i+1) j s - (j+1 : ℕ) * J .potential i (j+1) s) :=
  (d.equation s hs .gradientY i j ⟨h,trivial⟩ trivial).symm

theorem tangent_eq {s : ℝ} (hs : s ∈ I) {i j : ℕ} (h : i+j ≤ 4) :
    deriv (J .potential i j) s =
      conv (fun a b => J .scale a b s) (fun a b => J .tangent a b s) i j :=
  d.equation s hs .gradientS i j trivial ⟨h,trivial,trivial⟩

theorem norm_eq {s : ℝ} (hs : s ∈ I) {i j : ℕ} (h : i+j ≤ 4) :
    let A := fun (v : Quantity) a b => J v a b s
    J .F i j s = conv (A .tangent) (A .tangent) i j + conv (A .normalX) (A .normalX) i j +
      conv (A .normalY) (A .normalY) i j :=
  d.equation s hs .norm i j trivial ⟨⟨⟨h,trivial,trivial⟩,⟨h,trivial,trivial⟩⟩,⟨h,trivial,trivial⟩⟩

theorem tangent_linear {s : ℝ} (hs : s ∈ I) :
    J .tangent 0 1 s = x s 1/2 ∧ J .tangent 1 0 s = x s 2/2 := by
  have a := d.tangent_eq hs (i := 0) (j := 1) (by decide)
  have b := d.tangent_eq hs (i := 1) (j := 0) (by decide)
  rw [d.deriv_fixed (fun t ht => (d.potential t ht).1) hs] at a
  rw [d.deriv_fixed (fun t ht => (d.potential t ht).2.1) hs] at b
  norm_num [conv,anti1,d.scale s hs,d.tangent s hs] at a b
  constructor
  · linear_combination -a
  · linear_combination -b

theorem tangent_quadratic {s : ℝ} (hs : s ∈ I) :
    J .tangent 0 2 s = x s 22 / 2 + x s 1 ^ 2 / 4 ∧ J .tangent 1 1 s = x s 1 * x s 2 / 2 ∧
    J .tangent 2 0 s = x s 23 / 2 + x s 2 ^ 2 / 4 := by
  obtain ⟨t01,t10⟩ := d.tangent_linear hs
  have a := d.tangent_eq hs (i := 0) (j := 2) (by decide)
  have b := d.tangent_eq hs (i := 1) (j := 1) (by decide)
  have c := d.tangent_eq hs (i := 2) (j := 0) (by decide)
  have derivQ (q : Bool) : HasDerivAt (fun t => x t (if q then 21 else 20)) (x s (if q then 23 else 22)) s := by
    cases q <;> exact d.rate s hs (.atom _)
  have hA : deriv (J .potential 0 2) s = x s 22 / 2 := by
    exact (Filter.eventuallyEq_of_mem (d.isOpen.mem_nhds hs) (fun t ht => (d.potential t ht).2.2.2.1)).deriv_eq.trans
      ((derivQ false).div_const 2).deriv
  have hC : deriv (J .potential 2 0) s = x s 23 / 2 := by
    exact (Filter.eventuallyEq_of_mem (d.isOpen.mem_nhds hs) (fun t ht => (d.potential t ht).2.2.2.2)).deriv_eq.trans
      ((derivQ true).div_const 2).deriv
  rw [hA] at a
  rw [d.deriv_fixed (fun t ht => (d.potential t ht).2.2.1) hs] at b
  rw [hC] at c
  norm_num [conv,anti1,anti2,d.scale s hs,d.tangent s hs,t01,t10] at a b c
  refine ⟨?_,?_,?_⟩
  · linear_combination -a
  · linear_combination -b
  · linear_combination -c

theorem norm_quadratic {s : ℝ} (hs : s ∈ I) : J .F 1 1 s = Quadratic.f11.value (x s) ∧
    J .F 0 2 s = (Quadratic.f02 false).value (x s) ∧ J .F 2 0 s = (Quadratic.f02 true).value (x s) := by
  obtain ⟨t01,t10⟩ := d.tangent_linear hs
  obtain ⟨t02,t11,t20⟩ := d.tangent_quadratic hs
  obtain ⟨c01,c10,c11,c02,c20⟩ := d.potential s hs
  have a := d.norm_eq hs (i := 0) (j := 2) (by decide)
  have b := d.norm_eq hs (i := 1) (j := 1) (by decide)
  have c := d.norm_eq hs (i := 2) (j := 0) (by decide)
  norm_num [conv,anti1,anti2,d.tangent s hs,t01,t10,t02,t11,t20] at a b c
  simp (disch := decide) [d.normal_x hs,d.normal_y hs,c01,c10,c02,c11,c20] at a b c
  change J .F 1 1 s = ((3/2 : ℚ) : ℂ) * x s 1 * x s 2 + 4 * x s 20 * x s 21 ∧
    J .F 0 2 s = ((3/4 : ℚ) : ℂ) * x s 1 * x s 1 + x s 22 ∧
    J .F 2 0 s = ((3/4 : ℚ) : ℂ) * x s 2 * x s 2 + x s 23
  rw [a,b,c]
  constructor
  · push_cast; ring_nf; norm_num [Complex.I_sq]; ring
  constructor <;> push_cast <;> ring_nf <;> norm_num [Complex.I_sq] <;> ring

end QS.Hierarchy.TaylorAxis
