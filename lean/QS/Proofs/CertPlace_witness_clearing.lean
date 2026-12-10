module

public import QS.Statements.CertPlace_witness_clearing

open QS.Cert.Place QS.Cert.Place.Examples

/-! One kernel check per conjunct, so that the kernel's caches are freed between them (2 GB share). -/

private theorem accept_r0 : checkClearing clearR0 = true := by decide +kernel
private theorem reject_r0 : checkClearing clearR0Changed = false := by decide +kernel
private theorem accept_r1 : checkClearing clearR1 = true := by decide +kernel
private theorem reject_r1 : checkClearing clearR1Short = false := by decide +kernel
private theorem accept_c3 : checkClearing clearC3 = true := by decide +kernel
private theorem reject_c3 : checkClearing clearC3Short = false := by decide +kernel

public theorem QS.CertPlace_witness_clearing.proof : QS.CertPlace_witness_clearing := by
  unfold QS.CertPlace_witness_clearing
  exact ⟨accept_r0, reject_r0, accept_r1, reject_r1, accept_c3, reject_c3⟩
