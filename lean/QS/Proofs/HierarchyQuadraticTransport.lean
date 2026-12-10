module

public import QS.Proofs.HierarchyQuadraticNorm

/-! Elimination of the mixed cubic harmonic terms, and propagation of a homogeneous
quadratic normal jet by the derivative along B. The same transport applies to F and G. -/

@[expose] public section

namespace QS.Hierarchy.TaylorAxis

open BishopTube ProfileJet.Fibre DirectionalJets
open scoped Topology ComplexConjugate

variable {J : AxisSeries} {x : AxisLetters} {I : Set ℝ} (d : TaylorAxis J x I)

abbrev S := Formula.Series

noncomputable def mul (f g : S) : S := fun i j s => conv (fun a b => f a b s) (fun a b => g a b s) i j
noncomputable def add (f g : S) : S := fun i j s => f i j s + g i j s
noncomputable def dx (f : S) : S := fun i j s => (i+1 : ℕ) * f (i+1) j s + (j+1 : ℕ) * f i (j+1) s
noncomputable def dy (f : S) : S := fun i j s => Complex.I * ((i+1 : ℕ) * f (i+1) j s - (j+1 : ℕ) * f i (j+1) s)
noncomputable def ds (f : S) : S := fun i j => deriv (f i j)
noncomputable def transport (J : AxisSeries) (f : S) : S :=
  add (mul (J .tangent) (ds f)) (mul (J .scale) (add (mul (J .normalX) (dx f)) (mul (J .normalY) (dy f))))

def Along (J : AxisSeries) (u v : S) (s : ℝ) := ∀ i j : ℕ, i+j ≤ 2 →
  mul (J .scale) v i j s = transport J u i j s

include d

theorem along_F {s : ℝ} (hs : s ∈ I) : Along J (J .F) (J .G) s := by
  intro i j h
  have h4 : i + j ≤ 4 := by omega
  exact d.equation s hs .alongF i j ⟨h4,trivial,trivial⟩
    ⟨⟨h4,trivial,trivial⟩,⟨h4,trivial,⟨⟨h4,trivial,⟨h4,trivial⟩⟩,⟨h4,trivial,⟨h4,trivial⟩⟩⟩⟩⟩

theorem along_G {s : ℝ} (hs : s ∈ I) : Along J (J .G) (J .H) s := by
  intro i j h
  have h4 : i + j ≤ 4 := by omega
  exact d.equation s hs .alongG i j ⟨h4,trivial,trivial⟩
    ⟨⟨h4,trivial,trivial⟩,⟨h4,trivial,⟨⟨h4,trivial,⟨h4,trivial⟩⟩,⟨h4,trivial,⟨h4,trivial⟩⟩⟩⟩⟩

theorem laplace_eq {s : ℝ} (hs : s ∈ I) (i j : ℕ) (h : i+j ≤ 4) :
    deriv (J .tangent i j) s + mul (J .scale) (add (dx (J .normalX)) (dy (J .normalY))) i j s =
      mul (J .kx) (J .normalX) i j s + mul (J .ky) (J .normalY) i j s :=
  d.equation s hs .laplace i j ⟨trivial,⟨h,trivial,⟨⟨h,trivial⟩,⟨h,trivial⟩⟩⟩⟩ ⟨⟨h,trivial,trivial⟩,⟨h,trivial,trivial⟩⟩

