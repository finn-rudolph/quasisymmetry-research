module

public import QS.Proofs.AlgFastBranchEuler
import Mathlib.RingTheory.Localization.FractionRing

/-! Existence of a nonconstant Euler arc through a saddle on a
surface. The hypotheses allow additional relations on tangent
vectors and allow arbitrary nonpositive eigenvalues. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Fixed

noncomputable section

variable {A : Type} [CommRing A] [Algebra ℂ A] {p : Fixed A} {x : A}

theorem saddle [IsDomain A] [IsNoetherianRing A] (hs : p.Surface)
    (h : p.IntegralRates) (r : p.Rising) (f : p.Falling x) :
    ∃ (K : Type) (_ : Field K) (_ : Algebra ℂ K), Nonempty (Arc p K) := by
  obtain ⟨i,hi,y,hy⟩ := r.survive h
  let B := p.Ring ⧸ p.closed
  let q := Ideal.Quotient.mkₐ ℂ p.closed
  let b := q (p.piece i y)
  have hd : Disjoint ((⊥ : Ideal B) : Set B) (Submonoid.powers b) := by
    apply Set.disjoint_right.mpr
    rintro _ ⟨n,rfl⟩ he
    apply hy
    refine ⟨n,?_⟩
    change q (p.piece i y) ^ n = 0 at he
    rw [← map_pow] at he
    exact Ideal.Quotient.eq_zero_iff_mem.mp he
  obtain ⟨Q,hQ,_,hb⟩ := Ideal.exists_le_prime_disjoint (⊥ : Ideal B) (Submonoid.powers b) hd
  obtain ⟨P,hP,hPQ⟩ := Ideal.exists_minimalPrimes_le (show (⊥ : Ideal B) ≤ Q from bot_le)
  let _ := hP.isPrime
  let K := FractionRing (B ⧸ P)
  let σ : B →ₐ[ℂ] K :=
    (IsScalarTower.toAlgHom ℂ (B ⧸ P) K).comp (Ideal.Quotient.mkₐ ℂ P)
  have hk (a : B) : σ a = 0 ↔ a ∈ P := by
    change algebraMap (B ⧸ P) K (Ideal.Quotient.mk P a) = 0 ↔ _
    rw [map_eq_zero_iff _ (IsFractionRing.injective _ K),Ideal.Quotient.eq_zero_iff_mem]
  let g : Image p K := {
    σ := σ.comp q
    zero := fun a ha => show σ (q a) = 0 by
      rw [show q a = 0 from Ideal.Quotient.eq_zero_iff_mem.mpr ha,map_zero]
    stable := fun a ha => (hk _).mpr
      (stable_prime hP (quotientD p.Δ p.closed p.closed_stable) ((hk (q a)).mp ha)) }
  refine ⟨K,inferInstance,inferInstance,g.parametrize hs f ⟨i,hi,y,?_⟩ h⟩
  exact fun he => Set.disjoint_right.mp hb (Submonoid.mem_powers b) (hPQ ((hk _).mp he))

theorem Arc.vanish {K : Type} [Field K] [Algebra ℂ K] (g : Arc p K) (f : p.Falling x) :
    g.φ x = 0 := by
  have hr : PowerSeries.coeff 0 (g.φ f.g) = algebraMap ℂ K f.a := by
    have hh := g.center _ f.value
    rw [map_sub,map_sub,sub_eq_zero,g.φ.commutes,PowerSeries.algebraMap_apply,
      PowerSeries.coeff_C,if_pos rfl] at hh
    exact hh
  apply PowerSeries.ext
  intro n
  rw [map_zero]
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    have he := g.deriv x n
    rw [f.diff,map_mul,PowerSeries.coeff_mul,Finset.sum_eq_single_of_mem (0,n)
      (Finset.HasAntidiagonal.mem_antidiagonal.mpr (zero_add _))] at he
    · change PowerSeries.coeff 0 (g.φ f.g) * _ = _ at he
      rw [hr,← sub_eq_zero,← sub_mul] at he
      apply (mul_eq_zero.mp he).resolve_left
      apply sub_ne_zero.mpr
      intro hh
      rw [← map_natCast (algebraMap ℂ K)] at hh
      have e := (algebraMap ℂ K).injective hh
      have hn := f.neg
      rw [e,Complex.natCast_re] at hn
      exact (Nat.cast_nonneg n).not_gt hn
    intro k hk he
    have hsum := Finset.HasAntidiagonal.mem_antidiagonal.mp hk
    have hlt : k.2 < n := by
      by_contra! hn
      exact he (Prod.ext (by omega) (by omega))
    rw [ih _ hlt,mul_zero]

end

end QS.ParticularAlg.Fast.Branch.Fixed
