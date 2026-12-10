module

public import Mathlib.RingTheory.Polynomial.Resultant.Basic

namespace QS

open Polynomial

/-- Two polynomial equations with a common root give a relation among their coefficients.
A specialization preserving the full degree of the first equation and making the pair
coprime proves that the resulting coefficient relation is nonzero. -/
public theorem exists_relation_of_coprime_specialization {A F K : Type*} [CommRing A]
    [Field F] [Field K] (p q : Polynomial A) (ev : A →+* F) (z : F)
    (hp : p.eval₂ ev z = 0) (hq : q.eval₂ ev z = 0) (σ : A →+* K)
    (hdeg : (p.map σ).natDegree = p.natDegree) (hpos : p.natDegree ≠ 0)
    (hcp : IsCoprime (p.map σ) (q.map σ)) : ∃ r : A, r ≠ 0 ∧ ev r = 0 := by
  let r := p.resultant q
  have e := Polynomial.exists_mul_add_mul_eq_C_resultant p q le_rfl le_rfl (.inl hpos)
  obtain ⟨u, v, _, _, huv⟩ := e
  have he := congrArg (Polynomial.eval₂RingHom ev z) huv
  rw [map_add, map_mul, map_mul, Polynomial.coe_eval₂RingHom] at he
  simp only [Polynomial.eval₂_C, hp, hq, zero_mul, add_zero] at he
  refine ⟨r, ?_, he.symm⟩
  intro hr
  have hz := congrArg σ hr
  change σ (p.resultant q p.natDegree q.natDegree) = σ 0 at hz
  rw [← Polynomial.resultant_map_map, map_zero, ← hdeg] at hz
  let g := q.map σ
  let f := p.map σ
  have hv : g.natDegree ≤ q.natDegree := Polynomial.natDegree_map_le
  obtain ⟨j, hj⟩ := Nat.exists_eq_add_of_le hv
  change f.resultant g f.natDegree q.natDegree = 0 at hz
  rw [hj, Polynomial.resultant_add_right_deg _ _ _ _ _ le_rfl, Polynomial.coeff_natDegree] at hz
  have hn : f ≠ 0 := by
    intro h
    apply hpos
    rw [← hdeg]
    change f.natDegree = 0
    rw [h, Polynomial.natDegree_zero]
  exact (mul_ne_zero (pow_ne_zero _ (Polynomial.leadingCoeff_ne_zero.mpr hn)) (f.resultant_ne_zero g hcp)) hz

end QS
