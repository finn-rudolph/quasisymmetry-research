module

public import QS.Defs.IsGerm
import QS.Proofs.PlaceInduced
import QS.Proofs.PlaceCurve
import QS.Proofs.SurfaceCoordinates
import QS.Proofs.TypeIIArclength
import QS.Proofs.TypeIIDescent
import QS.Proofs.TypeIICanonicalJets
import QS.Lib.MovingDerivation
import QS.Lib.LaurentSubstitution
import Mathlib.Analysis.Complex.Polynomial.Basic
import Mathlib.Tactic

public section

namespace QS.CurveNoPoleIIProof

open TStar HahnSeries

/-- The three regular inputs of M152's type-(ii) chart. -/
structure Canonical (k : Constants ℂ) where
  φ : ChartRing →ₐ[ℂ] LaurentSeries ℂ
  W : LaurentSeries ℂ
  germ : IsGerm k φ W
  curvature : φ (coord .t) = single (2 : ℤ) (-1/4)
  speed_regular : 0 ≤ W.orderTop
  speed_zero : W.coeff 0 = 1
  centre_regular : 0 ≤ (φ (xMean k)).orderTop
  difference_regular : 0 ≤ (φ (coord .c - coord .d)).orderTop

/-- The first two W12 coefficients force the speed's linear term and determine the
constant term of the centre. This makes the dilation at x₀ legitimate under the frozen guard. -/
theorem first_coefficients {k : Constants ℂ} (c : Canonical k) :
    c.W.coeff 1 = 0 ∧ 2 * (c.φ (xMean k)).coeff 0 ^ 2 = k.hF := by
  obtain ⟨h₁,h₂⟩ := TypeIIJets.canonical_row k c.φ c.W c.germ c.curvature
    c.speed_regular c.speed_zero c.centre_regular c.difference_regular
  have hr : c.φ (row k 1) = 0 := c.germ.1 _ (Ideal.subset_span ⟨(0, 1), rfl⟩)
  rw [hr, coeff_zero, zero_eq_mul] at h₁
  have hw := h₁.resolve_left (by norm_num)
  have he := h₂ hw
  rw [hr, coeff_zero, neg_zero, zero_div] at he
  exact ⟨hw, sub_eq_zero.mp he.symm⟩

private theorem normalize {k : Constants ℂ}
    (ψ : ChartRing →ₐ[ℂ] LaurentSeries ℂ) (V : LaurentSeries ℂ) (hg : IsGerm k ψ V)
    (hx : 0 ≤ (ψ (xMean k)).orderTop) (hy : 0 ≤ (ψ (coord .c - coord .d)).orderTop)
    (hu : 0 < (ψ (coord .t * ell k ^ 2 + 1)).orderTop) : Nonempty (Canonical k) := by
  let t := ψ (coord .t)
  let l := ψ (ell k)
  change 0 < (ψ (coord .t * ell k ^ 2 + 1)).orderTop at hu
  rw [map_add, map_mul, map_pow, map_one] at hu
  change 0 < (t * l ^ 2 + 1).orderTop at hu
  have he : (t * l^2).orderTop = 0 := by
    rcases lt_trichotomy (t*l^2).orderTop 0 with h | h | h
    · rw [orderTop_add_eq_left ((orderTop_one (Γ := ℤ) (R := ℂ)).symm ▸ h)] at hu
      exact (lt_asymm hu h).elim
    · exact h
    · rw [orderTop_add_eq_right ((orderTop_one (Γ := ℤ) (R := ℂ)).symm ▸ h), orderTop_one] at hu
      exact (lt_irrefl _ hu).elim
  rw [pow_two, orderTop_mul, orderTop_mul] at he
  have ht : 0 < t.orderTop := hg.2.2.2
  have hl : l.orderTop < 0 := by
    by_contra! h
    exact (ne_of_gt (add_pos_of_pos_of_nonneg ht (add_nonneg h h))) he
  have hsum : 2 • l.orderTop + t.orderTop = 0 := by rwa [two_nsmul, add_comm]
  obtain ⟨n,s,hn,hol,hot,_,hos,ds⟩ := typeII_arclength k ψ V hg hl hsum
  obtain ⟨hsl,hst⟩ := typeII_initial_balance k ψ V hg n hn s hos ds hot hol
    (by simpa only [map_add,map_mul,map_pow,map_one] using hu)
  lift n to ℕ using hn.le with m
  obtain ⟨φ,B,hg',ht',hw,hx',hy'⟩ := TypeIIJets.ramified_chart k ψ V hg m
    (by exact_mod_cast hn) s hos hot hol hsl hst hx hy
  obtain ⟨θ,W,hθ,htθ,hwθ,hxθ,hyθ⟩ := TypeIIJets.descend_chart k φ B hg' m
    (by exact_mod_cast hn) ht' hw _ _ hx' hy'
  exact ⟨⟨θ,W,hθ,htθ,LaurentSubstitution.RegularLead_nonneg hwθ,hwθ.coeff_eq,
    LaurentSubstitution.RegularLead_nonneg hxθ,LaurentSubstitution.RegularLead_nonneg hyθ⟩⟩

