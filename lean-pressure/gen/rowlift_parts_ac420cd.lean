module

import QS.Lib.CertCheck
import QS.Data.RowLiftCertC
import QS.Data.RowLiftCertM
import QS.Data.RowLiftCertN

/-! M200 measurement (not part of the library): the kernel cost of M190's guarded checks `sum_C`, `sum_M`,
`sum_N` and of their carry checks, on the original revision ac420cd. Run from the repository root, against a
build of that revision in `lean-pressure/scratch/M200_base` (`git archive ac420cd lean-pressure`, see
`swarm/M200/result.md`):
`swarm/sw lean-pressure M200 lake -d scratch/M200_base env python3 gen/rowlift_measure.py -- lean -DElab.async=false gen/rowlift_parts_ac420cd.lean`. -/

open QS.Cert QS.RowLift

set_option Elab.async false
set_option profiler true
set_option profiler.threshold 1

theorem c_pairs : pairsOk cert_C = true := by decide +kernel
theorem c_all : checkSum cert_C = true := by decide +kernel

theorem m_pairs : pairsOk cert_M = true := by decide +kernel
theorem m_all : checkSum cert_M = true := by decide +kernel

theorem n_pairs : pairsOk cert_N = true := by decide +kernel
theorem n_all : checkSum cert_N = true := by decide +kernel
