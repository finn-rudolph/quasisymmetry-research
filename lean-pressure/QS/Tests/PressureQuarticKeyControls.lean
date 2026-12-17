module

import QS.Lib.PressureQuarticKeyDefs

/-! M220. Rejection controls for the keyed checks of degree 4 (`QS/Lib/PressureQuarticKey*.lean`): each corrupts one
literal or one scale and evaluates the same Boolean comparison, at one small key, to `false` by `decide +kernel`. A
check that ignored its literal side, the scale `_N`, a component or a key would make one of these `true`. The
generator `gen/pressure_quartic_keys.py --check` runs the same kind of controls on every key. -/

open QS.Cert QS.PressureInput QS.PressureQuartic

-- KeyA and KeyB see the same ordered entries as the whole-table replay.
open QS.PressureQuartic.Data in
example : a4p1_T ++ a4p2_T = a4_T := rfl

open QS.PressureQuartic.Data in
example : b4p1_T ++ b4p2_T = b4_T := rfl

-- The evaluations recurse deeper than the default `maxRecDepth` (512): "(kernel) deep recursion detected".
set_option maxRecDepth 1000000

/-- `Xl d Y` (component `T`, key `(0, 0)`): the literal with twice its scale is rejected. -/
example : keyChk (comp (XlL 4 quarticIns Yt) 2) (scaleO 2 (comp xlYT 2)) [(0, 0)] = false := by decide +kernel

/-- `Xl d Y`: the literal of the component `L` in place of `N` is rejected. -/
example : keyChk (comp (XlL 4 quarticIns Yt) 0) (comp xlYT 1) [(0, 0), (0, 1), (1, 0)] = false := by
  decide +kernel

/-- A piece of `a4`: the literal for `i = 1` in place of `i = 0` is rejected. -/
example : eqvO (paExpr 2 0) (paL 2 1) = false := by decide +kernel

/-- `a4` at `(0, 4)`: M213's literal with twice its scale is rejected. -/
example : eqvO (aKey 0) (scaleO 2 (coeffO 0 (4 - 0) a4L)) = false := by decide +kernel

/-- The emptiness check of `a4L` detects entries: with degree 3 in place of 4 it fails. -/
example : (keysU 3 5).all (fun k => Nat.beq (k.1 + k.2) 3 ||
    isNil (lookT QS.PressureQuartic.Data.a4_T k.1 k.2)) = false := by
  decide +kernel

/-- A minor: the literal of minor `1` in place of minor `0` is rejected. -/
example : keyChk (minorK 0) (mnL 1) [(0, 0), (0, 1), (1, 0)] = false := by decide +kernel

/-- `b4` at `(0, 4)`: M213's literal with twice its scale is rejected. -/
example : eqvO (bKey 0) (scaleO 2 (coeffO 0 (4 - 0) b4L)) = false := by decide +kernel

/-- `W d F`, component `N`: M213's literal of the component `L` is rejected. -/
example : keyChk (wFK 0) wvLL [(0, 0), (0, 1), (1, 0)] = false := by decide +kernel
