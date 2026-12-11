module

public import QS.Statements.NoSurfaceAlgCentre
import QS.Proofs.AlgebraicCentreReduction
import QS.Proofs.AlgebraicPositionRatio
import QS.Lib.ResidueParameters
import QS.Proofs.SurfaceParameters
import QS.Proofs.OneSlopeSurface
import QS.Proofs.PositionPoleSpeed
import QS.Proofs.PlaceInduced
import QS.Lib.GenericParameterPlace

namespace QS

open TStar
open scoped IntermediateField

/-- X84's finite-curvature position divisor after the speed estimate. The two positions
have the same finite pole order and the scaled derivation preserves all order cutoffs. -/
theorem positionPole_regular_rows (k : Constants ℂ) (hk : k.dl * k.hF ≠ 0)
    (I : Ideal ChartRing) [I.IsPrime] (hJ : J k ≤ I)
    (δ : Derivation ℂ (FunctionField I) (FunctionField I)) (hi : IsInduced k I δ)
    (ν : AddValuation (FunctionField I) (WithTop ℤ)) (hν : IsPlace ν)
    (ht : ResidueIndep ν ![toFF I (coord .t)]) (n : ℤ) (hn : n < 0)
    (hs : ν (toFF I (coord .c + coord .d)) = n)
    (hc : ν (toFF I (coord .c)) = n) (hd : ν (toFF I (coord .d)) = n)
    (hx : IsAlgebraic ℂ⟮toFF I (coord .t)⟯ (toFF I (xMean k)))
    (f g : FunctionField I) (hf : IsAlgebraic ℂ⟮toFF I (coord .t)⟯ f)
    (hg : IsAlgebraic ℂ⟮toFF I (coord .t)⟯ g)
    (hy : toFF I (coord .c - coord .d) = f * toFF I (coord .c + coord .d) + g)
    (hreg : ∀ z, ν z ≤ ν ((toFF I (coord .c + coord .d))⁻¹ * δ z)) : False := sorry

/-- The remaining raw-row exclusion at a pole of the position sum, generic in the
curvature parameter. Both stationary metric slopes have already been excluded. -/
theorem algebraicCentre_positionPole (k : Constants ℂ) (hk : k.dl * k.hF ≠ 0)
    (I : Ideal ChartRing) [I.IsPrime] (hJ : J k ≤ I) (hD : IsDStable k I)
    (_hm : Moving k I) (hdim : trdegMod I = 2)
    (_ha : ¬ ConstMod I (coord .a))
    (_hb : ¬ ConstMod I (coord .a + algebraMap ℂ ChartRing k.dl * coord .t))
    (hx : IsAlgebraic ℂ⟮toFF I (coord .t)⟯ (toFF I (xMean k)))
    (ν : AddValuation (FunctionField I) (WithTop ℤ)) (hν : IsPlace ν)
    (hp : 0 < ν (toFF I (coord .c + coord .d))⁻¹)
    (ht : ResidueIndep ν ![toFF I (coord .t)])
    (hbase : ∀ z : FunctionField I, z ≠ 0 → IsAlgebraic ℂ⟮toFF I (coord .t)⟯ z → ν z = 0)
    (f g : FunctionField I) (hf : IsAlgebraic ℂ⟮toFF I (coord .t)⟯ f)
    (hg : IsAlgebraic ℂ⟮toFF I (coord .t)⟯ g) (h₁ : f ≠ 1) (h₂ : f ≠ -1)
    (hy : toFF I (coord .c - coord .d) = f * toFF I (coord .c + coord .d) + g)
    (_hr : 0 < ν ((toFF I (coord .c - coord .d)) / toFF I (coord .c + coord .d) - f)) : False := by
  let π := toFF I
  let s := π (coord .c + coord .d)
  have hsn : s ≠ 0 := by
    intro hz
    have has : IsAlgebraic ℂ⟮π (coord .t)⟯ s := hz ▸ isAlgebraic_zero
    have h := trdeg_le_one_of_algebraic_centre_sum k (left_ne_zero_of_mul hk) I hD hx has
    rw [hdim] at h
    norm_num at h
  obtain ⟨n,hval⟩ := WithTop.ne_top_iff_exists.mp (ν.ne_top_iff.mpr hsn)
  change 0 < ν s⁻¹ at hp
  rw [ν.map_inv,←hval] at hp
  have hn : n < 0 := by exact neg_pos.mp (WithTop.coe_pos.mp hp)
  have bounded {z : FunctionField I} (hz : IsAlgebraic ℂ⟮π (coord .t)⟯ z) : 0 ≤ ν z := by
    by_cases h : z = 0
    · simp [h]
    · exact (hbase z h hz).ge
  have hfplus : 1+f ≠ 0 := fun h => h₂ (by linear_combination h)
  have hfminus : 1-f ≠ 0 := fun h => h₁ (sub_eq_zero.mp h).symm
  have hs : ν (π (coord .c) + π (coord .d)) = n := (map_add π _ _ ▸ hval.symm : _)
  obtain ⟨hc,hd⟩ := PositionPole.position_orders n hn hs
    (hbase _ hfplus (isAlgebraic_one.add hf)) (hbase _ hfminus (isAlgebraic_one.sub hf))
    (bounded hg) (val_natCast_at_place hν 2 (by decide)) (by simpa only [π,map_sub,map_add] using hy)
  obtain ⟨δ,hi,_⟩ := PlaceInduced.proof k I inferInstance hD (FunctionField I)
  have he := PositionPole.scaled_derivation I hD hi hν hdim ht (bounded hx) n hn hval.symm hc hd
  exact positionPole_regular_rows k hk I hJ δ hi ν hν ht n hn hval.symm hc hd hx f g hf hg hy he