/-- Transport from a normalized place of a moving curve to the coefficient chart. -/
theorem canonical_of_place (k : Constants ℂ) (I : Ideal ChartRing) (hI : I.IsPrime)
    (hJ : J k ≤ I) (hst : IsDStable k I) (hm : Moving k I) (htr : trdegMod I = 1)
    (ν : AddValuation (FunctionField I) (WithTop ℤ)) (hν : IsPlace ν)
    (ht : 0 < ν (toFF I (coord .t))) (hx : 0 ≤ ν (toFF I (xMean k)))
    (hy : 0 ≤ ν (toFF I (coord .c - coord .d)))
    (hu : 0 < ν (toFF I (coord .t * ell k ^ 2 + 1))) : Nonempty (Canonical k) := by
  obtain ⟨δ,hδ,-⟩ := PlaceInduced.proof k I hI hst (FunctionField I)
  obtain ⟨p,hp⟩ := hν.normalized
  obtain ⟨⟨φ,hinj,hc,-,hord,-,hder⟩,-⟩ :=
    PlaceCurve.proof k I hI hst hm htr (FunctionField I) δ hδ ν hν p hp
  have hext : ∀ f : ChartRing, toExt I (FunctionField I) f = toFF I f := fun _ => rfl
  let ψ : ChartRing →ₐ[ℂ] LaurentSeries ℂ :=
    { toRingHom := φ.comp (toFF I)
      commutes' := fun c => by
        change φ (toFF I (algebraMap ℂ ChartRing c)) = algebraMap ℂ (LaurentSeries ℂ) c
        rw [← hext, toExt_const, hc, HahnSeries.algebraMap_apply' ℤ, PowerSeries.algebraMap_apply,
          HahnSeries.ofPowerSeries_C]
        simp }
  have hψ : ∀ f : ChartRing, ψ f = φ (toFF I f) := fun _ => rfl
  have order (f : ChartRing) : (ψ f).orderTop = ν (toFF I f) := hord _
  have hg : IsGerm k ψ (φ (δ p)) := by
    refine ⟨fun f hf => ?_, fun f => ?_, ?_, (order _).symm ▸ ht⟩
    · rw [hψ, ← hext, (toExt_eq_zero_iff I _ f).mpr (hJ hf), map_zero]
    · rw [hψ,hψ,← hext,← hδ f,hext,hder]
    · intro hz
      obtain ⟨y,hy'⟩ := hm.exists_induced_ne_zero hδ
      apply hy'
      apply hinj
      rw [hder,hz,zero_mul,map_zero]
  exact normalize ψ _ hg ((order _).symm ▸ hx) ((order _).symm ▸ hy) ((order _).symm ▸ hu)

end QS.CurveNoPoleIIProof
