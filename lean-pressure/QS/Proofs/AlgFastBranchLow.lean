module

public import QS.Proofs.AlgFastBranchCompletion
public import QS.Proofs.AlgFastBranchPrime
import Mathlib.LinearAlgebra.Eigenspace.Minpoly
import Mathlib.Tactic.Linarith

/-! Positive branches on a saddle section. In each finite jet we
kill all generalized eigenvectors in the maximal ideal whose weight
has nonpositive real part. Use quotient maps, so we do not have to
invoke closedness of ideals in a formal ring. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch

noncomputable section

open Module

variable {A : Type} [CommRing A] [Algebra ℂ A]

def quotientD (D : Derivation ℂ A A) (I : Ideal A) (h : ∀ x ∈ I, D x ∈ I) :
    Derivation ℂ (A ⧸ I) (A ⧸ I) :=
  let f := Ideal.Quotient.mkₐ ℂ I
  Derivation.mk' ((I.restrictScalars ℂ).liftQ (f.toLinearMap.comp D.toLinearMap)
    (fun x hx => Ideal.Quotient.eq_zero_iff_mem.mpr (h x hx))) (by
      intro x y
      obtain ⟨a,rfl⟩ := Ideal.Quotient.mkₐ_surjective ℂ I x
      obtain ⟨b,rfl⟩ := Ideal.Quotient.mkₐ_surjective ℂ I y
      rw [← map_mul]
      change f (D (a*b)) = f a * f (D b) + f b * f (D a)
      rw [D.leibniz, smul_eq_mul, smul_eq_mul, map_add, map_mul, map_mul])

theorem spectrum_bound [FiniteDimensional ℂ A] (D : Derivation ℂ A A) :
    ∃ C : ℝ, ∀ a : ℂ, C ≤ a.re → ∀ x, Weight D a x → x = 0 := by
  obtain ⟨r,hr⟩ := ((End.finite_hasEigenvalue D.toLinearMap).image Complex.re).bddAbove
  refine ⟨r+1,fun a ha x hx => ?_⟩
  by_contra h
  have hh : End.HasEigenvalue D.toLinearMap a := by
    rw [weight_iff] at hx
    obtain ⟨n,hn⟩ := hx
    apply End.hasEigenvalue_of_hasGenEigenvalue (k := n)
    intro he
    have hm : x ∈ End.genEigenspace D.toLinearMap a n := by
      simpa only [End.mem_genEigenspace_nat,LinearMap.mem_ker,pow_apply_eq_iterate,lower] using hn
    rw [he] at hm
    exact h hm
  have := hr (show a.re ∈ Complex.re '' {a | End.HasEigenvalue D.toLinearMap a} from ⟨a,hh,rfl⟩)
  linarith

namespace Fixed

variable (p : Fixed A)

def low (n : ℕ) : Ideal A :=
  Ideal.span {x | x ∈ p.m ∧ ∃ a : ℂ, a.re ≤ 0 ∧ Weight (p.jet n) a (p.q n x)}

theorem low_pow (n : ℕ) (hn : 1 ≤ n) : p.m^n ≤ p.low n := by
  intro x hx
  refine Ideal.subset_span ⟨Ideal.pow_le_self (by omega : n ≠ 0) hx,0,by simp,?_⟩
  rw [p.vanish.mpr hx]
  exact .zero _ _

theorem low_stable (n : ℕ) (x : A) (hx : x ∈ p.low n) : p.D x ∈ p.low n := by
  suffices x ∈ p.low n ∧ p.D x ∈ p.low n from this.2
  unfold low at hx ⊢
  induction hx using Submodule.span_induction with
  | mem x hx =>
    refine ⟨Ideal.subset_span hx,?_⟩
    obtain ⟨h,a,ha,hw⟩ := hx
    exact Ideal.subset_span ⟨p.stable _ h,a,ha,hw.diff⟩
  | zero => simp
  | add x y _ _ ih jh =>
    rw [map_add]
    exact ⟨add_mem ih.1 jh.1, add_mem ih.2 jh.2⟩
  | smul c x _ ih =>
    rw [smul_eq_mul,p.D.leibniz,smul_eq_mul,smul_eq_mul]
    exact ⟨Ideal.mul_mem_left _ _ ih.1,
      add_mem (Ideal.mul_mem_left _ _ ih.2) (Ideal.mul_mem_right _ _ ih.1)⟩

theorem low_anti {n k : ℕ} (h : k ≤ n) : p.low n ≤ p.low k := by
  apply Ideal.span_le.mpr
  rintro x ⟨hx,a,ha,hw⟩
  exact Ideal.subset_span ⟨hx,a,ha,hw.map (p.cut h).toLinearMap (p.cut_jet h)⟩

variable {n : ℕ} (hn : 1 ≤ n)

def red (n : ℕ) := Ideal.Quotient.mkₐ ℂ (p.low n)

def drift (n : ℕ) := quotientD p.D (p.low n) (p.low_stable n)

def factor (hn : 1 ≤ n) := Ideal.Quotient.factorₐ ℂ (p.low_pow n hn)

def step (hn : 1 ≤ n) := (p.factor hn).comp (p.ev n)

theorem step_embed (x : A) : p.step hn (p.embed x) = p.red n x := rfl

theorem red_zero {x : A} : p.red n x = 0 ↔ x ∈ p.low n :=
  Ideal.Quotient.eq_zero_iff_mem

theorem factor_diff (x : A ⧸ p.m^n) : p.drift n (p.factor hn x) = p.factor hn (p.jet n x) := by
  obtain ⟨x,rfl⟩ := p.onto n x
  rfl

include hn in
theorem red_finite : FiniteDimensional ℂ (A ⧸ p.low n) := by
  let _ := p.finite n
  apply Module.Finite.of_surjective (p.factor hn).toLinearMap
  intro x
  obtain ⟨x,rfl⟩ := Ideal.Quotient.mkₐ_surjective ℂ (p.low n) x
  exact ⟨p.q n x,rfl⟩

theorem step_proj (a : ℂ) (x : A ⧸ p.m^n) :
    p.factor hn (p.part n a x) = @proj _ _ _ (p.red_finite hn) (p.drift n) a (p.factor hn x) := by
  let _ := p.red_finite hn
  let _ := p.finite n
  exact (proj_map _ _ (p.factor hn).toLinearMap (p.factor_diff hn) _ _).symm

def closed : Ideal p.Ring := ⨅ n, ⨅ hn : 1 ≤ n, RingHom.ker (p.step hn)

theorem closed_mem {x : p.Ring} : x ∈ p.closed ↔ ∀ n (hn : 1 ≤ n), p.step hn x = 0 := by
  simp only [closed,Ideal.mem_iInf,RingHom.mem_ker]

theorem closed_stable (x : p.Ring) (hx : x ∈ p.closed) : p.Δ x ∈ p.closed := by
  rw [p.closed_mem] at hx ⊢
  intro n hn
  change p.factor hn (p.jet n (p.ev n x)) = 0
  rw [← p.factor_diff]
  change p.drift n (p.step hn x) = 0
  rw [hx,map_zero]

end Fixed

end

end QS.ParticularAlg.Fast.Branch
