module

import QS.Lib.RowLiftAltLaurent
import QS.Data.RowLiftAltCertN
import QS.Data.RowLiftCertN

/-! M193 measurement (not part of the library): the parts of the kernel cost of M193's `sumL_N` and of M190's
`sum_N`, checked one declaration after another with the elaborator's profiler.
Run: `swarm/sw lean-pressure M193 lake env lean -DElab.async=false gen/rowlift_alt_parts.lean`
(after `swarm/sw lean-pressure M193 lake build QS.Data.RowLiftAltCertN QS.Data.RowLiftCertN`). -/

open QS.Cert QS.RowLift QS.RowLiftAlt

set_option Elab.async false
set_option profiler true
set_option profiler.threshold 50

-- the bounds: `orAll` of every original factor, `a ≤ S`, `b ≤ T`
theorem t_ok : lauAllOk i_k i_nu lauS_N lauT_N spec_N = true := by decide +kernel

-- the carry checks of the transformed pairs (includes the substitution and the insertion sort)
theorem t_pairs : pairsOk (lauPairs i_k i_ki i_nu i_ni lauS_N lauT_N spec_N) = true := by decide +kernel

-- the whole Laurent check (the statement of `sumL_N`)
theorem t_all : checkLaurent i_k i_ki i_nu i_ni lauS_N lauT_N spec_N = true := by decide +kernel

-- M190: the carry checks of `cert_N`
theorem b_pairs : pairsOk cert_N = true := by decide +kernel

-- M190: the whole check (the statement of `sum_N`)
theorem b_all : checkSum cert_N = true := by decide +kernel
