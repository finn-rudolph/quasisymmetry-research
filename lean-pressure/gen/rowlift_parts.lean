module

import QS.Lib.RowLiftAltLaurent
import QS.Data.RowLiftLauC
import QS.Data.RowLiftLauM
import QS.Data.RowLiftLauN

/-! M200 measurement (not part of the library): the kernel cost of the Laurent checks `sumL_C`, `sumL_M`,
`sumL_N` and of their parts, one declaration after another, with the elaborator's profiler.
Run from the repository root, after `swarm/sw lean-pressure M200 lake build QS.Data.RowLiftLauN` (and C, M):
`swarm/sw lean-pressure M200 lake env python3 gen/rowlift_measure.py -- lean -DElab.async=false gen/rowlift_parts.lean`.
The same parts of M190's guarded checks, on the original revision: `gen/rowlift_parts_ac420cd.lean`. -/

open QS.Cert QS.RowLift QS.RowLiftAlt

set_option Elab.async false
set_option profiler true
set_option profiler.threshold 1

-- row C: the bounds; the carry checks after substitution and sort; the whole check (`sumL_C`)
theorem c_ok : lauAllOk i_k i_nu lauS_C lauT_C spec_C = true := by decide +kernel
theorem c_pairs : pairsOk (lauPairs i_k i_ki i_nu i_ni lauS_C lauT_C spec_C) = true := by decide +kernel
theorem c_all : checkLaurent i_k i_ki i_nu i_ni lauS_C lauT_C spec_C = true := by decide +kernel

-- row M
theorem m_ok : lauAllOk i_k i_nu lauS_M lauT_M spec_M = true := by decide +kernel
theorem m_pairs : pairsOk (lauPairs i_k i_ki i_nu i_ni lauS_M lauT_M spec_M) = true := by decide +kernel
theorem m_all : checkLaurent i_k i_ki i_nu i_ni lauS_M lauT_M spec_M = true := by decide +kernel

-- row N
theorem n_ok : lauAllOk i_k i_nu lauS_N lauT_N spec_N = true := by decide +kernel
theorem n_pairs : pairsOk (lauPairs i_k i_ki i_nu i_ni lauS_N lauT_N spec_N) = true := by decide +kernel
theorem n_all : checkLaurent i_k i_ki i_nu i_ni lauS_N lauT_N spec_N = true := by decide +kernel
