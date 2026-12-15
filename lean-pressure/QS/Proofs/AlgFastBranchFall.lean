module

public import QS.Proofs.AlgFastBranchQuotient
public import QS.Proofs.AlgFastBranchSize
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! A negative logarithmic rate forces a function to vanish on the
positive quotient. A nonzero such function on an affine surface
leaves at most linearly many jets there, by Artin-Rees. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Fixed

noncomputable section

open Module

variable {A : Type} [CommRing A] [Algebra ℂ A] {p : Fixed A} {x : A}

structure Falling (p : Fixed A) (x : A) where
  nonzero : x ≠ 0
  g : A
  a : ℂ
  neg : a.re < 0
  diff : p.D x = g*x
  value : g - algebraMap ℂ A a ∈ p.m

variable (f : p.Falling x)

include f in
theorem Falling.zero (n : ℕ) (hn : 2 ≤ n) (h : p.IntegralRates) : x ∈ p.low n := by
  let I := p.low n
  let J := Ideal.span {x}
  let K := I ⊔ p.m * J
  have hs : ∀ z ∈ K, p.D z ∈ K := by
    intro z hz
    obtain ⟨a,ha,b,hb,rfl⟩ := Submodule.mem_sup.mp hz
    rw [map_add]
    apply Submodule.add_mem_sup (p.low_stable _ _ ha)
    obtain ⟨c,hc,hb⟩ := Ideal.mem_mul_span_singleton.mp hb
    rw [← hb,p.D.leibniz,smul_eq_mul,smul_eq_mul,f.diff]
    rw [show c*(f.g*x)+x*p.D c = (c*f.g+p.D c)*x by ring]
    exact Ideal.mem_mul_span_singleton.mpr
      ⟨_,add_mem (Ideal.mul_mem_right _ _ hc) (p.stable c hc),rfl⟩
  have hx : J ≤ K := by
    have h₁ : 1 ≤ n := by omega
    let _ := p.red_finite h₁
    let q := Ideal.Quotient.factorₐ ℂ (show p.low n ≤ K from le_sup_left)
    let g := Ideal.Quotient.mkₐ ℂ K
    let d := quotientD p.D K hs
    have hd (z) : d (q z) = q (p.drift n z) := by
      obtain ⟨z,rfl⟩ := Ideal.Quotient.mkₐ_surjective ℂ (p.low n) z
      rfl
    have hq : Function.Surjective q := by
      intro z
      obtain ⟨z,rfl⟩ := Ideal.Quotient.mkₐ_surjective ℂ K z
      exact ⟨p.red n z,rfl⟩
    let _ : FiniteDimensional ℂ (A ⧸ K) := Module.Finite.of_surjective q.toLinearMap hq
    have hh : Above d 0 (g x) := by
      suffices ∀ z, Above (p.drift n) 0 z → Above d 0 (q z) from this _ (h.all n hn x)
      intro z hz
      induction hz with
      | pure hi hw => exact .pure hi (hw.map q.toLinearMap hd)
      | add _ _ ih jh => rw [map_add]; exact .add ih jh
    have hw : Weight d f.a (g x) := by
      apply Weight.eigen
      change g (p.D x) = _
      rw [f.diff,Algebra.smul_def,← g.commutes,← map_mul,← sub_eq_zero,← map_sub,← sub_mul]
      exact Ideal.Quotient.eq_zero_iff_mem.mpr ((show p.m * J ≤ K from le_sup_right)
        (Ideal.mul_mem_mul f.value (Ideal.mem_span_singleton_self _)))
    rw [Ideal.span_singleton_le_iff_mem]
    apply Ideal.Quotient.eq_zero_iff_mem.mp
    change g x = 0
    by_contra he
    obtain ⟨j,_,hj⟩ := hh.detect he hw
    have hneg := f.neg
    rw [← hj,Complex.natCast_re] at hneg
    exact (Nat.cast_nonneg j).not_gt hneg
  have he (k : ℕ) : J ≤ I ⊔ p.m^k := by
    induction k with
    | zero => simp
    | succ k ih =>
      apply hx.trans
      refine sup_le le_sup_left ((mul_le_mul_right ih _).trans ?_)
      rw [Ideal.mul_sup,pow_succ']
      exact sup_le_sup Ideal.mul_le_right le_rfl
  exact ((he n).trans (sup_le le_rfl (p.low_pow n (by omega)))) (Ideal.mem_span_singleton_self x)

private theorem artin [IsDomain A] [IsNoetherianRing A] (p : Fixed A) (x : A) (hx : x ≠ 0) :
    ∃ k : ℕ, ∀ n : ℕ, ∀ y : A, y*x ∈ p.m^(n+k) → y ∈ p.m^n := by
  obtain ⟨k,hk⟩ := Ideal.exists_pow_inf_eq_pow_smul p.m (Ideal.span {x})
  refine ⟨k,fun n y hy => ?_⟩
  have hk' := hk (n+k) (by omega)
  simp only [smul_eq_mul, Ideal.mul_top, Nat.add_sub_cancel] at hk'
  have hs : y*x ∈ (p.m^(n+k) ⊓ Ideal.span {x} : Ideal A) :=
    ⟨hy,Ideal.mem_span_singleton.mpr (dvd_mul_left _ _)⟩
  rw [hk'] at hs
  have hp : y*x ∈ p.m^n * Ideal.span {x} :=
    (mul_le_mul_right (show (p.m^k ⊓ Ideal.span {x} : Ideal A) ≤ Ideal.span {x} from inf_le_right) _) hs
  obtain ⟨z,hz,he⟩ := Ideal.mem_mul_span_singleton.mp hp
  exact mul_right_cancel₀ hx he ▸ hz

private theorem rank {B C D : Type} [AddCommGroup B] [Module ℂ B] [FiniteDimensional ℂ B]
    [AddCommGroup C] [Module ℂ C] [FiniteDimensional ℂ C]
    [AddCommGroup D] [Module ℂ D] [FiniteDimensional ℂ D]
    (f : B →ₗ[ℂ] B) (g : B →ₗ[ℂ] C) (h : B →ₗ[ℂ] D)
    (hg : Function.Surjective g) (hh : Function.Surjective h)
    (hi : LinearMap.ker f ≤ LinearMap.ker g) (hj : LinearMap.range f ≤ LinearMap.ker h) :
    finrank ℂ C + finrank ℂ D ≤ finrank ℂ B := by
  have a := f.finrank_range_add_finrank_ker
  have b := g.finrank_range_add_finrank_ker
  have c := h.finrank_range_add_finrank_ker
  rw [LinearMap.range_eq_top.mpr hg,finrank_top] at b
  rw [LinearMap.range_eq_top.mpr hh,finrank_top] at c
  have := Submodule.finrank_mono hi
  have := Submodule.finrank_mono hj
  omega

include f in
theorem Falling.bound [IsDomain A] [IsNoetherianRing A] (h : p.IntegralRates) :
    ∃ k : ℕ, ∀ m : ℕ, 2 ≤ m → ∀ n : ℕ,
      n*finrank ℂ (A ⧸ p.low m) ≤ finrank ℂ (A ⧸ p.m^(m+n*k)) := by
  obtain ⟨k,hk⟩ := artin p x f.nonzero
  refine ⟨k,fun m hm n => ?_⟩
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.succ_mul,Nat.succ_mul,← Nat.add_assoc]
    apply (Nat.add_le_add_right ih _).trans
    let l := m+n*k
    let _ := p.finite l
    let _ := p.finite (l+k)
    let _ := p.red_finite (by omega : 1 ≤ m)
    let y := p.q (l+k) x
    let g := p.cut (Nat.le_add_right l k)
    let z := Ideal.Quotient.factorₐ ℂ (show p.m^(l+k) ≤ p.low m from
      (Ideal.pow_le_pow_right (by unfold l; omega : m ≤ l+k)).trans (p.low_pow m (by omega)))
    apply rank (LinearMap.mulRight ℂ y) g.toLinearMap z.toLinearMap
    · intro u
      obtain ⟨u,rfl⟩ := p.onto l u
      exact ⟨p.q (l+k) u,rfl⟩
    · intro u
      obtain ⟨u,rfl⟩ := Ideal.Quotient.mkₐ_surjective ℂ (p.low m) u
      exact ⟨p.q (l+k) u,rfl⟩
    · intro u hu
      obtain ⟨u,rfl⟩ := p.onto (l+k) u
      change p.q (l+k) u*p.q (l+k) x = 0 at hu
      rw [← map_mul] at hu
      exact p.vanish.mpr (hk l u (p.vanish.mp hu))
    · rintro _ ⟨u,rfl⟩
      change z (u*y) = 0
      rw [map_mul,show z y = 0 from p.red_zero.mpr (f.zero m hm h),mul_zero]

end

end QS.ParticularAlg.Fast.Branch.Fixed
