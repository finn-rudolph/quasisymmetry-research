module

public import QS.Statements.PlaceRamified
import QS.Lib.RamifiedDerivation
import QS.Proofs.PlaceShift

namespace QS.TStar

/-- Agreement with the chart derivation determines the restriction to its function field. -/
public theorem IsInduced.restrict_functionField (k : Constants ℂ) (I : Ideal ChartRing) [I.IsPrime]
    {d : Derivation ℂ (FunctionField I) (FunctionField I)} (h₀ : IsInduced k I d)
    {L : Type} [Field L] [Algebra ℂ L] [Algebra (FunctionField I) L] {D : Derivation ℂ L L}
    (hD : IsInduced k I D) (x : FunctionField I) :
    D (algebraMap (FunctionField I) L x) = algebraMap (FunctionField I) L (d x) := by
  let incl := @algebraMap (ChartRing ⧸ I) (FunctionField I) inferInstance inferInstance inferInstance
  have ha (a : ChartRing ⧸ I) :
      D (algebraMap (FunctionField I) L (incl a)) =
        algebraMap (FunctionField I) L (d (incl a)) := by
    obtain ⟨p,rfl⟩ := Ideal.Quotient.mk_surjective a
    have h := h₀ p
    change d (toFF I p) = toFF I (TStar.D k p) at h
    exact (hD p).trans (congrArg (algebraMap (FunctionField I) L) h.symm)
  obtain ⟨a,b,_,rfl⟩ := IsFractionRing.div_surjective (ChartRing ⧸ I) x
  dsimp only [incl] at ha
  simp only [map_div₀, D.leibniz_div, d.leibniz_div, smul_eq_mul, map_mul, map_pow, map_inv₀,
    map_sub, ha]

end QS.TStar

open QS.TStar in
public theorem QS.PlaceRamified.proof : QS.PlaceRamified := by
  intro k I hI hst d₀ h₀ L _ _ _ _ _ D hD ν hp μ hp' e he
  have hd := IsInduced.restrict_functionField k I h₀ hD
  have hb := (PlaceShift.proof k I hI hst L D hD μ hp').1
  refine ⟨fun s => ⟨he.hasShift_mul D hp hp' hd hb,
    he.exactShift_mul D hp hp' hd hb, he.transversal_mul D hp hp' hd hb⟩, ?_⟩
  obtain ⟨z,hz⟩ := hp.normalized
  obtain ⟨w,hw⟩ := hp'.normalized
  intro hreg
  apply (isDRegular_iff_hasShift_zero hw D).mpr
  simpa using he.hasShift_mul D hp hp' hd hb ((isDRegular_iff_hasShift_zero hz d₀).mp hreg)
