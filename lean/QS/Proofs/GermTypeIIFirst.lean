module

public import QS.Statements.GermTypeIIFirst
import QS.Proofs.TypeIICanonicalJets
import QS.Proofs.TypeIIDescent
import QS.Lib.LaurentSubstitution
import Mathlib.Algebra.CharP.Algebra

namespace QS

open TStar HahnSeries

/-- Passage from the arclength balance to the canonical variable p with t = -p²/4.
The regular-singular spectrum in the scaled field excludes fractional exponents.
The assertion records the two bounded series and the centre coefficient used by the rows. -/
theorem typeII_canonical_chart (k : Constants ℂ) {K : Type*} [Field K] [Algebra ℂ K]
    [IsAlgClosed K] (ψ : ChartRing →ₐ[ℂ] LaurentSeries K) (V : LaurentSeries K) (hg : IsGerm k ψ V)
    (hx : 0 ≤ (ψ (xMean k)).orderTop) (hy : 0 ≤ (ψ (coord .c - coord .d)).orderTop)
    (n : ℤ) (hn : 0 < n) (s : LaurentSeries K) (hs : s.orderTop = (n : WithTop ℤ))
    (hd : V * LaurentSeries.derivative K s = 1)
    (ht : (ψ (coord .t)).orderTop = ((2*n : ℤ) : WithTop ℤ))
    (hl : (ψ (ell k)).orderTop = ((-n : ℤ) : WithTop ℤ))
    (hsl : s.leadingCoeff * (ψ (ell k)).leadingCoeff = -2)
    (hst : 4 * (ψ (coord .t)).leadingCoeff = -s.leadingCoeff ^ 2) :
    ∃ (φ : ChartRing →ₐ[ℂ] LaurentSeries K) (W : LaurentSeries K),
      IsGerm k φ W ∧ φ (coord .t) = HahnSeries.single (2 : ℤ) (-1/4) ∧
      0 ≤ W.orderTop ∧ W.coeff 0 = 1 ∧ 0 ≤ (φ (xMean k)).orderTop ∧
      0 ≤ (φ (coord .c - coord .d)).orderTop ∧
      (φ (xMean k)).coeff 0 = (ψ (xMean k)).coeff 0 := by
  let : CharZero K := charZero_of_injective_algebraMap (algebraMap ℂ K).injective
  lift n to ℕ using hn.le with m
  obtain ⟨φ,B,hg',ht',hW,hx',hy'⟩ := TypeIIJets.ramified_chart k ψ V hg m (by exact_mod_cast hn)
    s hs ht hl hsl hst hx hy
  obtain ⟨θ,W,hθ,htθ,hWθ,hxθ,hyθ⟩ := TypeIIJets.descend_chart k φ B hg' m
    (by exact_mod_cast hn) ht' hW _ _ hx' hy'
  exact ⟨θ,W,hθ,htθ,LaurentSubstitution.RegularLead_nonneg hWθ,hWθ.coeff_eq,
    LaurentSubstitution.RegularLead_nonneg hxθ,LaurentSubstitution.RegularLead_nonneg hyθ,hxθ.coeff_eq⟩

/-- The two initial coefficients of the frozen W12 row in the canonical type-(ii) chart,
after applying the field equations to eliminate the two derivative residuals. -/
theorem typeII_canonical_row_coefficients (k : Constants ℂ) {K : Type*} [Field K] [Algebra ℂ K]
    (φ : ChartRing →ₐ[ℂ] LaurentSeries K) (W : LaurentSeries K) (hg : IsGerm k φ W)
    (ht : φ (coord .t) = HahnSeries.single (2 : ℤ) (-1/4)) (hw : 0 ≤ W.orderTop)
    (hw0 : W.coeff 0 = 1) (hx : 0 ≤ (φ (xMean k)).orderTop)
    (hy : 0 ≤ (φ (coord .c - coord .d)).orderTop) :
    (φ (row k 1)).coeff (-4) = -60 * W.coeff 1 ∧
    (W.coeff 1 = 0 → -(φ (row k 1)).coeff (-3) / 12 =
      2 * (φ (xMean k)).coeff 0 ^ 2 - algebraMap ℂ K k.hF) := by
  let : CharZero K := charZero_of_injective_algebraMap (algebraMap ℂ K).injective
  exact TypeIIJets.canonical_row k φ W hg ht hw hw0 hx hy

public theorem GermTypeIIFirst.proof : GermTypeIIFirst := by
  intro k K _ _ _ ψ V hg ord hx hy hl ht hunit
  let : CharZero K := charZero_of_injective_algebraMap (algebraMap ℂ _).injective
  obtain ⟨n, s, hn, hol, hot, _, hos, ds⟩ := typeII_arclength k ψ V hg hl ht
  obtain ⟨hsl, hst⟩ := typeII_initial_balance k ψ V hg n hn s hos ds hot hol hunit
  obtain ⟨φ, W, hg', htc, hw, hw0, hxc, hyc, hconst⟩ :=
    typeII_canonical_chart k ψ V hg hx hy n hn s hos ds hot hol hsl hst
  obtain ⟨h1, h2⟩ := typeII_canonical_row_coefficients k φ W hg' htc hw hw0 hxc hyc
  have hrow : φ (row k 1) = 0 := hg'.1 _ (Ideal.subset_span ⟨(0, 1), rfl⟩)
  rw [hrow, coeff_zero, zero_eq_mul] at h1
  have hw1 := h1.resolve_left (by norm_num)
  have he := h2 hw1
  rw [hrow, coeff_zero, neg_zero, zero_div, hconst] at he
  exact sub_eq_zero.mp he.symm

end QS
