module

public import QS.Statements.CertLowDegreeIrred_witness

public theorem QS.CertLowDegreeIrred_witness.proof : QS.CertLowDegreeIrred_witness := by
  unfold QS.CertLowDegreeIrred_witness
  decide +kernel
