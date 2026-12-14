module

public import QS.Lib.PressureQuarticKeyDefs

/-! M220. Keyed check of degree 4: the component `L` of `W d F` modulo `u²` (`wFK 1`, `F` from M213's literals `a4L`,
`b4L`) against M213's literal `wvLL`, every key of `keysU 1 4`, in three declarations (the keys `(0, 4)` and `(1, 3)`
alone, then the rest). This replaces M213's `pvWL_check`, which compares the whole table `comp (wPv a4L b4L) 1`. -/

@[expose] public section

namespace QS.PressureQuartic

open QS QS.Cert QS.PressureInput

noncomputable section

-- The evaluations recurse deeper than the default `maxRecDepth` (512): "(kernel) deep recursion detected".
set_option maxRecDepth 1000000 in
theorem wL_check1 : keyChk (wFK 1) wvLL [(0, 0), (0, 1), (0, 2), (0, 3), (1, 0), (1, 1), (1, 2)] = true := by
  decide +kernel

set_option maxRecDepth 1000000 in
theorem wL_check2 : keyChk (wFK 1) wvLL [(0, 4)] = true := by decide +kernel

set_option maxRecDepth 1000000 in
theorem wL_check3 : keyChk (wFK 1) wvLL [(1, 3)] = true := by decide +kernel

theorem wL_check : keyChk (wFK 1) wvLL (keysU 1 4) = true :=
  keyChk_of_subset (K' := [(0, 0), (0, 1), (0, 2), (0, 3), (1, 0), (1, 1), (1, 2)] ++ ([(0, 4)] ++ [(1, 3)]))
    (by decide) (by rw [keyChk_append, keyChk_append, wL_check1, wL_check2, wL_check3]; rfl)

end

end QS.PressureQuartic
