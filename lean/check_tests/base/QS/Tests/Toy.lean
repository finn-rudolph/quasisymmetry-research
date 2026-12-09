module

import QS.Defs.Toy

/-! Tests may use metaprograms and #eval. -/

#guard 2 + 2 = 4
#eval (3 : ℕ) + 4
run_cmd Lean.logInfo "selftest: a metaprogram in QS/Tests/ is allowed"
