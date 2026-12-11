module

public import QS.Defs.IsGerm
import QS.Proofs.PlaceInduced
import QS.Proofs.PlaceCurve
import QS.Proofs.SurfaceCoordinates
import QS.Lib.MovingDerivation

namespace QS.CurveNoPoleIProof
open TStar

/-- A moving prime curve and a place over t=0 give a complex Laurent germ
realizing the valuation on every chart coordinate and every polynomial in them. -/
public theorem exists_germ (k : Constants ℂ) (I : Ideal ChartRing) [hI : I.IsPrime]
    (hJ : J k ≤ I) (hst : IsDStable k I) (hm : Moving k I) (htr : trdegMod I = 1)
    (ν : AddValuation (FunctionField I) (WithTop ℤ)) (hν : IsPlace ν)
    (ht : 0 < ν (toFF I (coord .t))) :
    ∃ (ψ : ChartRing →ₐ[ℂ] LaurentSeries ℂ) (V : LaurentSeries ℂ),
      IsGerm k ψ V ∧ ∀ f, (ψ f).orderTop = ν (toFF I f) := by
  obtain ⟨δ, hδ, -⟩ := PlaceInduced.proof k I hI hst (FunctionField I)
  obtain ⟨p, hp⟩ := hν.normalized
  obtain ⟨⟨φ, hinj, hc, -, hord, -, hder⟩, -⟩ :=
    PlaceCurve.proof k I hI hst hm htr (FunctionField I) δ hδ ν hν p hp
  have hext (f : ChartRing) : toExt I (FunctionField I) f = toFF I f := rfl
  let ψ : ChartRing →ₐ[ℂ] LaurentSeries ℂ := {
    toRingHom := φ.comp (toFF I)
    commutes' := fun c => by
      change φ (toFF I (algebraMap ℂ ChartRing c)) = algebraMap ℂ (LaurentSeries ℂ) c
      rw [← hext, toExt_const, hc, HahnSeries.algebraMap_apply' ℤ, PowerSeries.algebraMap_apply,
        HahnSeries.ofPowerSeries_C]
      simp }
  have hψ (f : ChartRing) : ψ f = φ (toFF I f) := rfl
  have ho (f : ChartRing) : (ψ f).orderTop = ν (toFF I f) := hord _
  refine ⟨ψ, φ (δ p), ⟨?_, ?_, ?_, (ho _) ▸ ht⟩, ho⟩
  · intro f hf
    rw [hψ, ← hext, (toExt_eq_zero_iff I _ f).mpr (hJ hf), map_zero]
  · intro f
    rw [hψ, hψ, ← hext, ← hδ f, hext, hder]
  · intro h0
    obtain ⟨y, hy⟩ := hm.exists_induced_ne_zero hδ
    exact hy (hinj (by rw [hder, h0, zero_mul, map_zero]))

end QS.CurveNoPoleIProof
