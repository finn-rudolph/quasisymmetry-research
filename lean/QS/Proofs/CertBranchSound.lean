module

public import QS.Statements.CertBranchSound
import QS.Lib.CertBranchRoot

public theorem QS.CertBranchSound.proof : QS.CertBranchSound := by
  intro c hc K _ _ x heq hnz
  cases ht : c.target with
  | none => exact Cert.Branch.check_excludes c hc x heq hnz (by simp [ht])
  | some t =>
    by_contra h
    exact Cert.Branch.check_excludes c hc x heq hnz (by simpa [ht] using h)
