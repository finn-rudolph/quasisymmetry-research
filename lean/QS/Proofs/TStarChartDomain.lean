module

public import QS.Defs.TStarChart
public import Mathlib.RingTheory.AlgebraicIndependent.Defs
import Mathlib.RingTheory.AlgebraicIndependent.Basic
import Mathlib.RingTheory.Localization.FractionRing
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Ring.Hom.InjSurj

/-! The chart ring embeds into the field of rational functions in the seven coordinates. So it
is an integral domain, and the seven coordinates are algebraically independent over `ℂ` in it.
The embedding sends the three inverse symbols to the inverses of `t`, `c`, `d`; it is injective
because a power of `t c d` times any element of the chart ring is a polynomial in the
coordinates. -/

namespace QS.TStar

open MvPolynomial

noncomputable section

private abbrev RatField := FractionRing (MvPolynomial Coord ℂ)

private def polyVal : Coord ⊕ Fin 3 → RatField :=
  Sum.elim (fun i => algebraMap (MvPolynomial Coord ℂ) RatField (X i))
    (fun j => (algebraMap (MvPolynomial Coord ℂ) RatField (X (position j)))⁻¹)

private def polyEmb : Poly →ₐ[ℂ] RatField := aeval polyVal

private theorem relations_le : relations ≤ RingHom.ker polyEmb.toRingHom := by
  apply Ideal.span_le.mpr
  rintro _ ⟨j, rfl⟩
  change polyEmb (relation j) = 0
  simp [relation, polyEmb, polyVal, x, xi]

private def emb : ChartRing →ₐ[ℂ] RatField :=
  Ideal.Quotient.liftₐ relations polyEmb (fun _ hp => relations_le hp)

private theorem emb_proj (p : Poly) : emb (proj p) = polyEmb p := rfl

private theorem emb_coord (i : Coord) :
    emb (coord i) = algebraMap (MvPolynomial Coord ℂ) RatField (X i) := by
  simp [coord, emb_proj, polyEmb, polyVal, x]

private theorem emb_aeval (q : MvPolynomial Coord ℂ) :
    emb (aeval coord q) = algebraMap (MvPolynomial Coord ℂ) RatField q := by
  have h : emb.comp (aeval coord) = IsScalarTower.toAlgHom ℂ (MvPolynomial Coord ℂ) RatField := by
    apply algHom_ext
    intro i
    simp [emb_coord]
  exact DFunLike.congr_fun h q

private theorem coord_mul_xi (j : Fin 3) : coord (position j) * proj (xi j) = 1 := by
  have h : proj (relation j) = 0 :=
    Ideal.Quotient.eq_zero_iff_mem.mpr (Ideal.subset_span ⟨j, rfl⟩)
  rw [relation, map_sub, map_mul, map_one, sub_eq_zero] at h
  exact h

/-- The product `t c d`, a unit of the chart ring. -/
private def tau : ChartRing := ∏ j : Fin 3, coord (position j)

private theorem tau_mul_sig : tau * ∏ j : Fin 3, proj (xi j) = 1 := by
  rw [tau, ← Finset.prod_mul_distrib]
  simp [coord_mul_xi]

private theorem aeval_T :
    aeval coord (∏ j : Fin 3, (X (position j) : MvPolynomial Coord ℂ)) = tau := by
  simp [tau, map_prod]

private theorem tau_mul_xi (j : Fin 3) : tau * proj (xi j) =
    aeval coord (∏ i ∈ Finset.univ.erase j, (X (position i) : MvPolynomial Coord ℂ)) := by
  rw [tau, ← Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ j), mul_right_comm,
    coord_mul_xi, one_mul, map_prod]
  simp

/-- Clearing denominators: a power of `t c d` times `f` is a polynomial in the coordinates. -/
private theorem clear (f : ChartRing) :
    ∃ (N : ℕ) (q : MvPolynomial Coord ℂ), tau ^ N * f = aeval coord q := by
  obtain ⟨p, rfl⟩ := Ideal.Quotient.mkₐ_surjective ℂ relations f
  change ∃ (N : ℕ) (q : MvPolynomial Coord ℂ), tau ^ N * proj p = aeval coord q
  induction p using MvPolynomial.induction_on with
  | C r => exact ⟨0, C r, by simp [proj]⟩
  | add p q hp hq =>
    obtain ⟨N1, q1, h1⟩ := hp
    obtain ⟨N2, q2, h2⟩ := hq
    refine ⟨N1 + N2, (∏ j : Fin 3, X (position j)) ^ N2 * q1 +
      (∏ j : Fin 3, X (position j)) ^ N1 * q2, ?_⟩
    rw [map_add, map_add, map_mul, map_mul, map_pow, map_pow, aeval_T, ← h1, ← h2]
    ring
  | mul_X p i hp =>
    obtain ⟨N, q, h⟩ := hp
    cases i with
    | inl i =>
      refine ⟨N, q * X i, ?_⟩
      rw [map_mul, map_mul, aeval_X, ← h]
      change tau ^ N * (proj p * coord i) = _
      ring
    | inr j =>
      refine ⟨N + 1, q * ∏ i ∈ Finset.univ.erase j, X (position i), ?_⟩
      rw [map_mul, map_mul, ← tau_mul_xi, ← h]
      change tau ^ (N + 1) * (proj p * proj (xi j)) = _
      ring

private theorem emb_injective : Function.Injective emb := by
  rw [injective_iff_map_eq_zero]
  intro f hf
  obtain ⟨N, q, h⟩ := clear f
  have hq : algebraMap (MvPolynomial Coord ℂ) RatField q = 0 := by
    rw [← emb_aeval, ← h, map_mul, hf, mul_zero]
  have hq0 : q = 0 := by
    apply IsFractionRing.injective (MvPolynomial Coord ℂ) RatField
    rw [hq, map_zero]
  rw [hq0, map_zero] at h
  calc f = ((∏ j : Fin 3, proj (xi j)) ^ N * tau ^ N) * f := by
        rw [← mul_pow, mul_comm _ tau, tau_mul_sig, one_pow, one_mul]
    _ = (∏ j : Fin 3, proj (xi j)) ^ N * (tau ^ N * f) := by ring
    _ = 0 := by rw [h, mul_zero]

/-- The chart ring `ℂ[t±, c±, d±, a, u, v, η]` is an integral domain. -/
public theorem isDomain_chartRing : IsDomain ChartRing :=
  emb_injective.isDomain emb

/-- The seven coordinates are algebraically independent over `ℂ` in the chart ring. -/
public theorem algebraicIndependent_coord : AlgebraicIndependent ℂ coord := by
  apply AlgebraicIndependent.of_comp emb
  have h := (algebraicIndependent_X Coord ℂ).map'
    (f := IsScalarTower.toAlgHom ℂ (MvPolynomial Coord ℂ) RatField) (IsFractionRing.injective _ _)
  convert h using 1
  funext i
  simp [emb_coord]

end

end QS.TStar
