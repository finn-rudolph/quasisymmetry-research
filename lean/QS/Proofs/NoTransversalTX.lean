module

public import QS.Statements.NoTransversalTX
import QS.Proofs.PlaceShiftTX
import QS.Proofs.PlaceLeaf
import QS.Proofs.GermCellII
import QS.Proofs.GermTypeIIFirst
import QS.Proofs.SurfaceCoordinates
import QS.Lib.ValuationTaylor
import QS.Lib.LaurentCoefficientMap
import Mathlib.FieldTheory.IsAlgClosed.AlgebraicClosure

namespace QS

open TStar HahnSeries

private theorem quadratic_residue_impossible {F : Type} [Field F] [Algebra ℂ F]
    {ν : AddValuation F (WithTop ℤ)} (hc : ∀ c : ℂ, c ≠ 0 → ν (algebraMap ℂ F c) = 0)
    (x : valRing ν) (hx : ResidueIndep ν ![(x : F)]) (b : ℂ) (hb : b ≠ 0) :
    2 * (resMap ν x)^2 ≠ resMap ν (valuationRingConstants ν hc b) := by
  intro h
  let P : MvPolynomial (Fin 1) ℂ := 2 * MvPolynomial.X 0 ^ 2 - MvPolynomial.C b
  have hP : P ≠ 0 := by
    intro hz
    have q := congrArg (MvPolynomial.aeval (fun _ : Fin 1 => (0 : ℂ))) hz
    simp [P, hb] at q
  have hz := hx.2 P hP
  have he : resMap ν (2 * x ^ 2 - valuationRingConstants ν hc b) = 0 := by rw [map_sub, map_mul, map_ofNat, map_pow, h, sub_self]
  have hv := (residue_zero_iff_pos ν _).mp he
  apply (ne_of_gt hv)
  change ν (2 * (x : F) ^ 2 - algebraMap ℂ F b) = 0
  simpa [P] using hz

public theorem NoTransversalTX.proof : NoTransversalTX := by
  intro k hk I hI hJ hstab hmov hdim F _ _ _ _ _ δ hind ν hν val ht hx hl hlt
  obtain ⟨s, _, _, htrans, _⟩ := PlaceShiftTX.proof k I hI hJ hstab hmov hdim F δ hind ν hν ht hx
  obtain ⟨p, hp⟩ := hν.normalized
  obtain ⟨Ψ, _, hc, _, hord, hres, hV, hder⟩ :=
    PlaceLeaf.proof F δ ν hν.trivial_on_const s (htrans hlt) p hp
  let K := AlgebraicClosure (ResField ν)
  let ι := algebraMap (ResField ν) K
  let cO := valuationRingConstants ν hν.trivial_on_const
  let α := ι.comp ((resMap ν).comp cO)
  let := α.toAlgebra
  let e := laurentCoefficientMap ι
  let π := toExt I F
  let ψ : ChartRing →ₐ[ℂ] LaurentSeries K :=
    { toRingHom := e.comp (Ψ.comp π)
      commutes' := fun c => by
        obtain ⟨g, hg, hΨg⟩ := hc c
        have hgc : g = cO c := Subtype.ext hg
        change e (Ψ (toExt I F (algebraMap ℂ ChartRing c))) = _
        rw [toExt_const, hΨg, hgc, HahnSeries.algebraMap_apply' ℤ,
          PowerSeries.algebraMap_apply, HahnSeries.ofPowerSeries_C, HahnSeries.C_apply]
        exact HahnSeries.map_single ι.toMonoidWithZeroHom.toZeroHom }
  have ord (f : ChartRing) : (ψ f).orderTop = ν (π f) :=
    (laurentCoefficientMap_order ι _).trans (hord _)
  let V := e (Ψ (δ p))
  have hgerm : IsGerm k ψ V := by
    refine ⟨fun f hf => ?_, fun f => ?_, ?_, (ord _).symm ▸ ht⟩
    · change e (Ψ (toExt I F f)) = 0
      rw [(toExt_eq_zero_iff I F f).mpr (hJ hf), map_zero, map_zero]
    · change e (Ψ (toExt I F (D k f))) = V * LaurentSeries.derivative K (e (Ψ (π f)))
      rw [← hind, hder, map_mul, laurentCoefficientMap_derivative]
    · intro h
      have hv := (laurentCoefficientMap_order ι (Ψ (δ p))).trans hV
      change V.orderTop = _ at hv
      rw [h, orderTop_zero] at hv
      exact WithTop.coe_ne_top hv.symm
  have hxb : 0 ≤ ν (π (xMean k)) := hx.1 0
  obtain ⟨hsum, hroot, hspin⟩ :=
    GermCellII.proof k hk K ψ V hgerm (by simpa only [ord] using hxb) (by simpa only [ord] using hl)
  let A := (valRing ν).toSubring.comap π
  have bounded (f : ChartRing) : f ∈ A ↔ 0 ≤ ν (π f) := mem_valRing ν _
  have hconst (c : ℂ) : algebraMap ℂ ChartRing c ∈ A := by
    apply (bounded _).mpr
    rw [show π (algebraMap ℂ ChartRing c) = _ from toExt_const I F c]
    exact (mem_valRing ν _).mp (cO c).property
  have hd := coord_diff_mem_of_spin hconst k ((bounded _).mpr ht.le)
    ((bounded _).mpr ((ord _) ▸ hspin))
  have hfirst := GermTypeIIFirst.proof k K ψ V hgerm (by simpa only [ord] using hxb)
    (by simpa only [ord] using (bounded _).mp hd) (by simpa only [ord] using hl) hsum hroot
  let x : valRing ν := ⟨π (xMean k), (mem_valRing ν _).mpr hxb⟩
  apply quadratic_residue_impossible hν.trivial_on_const x hx k.hF (right_ne_zero_of_mul hk)
  apply ι.injective
  rw [map_mul, map_ofNat, map_pow]
  change 2 * ι ((Ψ (x : F)).coeff 0) ^ 2 = ι (resMap ν (cO k.hF)) at hfirst
  rwa [hres] at hfirst

end QS
