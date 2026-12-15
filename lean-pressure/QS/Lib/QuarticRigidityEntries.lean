module

public import QS.Lib.QuarticRigidityTerminal
public import QS.Lib.PressureFastKey

/-! Use the M205 single-entry product directly at the last degree.
Cancellations take place at the equality checkpoint. -/

@[expose] public section

namespace QS.Quartic.Tables

open QS.Cert PressureInput

noncomputable section

def productAt (i j : ℕ) (w a : TTab) : TTab :=
  ⟨mulAtO i j w.N a.N, mulAtO i j w.L a.L, mulAtO i j w.T a.T⟩

def entryAt (i j : ℕ) (ρ s : OTab) (t : TTab) : OTab :=
  subO (addO (addO t.N t.L) t.T) (mulAtO i j ρ s)

def uAt (i j : ℕ) (I : Ins) (t : TTab) : OTab :=
  entryAt i j I.density (subO (shiftUO I.radial) (shiftVO I.angular)) t

def vAt (i j : ℕ) (I : Ins) (t : TTab) : OTab :=
  entryAt i j I.density (addO (shiftVO I.radial) (shiftUO I.angular)) t

variable {x : ℕ → ℝ → ℝ} {J : Set ℝ} {d : PressureData}
  {i j n : ℕ} {I : Ins} {X : Pressure.Triple} {t w c : TTab}

theorem rep_entry {Y Z : Pressure.Triple} {s f : Pressure.Poly} {a b : OTab}
    (hg : Guards x J)
    (hw : RepT x J n Y w) (ht : RepT x J n Z t)
    (ha : Rep x J n f a) (hb : Rep x J n s b) (hij : i+j ≤ n)
    (hc : eqvT (productAt i j w t) c = true) :
    Rep x J B (Pressure.axial (Pressure.coeff (Pressure.dot Y Z - f*s) i j)) (entryAt i j a b c) := by
  simp only [eqvT, productAt, Bool.and_eq_true] at hc
  rw [Pressure.dot, axial_coeff_sub, axial_coeff_add, axial_coeff_add]
  exact rep_sub (rep_add (rep_add
    (rep_eqv hg (rep_mulAt hw.1 ht.1 hij B) hc.1.1)
    (rep_eqv hg (rep_mulAt hw.2.1 ht.2.1 hij B) hc.1.2))
    (rep_eqv hg (rep_mulAt hw.2.2 ht.2.2 hij B) hc.2))
    (rep_mulAt ha hb hij B)

theorem rep_at_u (hi : InsOk x J d n I) (hw : RepT x J n (Pressure.W d X) w)
    (ht : RepT x J (n+1) X t) (hij : i+j ≤ n) (hc : eqvT (productAt i j w (XuO t)) c = true) :
    Rep x J B (Pressure.axial (Pressure.coeff (Pressure.Pu d X) i j)) (uAt i j I c) :=
  rep_entry hi.env.guards hw (rep_Xu ht) hi.density
    (rep_sub ((rep_shiftU hi.radial).mono (by have := hi.pos; omega))
      ((rep_shiftV hi.angular).mono (by have := hi.pos; omega))) hij hc

theorem rep_at_v (hi : InsOk x J d n I) (hw : RepT x J n (Pressure.W d X) w)
    (ht : RepT x J (n+1) X t) (hij : i+j ≤ n) (hc : eqvT (productAt i j w (XvO t)) c = true) :
    Rep x J B (Pressure.axial (Pressure.coeff (Pressure.Pv d X) i j)) (vAt i j I c) :=
  rep_entry hi.env.guards hw (rep_Xv ht) hi.density
    (rep_add ((rep_shiftV hi.radial).mono (by have := hi.pos; omega))
      ((rep_shiftU hi.angular).mono (by have := hi.pos; omega))) hij hc

end

end QS.Quartic.Tables
