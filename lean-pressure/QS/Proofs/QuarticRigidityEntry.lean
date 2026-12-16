module

public import QS.Lib.QuarticRigidityTerminal

/-! Read a single pressure coefficient directly from the shape and its wind.
FullFree5 and FullLast apply these lemmas to the ten checks generated
by gen/quartic_last.py in QS/Data/QuarticRigidityFullP*. -/

public section

namespace QS.Quartic.Tables

open QS.Cert PressureInput

variable {x : ℕ → ℝ → ℝ} {J : Set ℝ} {d : PressureData} {n : ℕ} {I : Ins}
  {X : Pressure.Triple} {w t : TTab} {a : OTab}

theorem rep_u_column (i j : ℕ) (hi : InsOk x J d n I)
    (hw : RepT x J n (Pressure.W d X) w) (hx : RepT x J (n+1) X t) (hij : i+j ≤ n)
    (hc : eqvO (coeffO i j (puP n I w t)) a = true) :
    Rep x J B (Pressure.axial (Pressure.coeff (Pressure.Pu d X) i j)) a :=
  rep_eqv hi.env.guards (rep_coeff (rep_puP hi hw hx) hij) hc

theorem rep_v_column (i j : ℕ) (hi : InsOk x J d n I)
    (hw : RepT x J n (Pressure.W d X) w) (hx : RepT x J (n+1) X t) (hij : i+j ≤ n)
    (hc : eqvO (coeffO i j (pvP n I w t)) a = true) :
    Rep x J B (Pressure.axial (Pressure.coeff (Pressure.Pv d X) i j)) a :=
  rep_eqv hi.env.guards (rep_coeff (rep_pvP hi hw hx) hij) hc

end QS.Quartic.Tables
