module

public import QS.Data.CertAUpper2
public import QS.Data.CertAUpper3
public import QS.Data.CertAUpper4
public import QS.Data.CertWitness
public import QS.Data.TStar4
public import QS.Data.TStarRows8
public import QS.Defs.CertTable

/-! Kernel computations for M163's three upper-row identities. The row bridges
check the stored numerators against the statement tables. Each derivative check
uses an input block of a lower row and the same seven frozen field components. -/

public section

namespace QS.Cert.Upper

open TStar

private theorem step1_0 :
    checkDeriv Witness.d30_B 1 Witness.d30_comps p1_0 d1_0 = true := by decide +kernel

private theorem step1_1 :
    checkDeriv Witness.d30_B 1 Witness.d30_comps p1_1 d1_1 = true := by decide +kernel

private theorem step1_2 :
    checkDeriv Witness.d30_B 1 Witness.d30_comps p1_2 d1_2 = true := by decide +kernel

private theorem step1_3 :
    checkDeriv Witness.d30_B 1 Witness.d30_comps p1_3 d1_3 = true := by decide +kernel

private theorem step1_4 :
    checkDeriv Witness.d30_B 1 Witness.d30_comps p1_4 d1_4 = true := by decide +kernel

private theorem step1_5 :
    checkDeriv Witness.d30_B 1 Witness.d30_comps p1_5 d1_5 = true := by decide +kernel

theorem steps1 : List.Forall₂ (fun p q => checkDeriv Witness.d30_B 1 Witness.d30_comps p q = true)
    parts1 images1 :=
  .cons step1_0 (.cons step1_1 (.cons step1_2 (.cons step1_3 (.cons step1_4 (.cons step1_5 .nil)))))

private theorem step2_0 :
    checkDeriv Witness.d30_B 1 Witness.d30_comps p2_0 d2_0 = true := by decide +kernel

private theorem step2_1 :
    checkDeriv Witness.d30_B 1 Witness.d30_comps p2_1 d2_1 = true := by decide +kernel

private theorem step2_2 :
    checkDeriv Witness.d30_B 1 Witness.d30_comps p2_2 d2_2 = true := by decide +kernel

private theorem step2_3 :
    checkDeriv Witness.d30_B 1 Witness.d30_comps p2_3 d2_3 = true := by decide +kernel

private theorem step2_4 :
    checkDeriv Witness.d30_B 1 Witness.d30_comps p2_4 d2_4 = true := by decide +kernel

private theorem step2_5 :
    checkDeriv Witness.d30_B 1 Witness.d30_comps p2_5 d2_5 = true := by decide +kernel

theorem steps2 : List.Forall₂ (fun p q => checkDeriv Witness.d30_B 1 Witness.d30_comps p q = true)
    parts2 images2 :=
  .cons step2_0 (.cons step2_1 (.cons step2_2 (.cons step2_3 (.cons step2_4 (.cons step2_5 .nil)))))

theorem bridge0 : checkTable x91Alph 1052688 1 Data.R0_Xi A1.X0 = true := by decide +kernel
theorem bridge1 : checkTable x91Alph 1052688 1 Data.R1_W12 row1Packed = true := by decide +kernel
theorem bridge2 : checkTable x91Alph 1052688 1 Data.R2_W21 row2Packed = true := by decide +kernel
theorem bridge3 : checkTable x91Alph 1052688 1 Data.R3_H04 A1.X3 = true := by decide +kernel
theorem bridge5 : checkTable x91Alph 1052688 1 Data.R5_H22 X5 = true := by decide +kernel
theorem bridge6 : checkTable x91Alph 1052688 1 Data.R6_H31 X6 = true := by decide +kernel
theorem bridge7 : checkTable x91Alph 1052688 1 Data.R7_H40 X7 = true := by decide +kernel

theorem identity2 : checkSum sum2 = true := by decide +kernel
theorem identity3 : checkSum sum3 = true := by decide +kernel
theorem identity4 : checkSum sum4 = true := by decide +kernel

end QS.Cert.Upper