public theorem NoSurfaceAlgCentre.proof : NoSurfaceAlgCentre := by
  intro k hk I hI hJ hD hm hdim ht hrel
  have hdl := left_ne_zero_of_mul hk
  have hx := algebraic_of_relation_mod I _ _ ht hrel
  have imposs (h : trdegMod I ≤ 1) : False := by
    rw [hdim] at h
    norm_num at h
  have slopes := fun h => imposs (OneSlopeSurface.proof k hdl I hI hJ hD h)
  let t := toFF I (coord .t)
  let s := toFF I (coord .c + coord .d)
  have hs : Transcendental ℂ⟮t⟯ s := fun hs =>
    imposs (trdeg_le_one_of_algebraic_centre_sum k hdl I hD hx hs)
  have hi := independent_pair_of_transcendental s⁻¹ t (transcendental_of_nonconstant I _ ht)
    (fun h => hs (IsAlgebraic.inv_iff.mp h))
  let : Algebra.EssFiniteType ℂ (FunctionField I) := functionField_essFiniteType I
  obtain ⟨ν, hν, hp, htr⟩ := exists_generic_parameter_place _ _ hi hdim
  have h₁ := fun h => slopes (Or.inl h)
  have h₂ := fun h => slopes (Or.inr h)
  obtain ⟨f, g, hf, hg, hf₁, hf₂, hy⟩ := algebraic_position_ratio k hdl I hD hdim h₁ h₂ hx
  have hbase (z : FunctionField I) (hz : z ≠ 0) (ha : IsAlgebraic ℂ⟮t⟯ z) : ν z = 0 := by
    apply htr.value_of_algebraic hz
    rw [show Set.range ![t] = {t} by ext a; simp [Matrix.range_cons]]
    exact ha
  apply algebraicCentre_positionPole k hk I hJ hD hm hdim h₁ h₂ hx ν hν hp htr hbase f g hf hg hf₁ hf₂ hy
  change 0 < ν (toFF I (coord .c - coord .d) / s - f)
  change toFF I (coord .c - coord .d) = f*s+g at hy
  rw [hy, add_div, mul_div_cancel_right₀ _ hs.ne_zero, add_sub_cancel_left, div_eq_mul_inv, ν.map_mul]
  by_cases hgz : g = 0
  · simp [hgz]
  rwa [hbase g hgz hg, zero_add]

end QS
