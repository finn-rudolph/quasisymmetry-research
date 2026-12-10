module

public import QS.Statements.CertWeightedSound
import QS.Lib.CertWeightedChart
import QS.Lib.CertWeightedResidue
import Mathlib.Algebra.CharP.Algebra

namespace QS

open Cert.Place

public theorem CertWeightedSound.proof : CertWeightedSound := by
  refine ⟨?_, chartWeighted_spec⟩
  intro c hc
  obtain ⟨hd,ht⟩ := weighted_spec c hc
  refine ⟨hd,ht,?_⟩
  intro F _ _ ν hp
  letI : CharZero F := charZero_of_injective_algebraMap (algebraMap ℂ F).injective
  exact weighted_residue ν hp hc

end QS
