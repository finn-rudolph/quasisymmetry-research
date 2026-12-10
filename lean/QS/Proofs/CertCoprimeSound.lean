module

public import QS.Statements.CertCoprimeSound
import QS.Lib.CertElimGcd
import QS.Lib.CertElimProduct

namespace QS
open Cert Cert.ModArith

public theorem CertCoprimeSound.proof : CertCoprimeSound := by
  intro c h
  simp only [coprimeCheck, Bool.and_eq_true, Bool.not_eq_true', lenL_eq] at h
  refine ⟨(elimEqList_sound h.1.1.1.1.2).trans (upoly_mulZL _ _),
    (elimEqList_sound h.1.1.1.2).trans (upoly_mulZL _ _), ?_⟩
  exact coprime_cofactors h.1.1.1.1.1 _ _ (fun e => by simpa [e] using h.1.2) _ h.2

end QS