theorem mixed_cubic {s : ℝ} (hs : s ∈ I) :
    J .potential 1 2 s = (Quadratic.q12 false).value (x s) ∧ J .potential 2 1 s = (Quadratic.q12 true).value (x s) := by
  obtain ⟨c01,c10,c11,c02,c20⟩ := d.potential s hs
  have a := d.laplace_eq hs 0 1 (by decide)
  have b := d.laplace_eq hs 1 0 (by decide)
  have dK (b : Bool) : HasDerivAt (fun t => x t (if b then 2 else 1)) ((Quadratic.dK b).value (x s)) s := by
    cases b <;> exact d.rate s hs (.atom _)
  have ea : deriv (J .tangent 0 1) s = (Quadratic.dK false).value (x s)/2 :=
    (Filter.eventuallyEq_of_mem (d.isOpen.mem_nhds hs) (fun t ht => (d.tangent_linear ht).1)).deriv_eq.trans
      ((dK false).div_const 2).deriv
  have eb : deriv (J .tangent 1 0) s = (Quadratic.dK true).value (x s)/2 :=
    (Filter.eventuallyEq_of_mem (d.isOpen.mem_nhds hs) (fun t ht => (d.tangent_linear ht).2)).deriv_eq.trans
      ((dK true).div_const 2).deriv
  rw [ea] at a
  rw [eb] at b
  norm_num [mul,conv,anti1,dx,dy,add,d.scale s hs,d.kx s hs,d.ky s hs] at a b
  simp (disch := decide) [d.normal_x hs,d.normal_y hs,c01,c10,c02,c11,c20] at a b
  have hI : Complex.I⁻¹ = -Complex.I := by apply inv_eq_of_mul_eq_one_right; rw [mul_neg,Complex.I_mul_I,neg_neg]
  change (x s 5 - 2 * x s 2 * x s 20) / 2 + _ = _ at a
  change (x s 6 - 2 * x s 1 * x s 21) / 2 + _ = _ at b
  change J .potential 1 2 s = ((1/4:ℚ):ℂ) * x s 2 * x s 20 - ((1/16:ℚ):ℂ) * x s 5 ∧
    J .potential 2 1 s = ((1/4:ℚ):ℂ) * x s 1 * x s 21 - ((1/16:ℚ):ℂ) * x s 6
  simp only [div_eq_mul_inv,mul_inv_rev,hI] at a b
  constructor
  · push_cast
    linear_combination (norm := (ring_nf <;> norm_num [Complex.I_sq] <;> ring)) (1/8 : ℂ) * a
  · push_cast
    linear_combination (norm := (ring_nf <;> norm_num [Complex.I_sq] <;> ring)) (1/8 : ℂ) * b

theorem transport_quadratic {s : ℝ} (hs : s ∈ I) {u v : S} (h : Along J u v s) (h0 : deriv (u 0 0) s = 0) :
    v 0 2 s = deriv (u 0 2) s + 2 * x s 20 * u 1 1 s + x s 1 * deriv (u 0 1) s +
      2 * u 0 1 s * J .potential 1 2 s + 6 * u 1 0 s * J .potential 0 3 s ∧
    v 1 1 s = deriv (u 1 1) s + 4 * x s 21 * u 0 2 s + 4 * x s 20 * u 2 0 s +
      x s 1 * deriv (u 1 0) s + x s 2 * deriv (u 0 1) s +
      4 * (u 0 1 s * J .potential 2 1 s + u 1 0 s * J .potential 1 2 s) ∧
    v 2 0 s = deriv (u 2 0) s + 2 * x s 21 * u 1 1 s + x s 2 * deriv (u 1 0) s +
      2 * u 1 0 s * J .potential 2 1 s + 6 * u 0 1 s * J .potential 3 0 s := by
  obtain ⟨t01,t10⟩ := d.tangent_linear hs
  obtain ⟨c01,c10,c11,c02,c20⟩ := d.potential s hs
  have p := h 0 1 (by decide)
  have q := h 1 0 (by decide)
  have z := h 0 0 (by decide)
  have a := h 0 2 (by decide)
  have b := h 1 1 (by decide)
  have c := h 2 0 (by decide)
  norm_num [transport,add,mul,dx,dy,ds,conv,anti1,anti2,d.scale s hs,d.tangent s hs,t01,t10,h0] at z p q a b c
  simp (disch := decide) [d.normal_x hs,d.normal_y hs,c01,c10,c02,c11,c20] at z p q a b c
  rw [z] at p q
  simp only [mul_zero,zero_add,add_zero] at p q
  rw [p] at a
  rw [p,q] at b
  rw [q] at c
  refine ⟨?_,?_,?_⟩
  · linear_combination (norm := (ring_nf <;> norm_num [Complex.I_sq] <;> ring)) a
  · linear_combination (norm := (ring_nf <;> norm_num [Complex.I_sq] <;> ring)) b
  · linear_combination (norm := (ring_nf <;> norm_num [Complex.I_sq] <;> ring)) c

end QS.Hierarchy.TaylorAxis
